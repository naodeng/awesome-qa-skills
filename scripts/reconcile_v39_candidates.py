#!/usr/bin/env python3
"""Reconcile the vendored v3.9-RC candidate ledger against the repository.

For every candidate the audit records the six review dimensions used by
``baseline-review/DECISION_RULES.md``:

- name
- purpose
- inputs
- outputs
- decision logic
- workflow role

Each dimension is reported as FULL (both language packages carry evidence),
PARTIAL (one language), NONE (the package exists but the evidence is missing),
or UNKNOWN (no physical bilingual package was found).

Matching is evidence-only. A name match proves that a package exists; it does
not approve MATCH, MERGE, ENHANCE, or NEW. A missing name is recorded as
UNKNOWN and never as a gap or a NEW decision.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path
from typing import Any, Iterable

import yaml


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "docs/governance/data/v39-candidates.json"
DEFAULT_OUTPUT = ROOT / "docs/governance/data/v39-candidate-reconciliation.json"
REGISTRY_REL = "docs/governance/skill-governance-registry.yaml"
SECTIONS = ("testing-types", "testing-workflows", "skill-engineering")
LANGUAGES = ("zh", "en")
DIMENSIONS = ("name", "purpose", "inputs", "outputs", "decision_logic", "workflow_role")
LEVELS = ("FULL", "PARTIAL", "NONE", "UNKNOWN")
MATCH_STATES = ("EXACT_NAME", "ALIAS_MATCH", "PARTIAL_LANGUAGE", "UNKNOWN")

HEADING = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def frontmatter(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    text = path.read_text(encoding="utf-8", errors="replace")
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    try:
        data = yaml.safe_load(text[3:end])
    except yaml.YAMLError:
        return {}
    return data if isinstance(data, dict) else {}


def parse_sections(path: Path) -> list[tuple[str, str]]:
    """Return ordered (heading, body) pairs, ignoring headings inside code fences."""
    if not path.is_file():
        return []
    sections: list[tuple[str, str]] = []
    heading: str | None = None
    body: list[str] = []
    in_fence = False

    def flush() -> None:
        if heading is not None:
            sections.append((heading, "\n".join(body).strip()))

    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if FENCE.match(line):
            in_fence = not in_fence
            if heading is not None:
                body.append(line)
            continue
        match = None if in_fence else HEADING.match(line)
        if match:
            flush()
            heading = match.group(2).strip()
            body = []
            continue
        if heading is not None:
            body.append(line)
    flush()
    return sections


def find_section(path: Path, needles: Iterable[str]) -> tuple[str, str] | None:
    """Find the first section whose heading contains one of the structural needles."""
    lowered = tuple(needle.lower() for needle in needles)
    for heading, body in parse_sections(path):
        if any(needle in heading.lower() for needle in lowered):
            return heading, body
    return None


def level(zh_ok: bool, en_ok: bool) -> str:
    if zh_ok and en_ok:
        return "FULL"
    if zh_ok or en_ok:
        return "PARTIAL"
    return "NONE"


def load_registry(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {"skills": [], "candidates": [], "match_reviews": []}
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"registry is not a mapping: {path}")
    return data


def scan_inventory(root: Path) -> dict[str, Any]:
    """Build the bilingual physical inventory and a stable skill-tree digest."""
    entries: dict[str, dict[str, Any]] = {}
    sections: dict[str, dict[str, int]] = {}
    for section in SECTIONS:
        counts = {"zh": 0, "en": 0, "logical": 0}
        for language in LANGUAGES:
            base = root / "skills" / language / section
            if not base.is_dir():
                continue
            for directory in sorted(base.iterdir()):
                if not directory.is_dir() or not (directory / "SKILL.md").is_file():
                    continue
                record = entries.setdefault(
                    directory.name,
                    {"sections": set(), "languages": set(), "paths": {}},
                )
                record["sections"].add(section)
                record["languages"].add(language)
                record["paths"][language] = directory.relative_to(root).as_posix()
                counts[language] += 1
        counts["logical"] = sum(
            1
            for record in entries.values()
            if section in record["sections"] and record["languages"] == set(LANGUAGES)
        )
        sections[section] = counts

    missing_language = sorted(
        slug for slug, record in entries.items() if record["languages"] != set(LANGUAGES)
    )
    versions: dict[str, int] = {}
    logical = sorted(slug for slug, record in entries.items() if record["languages"] == set(LANGUAGES))
    lines: list[str] = []
    for slug in logical:
        record = entries[slug]
        version = str(frontmatter(root / record["paths"]["zh"] / "SKILL.md").get("metadata", {}).get("version", ""))
        versions[version or "MISSING"] = versions.get(version or "MISSING", 0) + 1
        for language in LANGUAGES:
            directory = root / record["paths"][language]
            for relative in ("SKILL.md",):
                path = directory / relative
                lines.append(f"{language}:{record['paths'][language]}/{relative}:{sha256_file(path)}")
            prompts = sorted((directory / "prompts").glob("*.md")) if (directory / "prompts").is_dir() else []
            for path in prompts:
                lines.append(f"{language}:{path.relative_to(root).as_posix()}:{sha256_file(path)}")
    digest = sha256_text("\n".join(sorted(lines)))
    return {
        "sections": sections,
        "logical_skills": len(logical),
        "directories": sum(len(record["languages"]) for record in entries.values()),
        "missing_language": missing_language,
        "version_distribution": dict(sorted(versions.items())),
        "skill_tree_digest": digest,
        "_entries": entries,
    }


def prompt_for(directory: Path, slug: str) -> Path | None:
    prompts = directory / "prompts"
    if not prompts.is_dir():
        return None
    preferred = prompts / f"{slug}.md"
    if preferred.is_file():
        return preferred
    candidates = sorted(prompts.glob("*.md"))
    return candidates[0] if candidates else None


def dimension(
    name: str,
    level_value: str,
    evidence: list[str],
    detail: str = "",
) -> dict[str, Any]:
    return {"level": level_value, "evidence": evidence, "detail": detail}


def missing_dimensions(level_value: str = "UNKNOWN", detail: str = "") -> dict[str, Any]:
    return {dimension_name: dimension(dimension_name, level_value, [], detail) for dimension_name in DIMENSIONS}


def extract_dimensions(root: Path, slug: str, workflow: str | None = None) -> tuple[dict[str, Any], list[str]]:
    """Extract the six evidence dimensions for one physical bilingual package."""
    zh_dir = next(
        (root / "skills/zh" / section / slug for section in SECTIONS if (root / "skills/zh" / section / slug / "SKILL.md").is_file()),
        None,
    )
    en_dir = next(
        (root / "skills/en" / section / slug for section in SECTIONS if (root / "skills/en" / section / slug / "SKILL.md").is_file()),
        None,
    )
    evidence_paths = [
        path.relative_to(root).as_posix()
        for path in (zh_dir, en_dir)
        if path is not None
    ]
    if zh_dir is None or en_dir is None:
        return missing_dimensions("UNKNOWN", "bilingual package not found"), evidence_paths

    zh_fm = frontmatter(zh_dir / "SKILL.md")
    en_fm = frontmatter(en_dir / "SKILL.md")
    zh_name = str(zh_fm.get("name", ""))
    en_name = str(en_fm.get("name", ""))
    zh_description = str(zh_fm.get("description", "")).strip()
    en_description = str(en_fm.get("description", "")).strip()

    dimensions: dict[str, Any] = {}
    dimensions["name"] = dimension(
        "name",
        level(zh_name == slug, en_name == slug),
        [f"{zh_dir.relative_to(root).as_posix()}/SKILL.md", f"{en_dir.relative_to(root).as_posix()}/SKILL.md"],
        f"zh={zh_name or 'MISSING'} en={en_name or 'MISSING'}",
    )
    dimensions["purpose"] = dimension(
        "purpose",
        level(bool(zh_description), bool(en_description)),
        [f"{zh_dir.relative_to(root).as_posix()}/SKILL.md", f"{en_dir.relative_to(root).as_posix()}/SKILL.md"],
        f"zh_chars={len(zh_description)} en_chars={len(en_description)}",
    )

    zh_prompt = prompt_for(zh_dir, slug)
    en_prompt = prompt_for(en_dir, slug)
    section_specs = {
        "inputs": (("输入",), ("input",)),
        "outputs": (("输出", "交付格式"), ("output", "delivery", "report")),
        "decision_logic": (
            ("执行规则", "判定", "决策", "发现", "评审", "验收", "分派", "门禁", "限制执行"),
            ("execution rule", "decision", "finding", "review", "accept", "gate", "dispatch", "oracle"),
        ),
    }
    for dimension_name, (zh_prefixes, en_prefixes) in section_specs.items():
        zh_section = find_section(zh_prompt, zh_prefixes) if zh_prompt else None
        en_section = find_section(en_prompt, en_prefixes) if en_prompt else None
        evidence = []
        if zh_prompt is not None:
            evidence.append(zh_prompt.relative_to(root).as_posix())
        if en_prompt is not None:
            evidence.append(en_prompt.relative_to(root).as_posix())
        headings = [section[0] for section in (zh_section, en_section) if section is not None]
        dimensions[dimension_name] = dimension(
            dimension_name,
            level(zh_section is not None, en_section is not None),
            evidence,
            "headings=" + " | ".join(headings) if headings else "section not found",
        )

    has_workflow = bool(workflow and workflow.strip())
    dimensions["workflow_role"] = dimension(
        "workflow_role",
        "FULL" if has_workflow else "NONE",
        [REGISTRY_REL] if has_workflow else [],
        "registry workflow recorded" if has_workflow else "no registry workflow role recorded",
    )
    return dimensions, evidence_paths


def alias_targets(slug: str, registry: dict[str, Any]) -> dict[str, Any] | None:
    for candidate in registry.get("candidates", []):
        if not isinstance(candidate, dict) or candidate.get("slug") != slug:
            continue
        target = candidate.get("target")
        if isinstance(target, str) and target.strip():
            targets = [item.strip() for item in target.split(",") if item.strip()]
            if not targets:
                return None
            return {
                "source": "registry.candidates",
                "targets": targets,
                "conclusion": candidate.get("conclusion"),
                "review_state": candidate.get("decision_state"),
            }
    for review in registry.get("match_reviews", []):
        if not isinstance(review, dict) or review.get("candidate") != slug:
            continue
        targets = [str(item) for item in review.get("target_skills", []) if str(item)]
        if targets:
            return {
                "source": "registry.match_reviews",
                "targets": targets,
                "conclusion": review.get("conclusion"),
                "review_state": review.get("review_state"),
            }
    return None


def registry_workflow(slug: str, registry: dict[str, Any]) -> str | None:
    for skill in registry.get("skills", []):
        if isinstance(skill, dict) and skill.get("slug") == slug:
            workflow = skill.get("workflow")
            return str(workflow) if isinstance(workflow, str) else None
    return None


def registry_candidate_docs_evidence(slug: str, registry: dict[str, Any]) -> list[str]:
    """Return non-Skill evidence paths recorded on the matching registry candidate."""
    for candidate in registry.get("candidates", []):
        if not isinstance(candidate, dict) or candidate.get("slug") != slug:
            continue
        paths = candidate.get("target_evidence_paths", [])
        if not isinstance(paths, list):
            return []
        return [
            str(path)
            for path in paths
            if isinstance(path, str) and path.startswith("docs/") and ".." not in path.split("/")
        ]
    return []


def match_candidate(
    candidate: dict[str, str],
    inventory: dict[str, Any],
    registry: dict[str, Any],
    root: Path,
) -> dict[str, Any]:
    slug = candidate["slug"]
    record = inventory["_entries"].get(slug)
    row: dict[str, Any] = {
        **candidate,
        "approval": candidate.get("approval", "Pending"),
        "match_state": "UNKNOWN",
        "target": None,
        "match_note": "",
        "register_conclusion": None,
        "dimensions": missing_dimensions(),
        "evidence_paths": [],
    }
    if record is not None and record["languages"] == set(LANGUAGES):
        row["match_state"] = "EXACT_NAME"
        row["target"] = slug
        row["match_note"] = "bilingual package name matches the candidate slug"
        dimensions, evidence_paths = extract_dimensions(root, slug, registry_workflow(slug, registry))
        row["dimensions"] = dimensions
        row["evidence_paths"] = evidence_paths
    elif record is not None:
        row["match_state"] = "PARTIAL_LANGUAGE"
        row["target"] = slug
        row["match_note"] = "only one language package exists"
        dimensions, evidence_paths = extract_dimensions(root, slug, registry_workflow(slug, registry))
        row["dimensions"] = dimensions
        row["evidence_paths"] = evidence_paths
    else:
        alias = alias_targets(slug, registry)
        if alias and any(target in inventory["_entries"] for target in alias["targets"]):
            target = next(target for target in alias["targets"] if target in inventory["_entries"])
            row["match_state"] = "ALIAS_MATCH"
            row["target"] = target
            row["match_note"] = f"candidate name is recorded as {alias['conclusion']} targeting {target}"
            row["register_conclusion"] = alias
            dimensions, evidence_paths = extract_dimensions(root, target, registry_workflow(target, registry))
            row["dimensions"] = dimensions
            row["evidence_paths"] = evidence_paths
        else:
            row["match_note"] = "no bilingual package and no registry alias; this is UNKNOWN, not a gap or a NEW decision"
    if record is not None:
        for candidate_record in registry.get("candidates", []):
            if isinstance(candidate_record, dict) and candidate_record.get("slug") == slug:
                row["register_conclusion"] = {
                    "source": "registry.candidates",
                    "targets": [str(candidate_record.get("target", ""))],
                    "conclusion": candidate_record.get("conclusion"),
                    "review_state": candidate_record.get("decision_state"),
                }
                break
    docs_evidence = registry_candidate_docs_evidence(slug, registry)
    if docs_evidence:
        row["evidence_paths"] = list(dict.fromkeys([*row["evidence_paths"], *docs_evidence]))
    return row


def summarize(rows: list[dict[str, Any]], inventory: dict[str, Any]) -> dict[str, Any]:
    state_counts = {state: 0 for state in MATCH_STATES}
    by_priority: dict[str, dict[str, int]] = {}
    dimension_counts: dict[str, dict[str, int]] = {
        dimension_name: {level_value: 0 for level_value in LEVELS} for dimension_name in DIMENSIONS
    }
    for row in rows:
        state = row["match_state"]
        state_counts[state] += 1
        priority = row["source_priority"]
        by_priority.setdefault(priority, {match_state: 0 for match_state in MATCH_STATES})[state] += 1
        if state in {"EXACT_NAME", "ALIAS_MATCH", "PARTIAL_LANGUAGE"}:
            for dimension_name in DIMENSIONS:
                dimension_counts[dimension_name][row["dimensions"][dimension_name]["level"]] += 1
    p0_unknown = [row["slug"] for row in rows if row["source_priority"] == "P0" and row["match_state"] == "UNKNOWN"]
    p1_unknown = [row["slug"] for row in rows if row["source_priority"] == "P1" and row["match_state"] == "UNKNOWN"]
    return {
        "candidate_count": len(rows),
        "state_counts": state_counts,
        "by_priority": {priority: by_priority[priority] for priority in ("P0", "P1", "P2", "Unassigned") if priority in by_priority},
        "dimension_counts": dimension_counts,
        "p0_unknown": p0_unknown,
        "p1_unknown_count": len(p1_unknown),
        "inventory": {key: value for key, value in inventory.items() if not key.startswith("_")},
    }


def build_payload(input_path: Path, repo_root: Path) -> dict[str, Any]:
    ledger = json.loads(input_path.read_text(encoding="utf-8"))
    candidates = ledger.get("candidates")
    if not isinstance(candidates, list) or not candidates:
        raise ValueError("vendored candidate ledger has no candidates")
    registry = load_registry(repo_root / REGISTRY_REL)
    inventory = scan_inventory(repo_root)
    rows = [match_candidate(candidate, inventory, registry, repo_root) for candidate in candidates]
    summary = summarize(rows, inventory)
    return {
        "schema_version": 1,
        "source": {
            "candidates": input_path.relative_to(repo_root).as_posix(),
            "package": ledger.get("package", {}).get("name"),
            "package_audit": ledger.get("package", {}).get("audit"),
            "baseline": ledger.get("baseline"),
        },
        "summary": summary,
        "candidates": rows,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default=DEFAULT_INPUT, type=Path)
    parser.add_argument("--repo-root", default=ROOT, type=Path)
    parser.add_argument("--output", default=DEFAULT_OUTPUT, type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    payload = build_payload(args.input.resolve(), args.repo_root.resolve())
    rendered = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    output = args.output.resolve()
    summary = payload["summary"]
    print(
        "candidates={count} exact={exact} alias={alias} partial={partial} unknown={unknown}".format(
            count=summary["candidate_count"],
            exact=summary["state_counts"]["EXACT_NAME"],
            alias=summary["state_counts"]["ALIAS_MATCH"],
            partial=summary["state_counts"]["PARTIAL_LANGUAGE"],
            unknown=summary["state_counts"]["UNKNOWN"],
        )
    )
    print(f"p0_unknown={len(summary['p0_unknown'])} p1_unknown={summary['p1_unknown_count']}")
    if args.check:
        if not output.is_file() or output.read_text(encoding="utf-8") != rendered:
            print(f"candidate reconciliation is stale relative to the current skill tree: {output}")
            return 1
        return 0
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(rendered, encoding="utf-8")
    print(f"output={output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
