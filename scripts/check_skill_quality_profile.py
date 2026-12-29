#!/usr/bin/env python3
"""Check reviewed quality profiles and recommend checks for changed Skill files."""

from __future__ import annotations

import argparse
from dataclasses import replace
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys

if __package__:
    from .run_skill_eval_with_evidence import classify, package_manifest
    from .skill_eval_rules import evaluate_trace, load_jsonl
else:
    from run_skill_eval_with_evidence import classify, package_manifest
    from skill_eval_rules import evaluate_trace, load_jsonl

CLAIM_KINDS = {"eval_pass", "conformance", "behavior", "selection", "compatibility", "uplift", "stable", "project"}
STATES = {"PASS", "FAIL", "BLOCKED", "NOT_RUN", "NOT_SCORED", "UNASSESSED", "INSUFFICIENT_EVIDENCE"}
DOMAINS = {f"Q{i}" for i in range(1, 8)}
EVIDENCE_LEVELS = {"E1", "E2", "E3", "E4"}
LEVEL_CHECKS = {
    "L1": {"specification", "package"},
    "L2": {"design_review", "behavior_contract", "positive", "incomplete_input",
           "negative", "boundary_review", "basic_regression"},
    "L3": {"critical_regression", "runtime", "repeated_behavior"},
    "L4": {"multiple_environments", "project_acceptance", "longitudinal"},
}
CONDITIONAL_LEVEL_CHECKS = {"negative", "boundary_review", "basic_regression"}
LEVEL_DOMAINS = {
    "L1": {"Q1", "Q3"}, "L2": {"Q2", "Q4"}, "L3": {"Q7"}, "L4": {"Q6", "Q7"},
}
CLAIM_CHECK = {
    "conformance": "specification", "behavior": "behavior_observed",
    "selection": "selection_trace", "compatibility": "runtime_compatibility",
    "uplift": "controlled_uplift", "stable": "repeated_behavior", "project": "project_acceptance",
}
DOMAIN_CHECK = {
    "Q1": "specification", "Q2": "design_review", "Q3": "package",
    "Q4": "behavior_observed", "Q5": "controlled_uplift",
    "Q6": "runtime_compatibility", "Q7": "evidence_traceability",
}
OBSERVED_CHECKS = {
    "behavior_observed", "selection_trace", "runtime_compatibility", "controlled_uplift",
    "repeated_behavior", "project_acceptance", "critical_regression", "runtime",
    "multiple_environments", "longitudinal", "positive", "incomplete_input", "negative",
    "boundary_review", "basic_regression",
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def repo_file(root: Path, value: object) -> Path:
    """Resolve a repository-relative file without allowing escape through symlinks."""
    if not isinstance(value, str) or not value or Path(value).is_absolute():
        raise ValueError("expected a repository-relative path")
    path = (root / value).resolve()
    if not path.is_relative_to(root) or not path.is_file():
        raise ValueError(f"missing or external file: {value}")
    return path


def read_object(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path.name}")
    return value


def comparison_improved(comparison: object) -> bool:
    """Check the direction of a measured primary metric; reviewers assess its validity."""
    if not isinstance(comparison, dict) or any(
        not isinstance(comparison.get(key), str) or not comparison[key].strip()
        for key in ("metric", "rubric", "direction")
    ):
        return False
    direction = comparison["direction"]
    values = [comparison.get("without_skill"), comparison.get("with_skill")]
    if direction not in {"higher", "lower"} or any(
        isinstance(v, bool) or not isinstance(v, (int, float))
        or (isinstance(v, float) and not math.isfinite(v)) for v in values
    ):
        return False
    baseline, candidate = values
    return candidate > baseline if direction == "higher" else candidate < baseline


def recorded_package(path: Path) -> str | None:
    """Read and validate the package identity of a recognized evidence record."""
    if path.suffix != ".json":
        return None
    try:
        record = read_object(path)
    except (ValueError, UnicodeError):
        return None
    if record.get("record_version") == "skill-up-run-manifest/v1":
        package = record.get("skill_package_sha256")
    elif record.get("schema") in {"skill-quality-review/v1", "skill-quality-observation/v1"}:
        package = record.get("package_sha256")
    else:
        return None
    if not isinstance(package, str) or len(package) != 64 or any(c not in "0123456789abcdef" for c in package):
        raise ValueError("evidence record lacks a valid package SHA-256")
    return package


def validate_profile(profile: dict, root: Path) -> list[str]:
    """Validate provenance and scope; semantic judgments remain with the reviewer."""
    root = root.resolve()
    errors = []
    try:
        if profile.get("schema") != "skill-quality-profile/v1":
            raise ValueError("unsupported profile schema")
        skill_file = repo_file(root, str(profile.get("skill_dir", "")) + "/SKILL.md")
        skill_dir = skill_file.parent
        parts = skill_dir.relative_to(root).parts
        if len(parts) != 4 or parts[0] != "skills" or parts[1] not in {"zh", "en"}:
            raise ValueError("skill_dir must identify a language-specific Skill package")
        package_hash, _ = package_manifest(skill_dir)
        if profile.get("package_sha256") != package_hash:
            errors.append("package hash differs from current Skill content")
        if profile.get("language") != parts[1]:
            errors.append("language must match the Skill directory (zh or en)")
        if profile.get("target_level") not in {"L1", "L2", "L3", "L4"}:
            errors.append("invalid target_level")
        domains = profile.get("domains")
        if not isinstance(domains, dict) or set(domains) != DOMAINS or any(
            not isinstance(state, str) or state not in STATES for state in domains.values()
        ):
            errors.append("domains must contain Q1–Q7 with canonical states")
        evidence_levels = profile.get("domain_evidence_levels")
        if not isinstance(evidence_levels, dict) or set(evidence_levels) != DOMAINS or any(
            level is not None and (not isinstance(level, str) or level not in EVIDENCE_LEVELS)
            for level in evidence_levels.values()
        ):
            errors.append("domain_evidence_levels must contain Q1–Q7 with E1–E4 or null")
        else:
            highest = max(evidence_levels.values(), key=lambda value: int(value[1:]) if value else 0)
            if profile.get("highest_evidence_level") != highest:
                errors.append("highest_evidence_level must match the highest per-domain evidence level")
        evidence = profile.get("evidence")
        claims = profile.get("claims")
        if not isinstance(evidence, list) or not isinstance(claims, list):
            raise ValueError("evidence and claims must be arrays")
        valid = {}
        seen = set()
        for item in evidence:
            if not isinstance(item, dict) or not isinstance(item.get("id"), str) or not item["id"].strip():
                errors.append("evidence requires an id")
                continue
            key = item["id"]
            if key in seen:
                errors.append(f"duplicate evidence id: {key}")
                continue
            seen.add(key)
            try:
                path = repo_file(root, item.get("path"))
                if digest(path) != item.get("sha256"):
                    raise ValueError("source hash mismatch")
                record = read_object(path)
                if record.get("record_version") == "skill-up-run-manifest/v1":
                    if record.get("skill_id") != skill_dir.name or record.get("skill_package_sha256") != package_hash:
                        raise ValueError("run belongs to a different Skill package")
                    if record.get("status") != "PASS" or not record.get("input_fingerprint") or (
                        record.get("input_fingerprint") != record.get("input_fingerprint_after")
                    ):
                        raise ValueError("run is not a stable PASS")
                    cases = record.get("cases")
                    if not isinstance(cases, list) or not cases or any(
                        not isinstance(c, dict) or c.get("status") != "PASS" for c in cases
                    ):
                        raise ValueError("run needs nonempty passing cases")
                    if not isinstance(record.get("raw_report_path"), str) or not record.get("raw_report_sha256"):
                        raise ValueError("run lacks raw report provenance")
                    raw = repo_file(root, (path.parent / record["raw_report_path"]).relative_to(root).as_posix())
                    if not raw.is_relative_to(path.parent) or digest(raw) != record["raw_report_sha256"]:
                        raise ValueError("raw report hash or location mismatch")
                    status, raw_cases, _ = classify(read_object(raw), record.get("process_exit_code"))
                    if status != "PASS" or raw_cases != cases:
                        raise ValueError("raw report does not match passing manifest cases")
                    valid[key] = {"kinds": {"eval_pass"}, "scope": "configured_eval:" + record["run_id"]}
                elif record.get("schema") == "skill-quality-review/v1":
                    if record.get("package_sha256") != package_hash or record.get("skill_id") != skill_dir.name:
                        raise ValueError("review belongs to a different Skill package")
                    if record.get("status") != "PASS" or not isinstance(record.get("reviewer"), str) or not record["reviewer"].strip():
                        raise ValueError("review requires a PASS decision and reviewer")
                    kinds = record.get("supports")
                    if not isinstance(kinds, list) or any(k not in CLAIM_CHECK for k in kinds):
                        raise ValueError("review has invalid supported claims")
                    if not isinstance(record.get("scope"), str) or not record["scope"].strip():
                        raise ValueError("review requires a specific scope")
                    artifacts = record.get("artifacts")
                    if not isinstance(artifacts, list) or not artifacts:
                        raise ValueError("review requires source artifacts")
                    prior_sources = []
                    for artifact in artifacts:
                        if not isinstance(artifact, dict):
                            raise ValueError("invalid artifact")
                        source = repo_file(root, artifact.get("path"))
                        if source == path or digest(source) != artifact.get("sha256"):
                            raise ValueError("artifact hash mismatch or circular reference")
                        source_package = recorded_package(source)
                        if source_package and source_package != package_hash:
                            prior_sources.append((source, source_package))
                    reviewed_domains = record.get("domains", [])
                    if not isinstance(reviewed_domains, list) or any(d not in DOMAINS for d in reviewed_domains):
                        raise ValueError("invalid reviewed domains")
                    checks = record.get("checks", [])
                    if not isinstance(checks, list) or any(not isinstance(c, str) for c in checks):
                        raise ValueError("invalid reviewed checks")
                    observed_checks = set()
                    uplift_results = []
                    for artifact in artifacts:
                        source = repo_file(root, artifact["path"])
                        if source.suffix != ".json":
                            continue
                        try:
                            observation = read_object(source)
                        except (ValueError, UnicodeError):
                            continue
                        if observation.get("schema") != "skill-quality-observation/v1":
                            continue
                        check = observation.get("check")
                        if (check not in OBSERVED_CHECKS or observation.get("status") != "PASS"
                                or observation.get("package_sha256") != package_hash
                                or observation.get("scope") != record["scope"]):
                            raise ValueError("observation check, package or scope mismatch")
                        metadata = observation.get("metadata", {})
                        required_fields = {"run_id", "host", "model"}
                        if check == "controlled_uplift":
                            required_fields.update({"task_id", "with_run_id", "without_run_id"})
                        if check in {"project_acceptance", "longitudinal"}:
                            required_fields.update({"project", "owner"})
                        if not isinstance(metadata, dict) or any(
                            not isinstance(metadata.get(k), str) or not metadata[k].strip()
                            or metadata[k].lower() == "unknown" for k in required_fields
                        ):
                            raise ValueError("observation lacks required runtime metadata")
                        if check == "controlled_uplift" and metadata["with_run_id"] == metadata["without_run_id"]:
                            raise ValueError("uplift requires distinct with/without runs")
                        if check == "controlled_uplift":
                            uplift_results.append(comparison_improved(observation.get("comparison")))
                        if check == "repeated_behavior" and (
                            not isinstance(metadata.get("run_ids"), list)
                            or len(set(metadata["run_ids"])) < 2
                        ):
                            raise ValueError("repeated behavior requires distinct run IDs")
                        if check == "multiple_environments" and (
                            not isinstance(metadata.get("environments"), list)
                            or len(set(metadata["environments"])) < 2
                        ):
                            raise ValueError("multiple environments requires distinct environments")
                        sources = observation.get("artifacts")
                        if not isinstance(sources, list) or not sources:
                            raise ValueError("observation requires native source artifacts")
                        native_paths = set()
                        for native in sources:
                            if not isinstance(native, dict):
                                raise ValueError("invalid observation source")
                            native_path = repo_file(root, native.get("path"))
                            if native_path in {path, source} or digest(native_path) != native.get("sha256"):
                                raise ValueError("observation artifact hash or reference mismatch")
                            source_package = recorded_package(native_path)
                            if source_package and source_package != package_hash:
                                prior_sources.append((native_path, source_package))
                            native_paths.add(native_path)
                        if check == "selection_trace":
                            trace_path = repo_file(root, metadata.get("trace_path"))
                            if trace_path not in native_paths:
                                raise ValueError("selection trace must be a hashed observation artifact")
                            trace = load_jsonl(trace_path)
                            if trace.errors or not any(e.get("skill") == skill_dir.name and e.get("mode") == "implicit"
                                                       for e in trace.selection_events):
                                raise ValueError("selection requires an explicit implicit-mode trace event")
                            if skill_dir.name == "discover-testing" and not isinstance(metadata.get("expected_selection"), dict):
                                raise ValueError("Router selection requires expected_selection")
                            config = {"skill": skill_dir.name, "trigger_mode": "implicit"}
                            if "expected_selection" in metadata:
                                config["expected_selection"] = metadata["expected_selection"]
                            # The generic evaluator also accepts events without a mode. A
                            # scoped selection claim must use only explicitly implicit events.
                            implicit_trace = replace(trace, events=[
                                e for e in trace.events if e.get("type") != "skill.selection"
                                or e.get("mode", e.get("trigger_mode")) == "implicit"
                            ])
                            report = evaluate_trace(implicit_trace, config, root)
                            if not any(r.rule_id == "TRIGGER-002" and r.status == "PASS" for r in report.results):
                                raise ValueError("selection requires a passing implicit skill.selection trace")
                        observed_checks.add(check)
                    if (set(checks) & OBSERVED_CHECKS) - observed_checks:
                        raise ValueError("review requires matching observation artifacts for runtime checks")
                    for domain in reviewed_domains:
                        if DOMAIN_CHECK[domain] not in checks:
                            raise ValueError(f"{domain} review lacks {DOMAIN_CHECK[domain]}")
                    inheritance = record.get("inheritance")
                    if inheritance is not None:
                        if not isinstance(inheritance, dict) or not all(
                            isinstance(inheritance.get(k), str) and inheritance[k].strip()
                            for k in ("previous_package_sha256", "rationale", "changed_areas", "revalidation")
                        ):
                            raise ValueError("inheritance requires prior identity and impact assessment")
                        previous = inheritance.get("source", {})
                        if not isinstance(previous, dict) or digest(repo_file(root, previous.get("path"))) != previous.get("sha256"):
                            raise ValueError("inheritance source hash mismatch")
                        previous_path = repo_file(root, previous.get("path"))
                        previous_hash = inheritance["previous_package_sha256"]
                        if previous_hash == package_hash or recorded_package(previous_path) != previous_hash:
                            raise ValueError("inheritance previous package identity mismatch")
                        if any(source != previous_path or sha != previous_hash for source, sha in prior_sources):
                            raise ValueError("inheritance must cover each prior package source")
                    elif prior_sources:
                        raise ValueError("prior package evidence requires an inheritance assessment")
                    valid[key] = {"kinds": set(kinds), "scope": record["scope"],
                                  "domains": set(reviewed_domains), "level": record.get("attained_level"),
                                  "checks": set(checks), "requirements": record.get("requirements"),
                                  "uplift_improved": bool(uplift_results) and all(uplift_results)}
                else:
                    raise ValueError("unsupported evidence record")
            except (OSError, ValueError, TypeError, KeyError) as exc:
                errors.append(f"evidence {key}: {exc}")
        domain_refs = profile.get("domain_evidence", {})
        if not isinstance(domain_refs, dict) or not set(domain_refs).issubset(DOMAINS):
            errors.append("invalid domain_evidence")
            domain_refs = {}
        for domain, state in (domains.items() if isinstance(domains, dict) else []):
            refs = domain_refs.get(domain, [])
            if not isinstance(refs, list) or any(
                not isinstance(ref, str) or domain not in valid.get(ref, {}).get("domains", set())
                for ref in refs
            ):
                errors.append(f"{domain}: invalid reviewed evidence")
            elif state == "PASS" and not refs:
                errors.append(f"{domain}: PASS requires reviewed evidence")
            if isinstance(evidence_levels, dict) and domain in evidence_levels:
                if bool(refs) != (evidence_levels[domain] is not None):
                    errors.append(f"{domain}: evidence level must match whether reviewed evidence is referenced")
            if domain == "Q5" and state == "PASS" and not all(
                valid.get(ref, {}).get("uplift_improved") for ref in refs
            ):
                errors.append("Q5: PASS requires an improved primary metric in each referenced review")
        level = profile.get("attained_level")
        if level is not None:
            ref = profile.get("level_review")
            if level not in {"L1", "L2", "L3", "L4"} or not isinstance(ref, str) or valid.get(ref, {}).get("level") != level:
                errors.append("attained_level requires matching reviewed level decision")
            else:
                decision = valid[ref]
                scope = profile.get("scope")
                if not isinstance(scope, str) or not scope.strip() or decision.get("scope") != scope:
                    errors.append("level decision scope must match profile scope")
                levels = list(LEVEL_CHECKS)[:int(level[1])]
                required = set().union(*(LEVEL_CHECKS[l] for l in levels))
                required_domains = set().union(*(LEVEL_DOMAINS[l] for l in levels))
                requirements = decision.get("requirements")
                if not isinstance(requirements, dict):
                    requirements = {}
                for check in sorted(required):
                    entry = requirements.get(check)
                    if not isinstance(entry, dict):
                        errors.append(f"level requirement {check}: passing scoped evidence required")
                        continue
                    if check in CONDITIONAL_LEVEL_CHECKS:
                        applicability = entry.get("applicability")
                        if applicability == "not_applicable":
                            if entry.get("status") != "NOT_RUN" or not isinstance(entry.get("reason"), str) or not entry["reason"].strip() or entry.get("evidence_ids", []):
                                errors.append(f"level requirement {check}: not_applicable requires NOT_RUN, a reason and no evidence")
                            continue
                        if applicability != "required":
                            errors.append(f"level requirement {check}: applicability must be required or not_applicable")
                    refs = entry.get("evidence_ids") if isinstance(entry, dict) else None
                    if entry.get("status") != "PASS" or not isinstance(refs, list) or not refs or any(
                        not isinstance(r, str) or r == ref or check not in valid.get(r, {}).get("checks", set())
                        or valid.get(r, {}).get("scope") != scope for r in refs
                    ):
                        errors.append(f"level requirement {check}: passing scoped evidence required")
                for domain in sorted(required_domains):
                    if not isinstance(domains, dict) or domains.get(domain) != "PASS":
                        errors.append(f"level requires {domain} PASS")
                    elif not any(valid.get(r, {}).get("scope") == scope for r in domain_refs.get(domain, [])
                                 if isinstance(r, str)):
                        errors.append(f"level requires {domain} evidence in profile scope")
        claim_ids = set()
        for claim in claims:
            if not isinstance(claim, dict):
                errors.append("claim must be an object")
                continue
            key, kind, state, scope = (claim.get(k) for k in ("id", "kind", "status", "scope"))
            if not isinstance(key, str) or not key.strip() or key in claim_ids:
                errors.append("claim id missing or duplicated")
                continue
            claim_ids.add(key)
            if not isinstance(kind, str) or kind not in CLAIM_KINDS or not isinstance(state, str) or state not in STATES:
                errors.append(f"claim {key}: invalid kind or state")
                continue
            if not isinstance(scope, str) or not scope.strip():
                errors.append(f"claim {key}: scope required")
            refs = claim.get("evidence_ids")
            if not isinstance(refs, list) or any(not isinstance(ref, str) or ref not in valid for ref in refs):
                errors.append(f"claim {key}: invalid evidence references")
                continue
            if state == "PASS" and not refs:
                errors.append(f"claim {key}: PASS requires evidence")
            for ref in refs:
                if kind not in valid[ref]["kinds"] or scope != valid[ref]["scope"]:
                    errors.append(f"claim {key}: evidence {ref} does not support kind/scope")
                if state == "PASS" and kind in CLAIM_CHECK and CLAIM_CHECK[kind] not in valid[ref].get("checks", set()):
                    errors.append(f"claim {key}: evidence {ref} lacks {CLAIM_CHECK[kind]}")
                if state == "PASS" and kind == "uplift" and not valid[ref].get("uplift_improved"):
                    errors.append(f"claim {key}: evidence {ref} lacks an improved primary metric")
    except (OSError, ValueError, TypeError) as exc:
        errors.append(str(exc))
    return errors


def recommend(paths: list[str]) -> dict:
    """Map changed package files to checks without asserting that checks ran."""
    skills = {}
    shared = []
    for path in sorted(set(paths)):
        parts = Path(path).parts
        if len(parts) < 5 or parts[0] != "skills" or parts[1] not in {"zh", "en"}:
            shared.append(path)
            continue
        skill = "/".join(parts[:4])
        relative = "/".join(parts[4:])
        checks = {"package"}
        if relative == "SKILL.md":
            checks.update({"behavior", "regression"})
            checks.add("selection")  # Review description changes in the diff.
        elif relative.startswith("evals/"):
            checks.update({"eval_review", "regression"})
        elif relative.startswith("scripts/"):
            checks.update({"runtime", "side_effects", "regression"})
        elif relative.startswith("agents/"):
            checks.add("selection")
        else:
            checks.update({"behavior", "regression"})
        entry = skills.setdefault(skill, {"files": [], "recommended_checks": set()})
        entry["files"].append(path)
        entry["recommended_checks"].update(checks)
    for entry in skills.values():
        entry["recommended_checks"] = sorted(entry["recommended_checks"])
    return {"skills": skills, "shared_files_for_review": shared}


def changed_paths(root: Path, base: str) -> list[str]:
    # Resolve a commit first so a revision cannot be interpreted as a git option.
    commit = subprocess.run(["git", "rev-parse", "--verify", "--end-of-options", base + "^{commit}"],
                            cwd=root, capture_output=True, text=True, check=True).stdout.strip()
    tracked = subprocess.run(["git", "diff", "--name-only", "--no-renames", "-z", commit, "--"],
                             cwd=root, capture_output=True, check=True).stdout
    untracked = subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "-z"],
                               cwd=root, capture_output=True, check=True).stdout
    return [p.decode("utf-8", errors="surrogateescape") for p in (tracked + untracked).split(b"\0") if p]


def audit_snapshot(root: Path, manifest: dict) -> dict:
    """Compare a Pilot source manifest with current files, without reusing runtime results."""
    root = root.resolve()
    entries = manifest.get("files")
    if not isinstance(entries, list) or not entries:
        raise ValueError("snapshot requires a nonempty files list")
    groups = {}
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("path"), str):
            raise ValueError("invalid snapshot entry")
        relative = Path(entry["path"])
        if relative.is_absolute() or ".." in relative.parts or len(relative.parts) < 5 or relative.parts[0] != "skills":
            raise ValueError("snapshot path must be inside a Skill package")
        path = (root / relative).resolve()
        if not path.is_relative_to(root):
            raise ValueError("snapshot path escapes repository")
        directory = root.joinpath(*relative.parts[:4])
        group = groups.setdefault(directory, {})
        if relative in group or not isinstance(entry.get("sha256"), str):
            raise ValueError("duplicate snapshot path or missing hash")
        group[relative] = entry["sha256"]
    result = {}
    for directory, old in groups.items():
        current = {p.relative_to(root) for p in directory.rglob("*")
                   if p.is_file() and p.name != ".DS_Store" and "__pycache__" not in p.parts}
        changed = [p for p, sha in old.items() if not (root / p).is_file() or digest(root / p) != sha]
        result[directory.relative_to(root).as_posix()] = {
            "changed_or_missing": sorted(p.as_posix() for p in changed),
            "added": sorted(p.as_posix() for p in current - set(old)),
        }
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("validate")
    check.add_argument("profile", type=Path)
    summary = sub.add_parser("summary")
    summary.add_argument("profile", type=Path)
    sub.add_parser("validate-all", help="validate registered evidence profiles")
    impact = sub.add_parser("impact")
    impact.add_argument("--base", default="HEAD")
    fingerprint = sub.add_parser("fingerprint")
    fingerprint.add_argument("skill_dir", type=Path)
    audit = sub.add_parser("audit-snapshot")
    audit.add_argument("manifest", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        if args.command == "fingerprint":
            directory = (root / args.skill_dir).resolve()
            if not directory.is_relative_to(root) or not (directory / "SKILL.md").is_file():
                raise ValueError("expected a Skill directory in the repository")
            print(package_manifest(directory)[0])
            return 0
        if args.command == "audit-snapshot":
            manifest = read_object(repo_file(root, args.manifest.as_posix()))
            print(json.dumps(audit_snapshot(root, manifest), ensure_ascii=False, indent=2))
            return 0
        if args.command == "validate-all":
            directory = root / "docs/governance/data/skill-quality-profiles"
            paths = sorted(directory.rglob("*.json"))
            required = {directory / f"functional-testing-{lang}.json" for lang in ("zh", "en")}
            findings = {
                path.relative_to(root).as_posix(): ["missing registered profile"]
                for path in sorted(required.difference(paths))
            }
            for path in paths:
                try:
                    profile = read_object(repo_file(root, path.relative_to(root).as_posix()))
                    errors = validate_profile(profile, root)
                    if path in required:
                        lang = path.stem.rsplit("-", 1)[1]
                        if profile.get("skill_dir") != f"skills/{lang}/testing-types/functional-testing":
                            errors.append("registered profile does not match its language package")
                except (OSError, ValueError) as exc:
                    errors = [str(exc)]
                if errors:
                    findings[path.relative_to(root).as_posix()] = errors
            print(json.dumps({"status": "FAIL" if findings else "PASS",
                              "profiles_checked": len(paths), "findings": findings}, ensure_ascii=False, indent=2))
            return int(bool(findings))
        if args.command == "impact":
            result = recommend(changed_paths(root, args.base))
        else:
            profile = read_object(repo_file(root, args.profile.as_posix()))
            errors = validate_profile(profile, root)
            if args.command == "summary" and not errors:
                print("# Skill quality profile\n")
                print(f"Skill: {profile['skill_dir']}  ")
                print(f"Package: {profile['package_sha256']}  ")
                print(f"Target: {profile['target_level']} · Reviewed level: {profile.get('attained_level') or 'UNASSESSED'}\n")
                for domain, state in sorted(profile["domains"].items()):
                    level = profile["domain_evidence_levels"][domain] or "—"
                    print(f"- {domain}: {state} ({level})")
                print(f"\nHighest evidence level: {profile['highest_evidence_level'] or 'None'}")
                print("\n## Claims")
                for claim in profile["claims"]:
                    print(f"- {claim['id']}: {claim['status']} ({claim['scope']})")
                return 0
            result = {"status": "FAIL" if errors else "PASS", "findings": errors,
                      "note": "Structural and provenance checks only; review judgments remain human."}
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return int(bool(errors))
        print(json.dumps(result, ensure_ascii=True, indent=2))
        return 0
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"quality check failed: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
