from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from scripts.check_skill_quality_profile import (
    CONDITIONAL_LEVEL_CHECKS, DOMAIN_CHECK, LEVEL_CHECKS, OBSERVED_CHECKS, audit_snapshot, changed_paths,
    digest, package_manifest, recommend, repo_file, validate_profile,
)

REPO_ROOT = Path(__file__).resolve().parents[2]


class QualityProfileTests(unittest.TestCase):
    def test_validate_all_requires_both_registered_profiles(self):
        profiles = self.root / "docs/governance/data/skill-quality-profiles"
        profiles.mkdir(parents=True)
        command = [sys.executable, str(REPO_ROOT / "scripts/check_skill_quality_profile.py"),
                   "--root", str(self.root), "validate-all"]
        for present in (None, "en", "zh"):
            with self.subTest(present=present):
                if present:
                    path = profiles / f"functional-testing-{present}.json"
                    path.write_text("{}")
                result = subprocess.run(command, capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                report = json.loads(result.stdout)
                self.assertEqual(report["status"], "FAIL")
                for lang in ("zh", "en"):
                    if lang != present:
                        key = f"docs/governance/data/skill-quality-profiles/functional-testing-{lang}.json"
                        self.assertIn("missing registered profile", report["findings"][key])
                if present:
                    path.unlink()

    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.skill = self.root / "skills/zh/testing-types/sample"
        self.skill.mkdir(parents=True)
        (self.skill / "SKILL.md").write_text("sample", encoding="utf-8")
        self.hash = package_manifest(self.skill)[0]
        self.profile = {
            "schema": "skill-quality-profile/v1",
            "skill_dir": self.skill.relative_to(self.root).as_posix(),
            "package_sha256": self.hash, "language": "zh", "target_level": "L2",
            "attained_level": None, "highest_evidence_level": None,
            "domains": {f"Q{i}": "UNASSESSED" for i in range(1, 8)},
            "domain_evidence_levels": {f"Q{i}": None for i in range(1, 8)},
            "domain_evidence": {}, "evidence": [], "claims": [],
        }

    def save(self, name, value):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(value), encoding="utf-8")
        return {"id": path.stem, "path": name, "sha256": digest(path)}

    def run_evidence(self):
        raw = self.root / "runs/raw.json"
        raw.parent.mkdir()
        raw.write_text('{"cases": [{"case_id": "basic", "status": "PASS"}]}', encoding="utf-8")
        return self.save("runs/run.json", {
            "record_version": "skill-up-run-manifest/v1", "run_id": "run-1", "skill_id": "sample",
            "skill_package_sha256": self.hash, "status": "PASS", "input_fingerprint": "abc",
            "input_fingerprint_after": "abc", "cases": [{"case_id": "basic", "status": "PASS"}],
            "process_exit_code": 0,
            "raw_report_path": "raw.json", "raw_report_sha256": digest(raw),
        })

    def observation(self, check, scope, source):
        return self.save(f"evidence/{check}.json", {
            "schema": "skill-quality-observation/v1", "check": check, "status": "PASS",
            "package_sha256": self.hash, "scope": scope, "artifacts": [source],
            "metadata": {"run_id": "run", "host": "test-host", "model": "test-model",
                         "task_id": "task", "with_run_id": "with", "without_run_id": "without",
                         "project": "test-project", "owner": "test-owner",
                         "run_ids": ["run-1", "run-2"], "environments": ["a", "b"]}})

    def test_unassessed_profile_is_valid(self):
        self.assertEqual(validate_profile(self.profile, self.root), [])

    def test_json_profile_starter_matches_validator(self):
        starter = json.loads((REPO_ROOT / "docs/skill-quality-engineering/templates/SKILL_QUALITY_PROFILE_STARTER.json").read_text(encoding="utf-8"))
        starter.update(skill_dir=self.skill.relative_to(self.root).as_posix(), package_sha256=self.hash,
                       language="zh", scope="sample scope")
        self.assertEqual(validate_profile(starter, self.root), [])

    def test_stale_package_and_unbacked_pass_are_rejected(self):
        (self.skill / "SKILL.md").write_text("changed", encoding="utf-8")
        self.profile["domains"]["Q4"] = "PASS"
        self.profile["claims"] = [{"id": "c", "kind": "behavior", "scope": "task",
                                   "status": "PASS", "evidence_ids": []}]
        errors = validate_profile(self.profile, self.root)
        self.assertTrue(any("package hash" in e for e in errors))
        self.assertTrue(any("Q4" in e for e in errors))
        self.assertTrue(any("requires evidence" in e for e in errors))

    def test_run_supports_only_its_configured_eval(self):
        self.profile["evidence"] = [self.run_evidence()]
        claim = {"id": "c", "kind": "eval_pass", "scope": "configured_eval:run-1",
                 "status": "PASS", "evidence_ids": ["run"]}
        self.profile["claims"] = [claim]
        self.assertEqual(validate_profile(self.profile, self.root), [])
        claim["kind"] = "selection"
        self.assertTrue(validate_profile(self.profile, self.root))
        claim["kind"] = "eval_pass"
        claim["scope"] = "configured_eval:other"
        self.assertTrue(validate_profile(self.profile, self.root))

    def test_raw_report_and_manifest_mutation_are_detected(self):
        self.profile["evidence"] = [self.run_evidence()]
        (self.root / "runs/raw.json").write_text("changed", encoding="utf-8")
        self.assertTrue(any("raw report" in e for e in validate_profile(self.profile, self.root)))
        (self.root / "runs/run.json").write_text("{}", encoding="utf-8")
        self.assertTrue(any("source hash" in e for e in validate_profile(self.profile, self.root)))

    def test_review_requires_sources_and_matching_level(self):
        source = self.save("evidence/source.json", {"observation": "fixture"})
        review = self.save("evidence/review.json", {
            "schema": "skill-quality-review/v1", "skill_id": "sample", "package_sha256": self.hash,
            "status": "PASS", "reviewer": "reviewer", "scope": "sample text task",
            "supports": ["behavior"], "domains": ["Q4"], "checks": ["behavior_observed"],
            "artifacts": [source, self.observation("behavior_observed", "sample text task", source)],
        })
        self.profile.update(evidence=[review],
                            domain_evidence={"Q4": ["review"]},
                            domain_evidence_levels={**self.profile["domain_evidence_levels"], "Q4": "E2"},
                            highest_evidence_level="E2",
                            claims=[{"id": "c", "kind": "behavior", "scope": "sample text task",
                                     "status": "PASS", "evidence_ids": ["review"]}])
        self.profile["domains"]["Q4"] = "PASS"
        self.assertEqual(validate_profile(self.profile, self.root), [])
        self.profile.update(attained_level="L3", level_review="review")
        self.assertTrue(any("level" in e for e in validate_profile(self.profile, self.root)))
        (self.root / "evidence/source.json").write_text("{}", encoding="utf-8")
        self.assertTrue(any("artifact hash" in e for e in validate_profile(self.profile, self.root)))

    def test_level_requires_all_cumulative_scoped_checks_and_domains(self):
        source = self.save("evidence/source.json", {"observation": "fixture"})
        checks = sorted(set().union(*LEVEL_CHECKS.values()) | set(DOMAIN_CHECK.values()))
        common = {"schema": "skill-quality-review/v1", "skill_id": "sample",
                  "package_sha256": self.hash, "status": "PASS", "reviewer": "reviewer",
                  "scope": "sample scope", "supports": [], "artifacts": [source]}
        observed = self.save("evidence/observed.json", {
            **common, "checks": checks, "domains": ["Q1", "Q2", "Q3", "Q4", "Q6", "Q7"],
            "artifacts": [source] + [self.observation(c, "sample scope", source)
                                     for c in checks if c in OBSERVED_CHECKS]})
        decision = self.save("evidence/decision.json", {
            **common, "attained_level": "L4",
            "requirements": {c: ({"status": "PASS", "applicability": "required",
                                  "evidence_ids": ["observed"]} if c in CONDITIONAL_LEVEL_CHECKS
                                 else {"status": "PASS", "evidence_ids": ["observed"]})
                             for c in checks}})
        self.profile.update(scope="sample scope", attained_level="L4", level_review="decision",
                            evidence=[observed, decision])
        self.assertTrue(any("level requires" in e for e in validate_profile(self.profile, self.root)))
        for domain in ("Q1", "Q2", "Q3", "Q4", "Q6", "Q7"):
            self.profile["domains"][domain] = "PASS"
            self.profile["domain_evidence"][domain] = ["observed"]
            self.profile["domain_evidence_levels"][domain] = "E4"
        self.profile["highest_evidence_level"] = "E4"
        self.assertEqual(validate_profile(self.profile, self.root), [])
        self.profile["scope"] = "other"
        self.assertTrue(any("scope" in e for e in validate_profile(self.profile, self.root)))
        self.profile["scope"] = "sample scope"
        path = self.root / decision["path"]
        record = json.loads(path.read_text())
        record["requirements"]["runtime"]["evidence_ids"] = ["decision"]
        path.write_text(json.dumps(record))
        decision["sha256"] = digest(path)
        self.assertTrue(any("runtime" in e for e in validate_profile(self.profile, self.root)))
        observed_path = self.root / observed["path"]
        observed_record = json.loads(observed_path.read_text(encoding="utf-8"))
        observed_record["checks"].remove("negative")
        observed_record["artifacts"] = [
            artifact for artifact in observed_record["artifacts"]
            if json.loads((self.root / artifact["path"]).read_text(encoding="utf-8")).get("check") != "negative"
        ]
        observed_path.write_text(json.dumps(observed_record), encoding="utf-8")
        observed["sha256"] = digest(observed_path)
        record["requirements"]["runtime"]["evidence_ids"] = ["observed"]
        record["requirements"]["negative"] = {
            "status": "NOT_RUN", "applicability": "not_applicable",
            "reason": "No negative-trigger risk in this scope", "evidence_ids": []}
        path.write_text(json.dumps(record), encoding="utf-8")
        decision["sha256"] = digest(path)
        self.assertEqual(validate_profile(self.profile, self.root), [])
        record["requirements"]["negative"].pop("applicability")
        path.write_text(json.dumps(record), encoding="utf-8")
        decision["sha256"] = digest(path)
        self.assertTrue(any("applicability" in e for e in validate_profile(self.profile, self.root)))

    def test_claim_requires_specific_review_check(self):
        source = self.save("evidence/source.json", {"observation": "fixture"})
        review = self.save("evidence/review.json", {
            "schema": "skill-quality-review/v1", "skill_id": "sample", "package_sha256": self.hash,
            "status": "PASS", "reviewer": "reviewer", "scope": "task", "supports": ["uplift"],
            "artifacts": [source, self.observation("behavior_observed", "task", source)],
            "checks": ["behavior_observed"]})
        self.profile.update(evidence=[review], claims=[{
            "id": "c", "kind": "uplift", "status": "PASS", "scope": "task", "evidence_ids": ["review"]}])
        self.assertTrue(any("controlled_uplift" in e for e in validate_profile(self.profile, self.root)))

    def test_static_review_cannot_pass_runtime_domains(self):
        source = self.save("evidence/static.json", {"note": "static checks only"})
        record = {"schema": "skill-quality-review/v1", "skill_id": "sample", "package_sha256": self.hash,
                  "status": "PASS", "reviewer": "reviewer", "scope": "static",
                  "supports": [], "domains": ["Q4", "Q5", "Q6"], "checks": ["specification"],
                  "artifacts": [source]}
        review = self.save("evidence/review.json", record)
        self.profile["evidence"] = [review]
        for domain in ("Q4", "Q5", "Q6"):
            self.profile["domains"][domain] = "PASS"
            self.profile["domain_evidence"][domain] = ["review"]
        self.assertTrue(validate_profile(self.profile, self.root))
        record["checks"] = ["behavior_observed", "controlled_uplift", "runtime_compatibility"]
        review.update(self.save("evidence/review.json", record))
        self.assertTrue(any("observation" in e for e in validate_profile(self.profile, self.root)))

    def test_selection_requires_implicit_trace(self):
        trace = self.root / "trace.jsonl"
        event = {"type": "skill.selection", "skill": "sample", "mode": "explicit", "selected": True}
        trace.write_text(json.dumps(event) + "\n")
        source = {"path": "trace.jsonl", "sha256": digest(trace)}
        observation = {"schema": "skill-quality-observation/v1", "check": "selection_trace",
                       "status": "PASS", "package_sha256": self.hash, "scope": "task",
                       "metadata": {"run_id": "r", "host": "h", "model": "m", "trace_path": "trace.jsonl"},
                       "artifacts": [source]}
        obs = self.save("observation.json", observation)
        review = {"schema": "skill-quality-review/v1", "skill_id": "sample", "package_sha256": self.hash,
                  "status": "PASS", "reviewer": "reviewer", "scope": "task", "supports": ["selection"],
                  "checks": ["selection_trace"], "artifacts": [obs]}
        ref = self.save("review.json", review)
        self.profile.update(evidence=[ref], claims=[{"id": "c", "kind": "selection",
                            "status": "PASS", "scope": "task", "evidence_ids": ["review"]}])
        self.assertTrue(any("implicit" in e for e in validate_profile(self.profile, self.root)))
        event["mode"] = "implicit"
        trace.write_text(json.dumps(event) + "\n")
        source["sha256"] = digest(trace)
        obs.update(self.save("observation.json", observation))
        review["artifacts"] = [obs]
        ref.update(self.save("review.json", review))
        self.assertEqual(validate_profile(self.profile, self.root), [])

    def test_inheritance_requires_provenance_and_impact(self):
        source = self.save("evidence/source.json", {"observation": "fixture"})
        old_hash = "a" * 64
        previous = self.save("evidence/previous.json", {
            "schema": "skill-quality-review/v1", "package_sha256": old_hash})
        record = {"schema": "skill-quality-review/v1", "skill_id": "sample", "package_sha256": self.hash,
                  "status": "PASS", "reviewer": "reviewer", "scope": "task", "supports": ["behavior"],
                  "checks": ["behavior_observed"],
                  "artifacts": [source, previous, self.observation("behavior_observed", "task", source)]}
        review = self.save("evidence/review.json", record)
        self.profile["evidence"] = [review]
        self.assertTrue(any("inheritance" in e for e in validate_profile(self.profile, self.root)))
        record["inheritance"] = {"previous_package_sha256": old_hash, "source": previous}
        review.update(self.save("evidence/review.json", record))
        self.assertTrue(any("inheritance" in e for e in validate_profile(self.profile, self.root)))
        record["inheritance"].update(rationale="Only formatting changed", changed_areas="layout",
                                     revalidation="No behavior changes; package checks rerun")
        review.update(self.save("evidence/review.json", record))
        self.assertEqual(validate_profile(self.profile, self.root), [])

    def test_nested_native_evidence_requires_matching_inheritance(self):
        previous = self.run_evidence()
        manifest_path = self.root / previous["path"]
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        old_hash = "a" * 64
        raw = self.save("runs/raw.json", {"cases": [{"case_id": "basic", "status": "FAIL"}]})
        manifest.update(skill_package_sha256=old_hash, status="FAIL", process_exit_code=1,
                        cases=[{"case_id": "basic", "status": "FAIL"}], raw_report_sha256=raw["sha256"])
        previous.update(self.save(previous["path"], manifest))
        observation = self.observation("behavior_observed", "task", previous)
        record = {"schema": "skill-quality-review/v1", "skill_id": "sample", "package_sha256": self.hash,
                  "status": "PASS", "reviewer": "reviewer", "scope": "task", "supports": ["behavior"],
                  "domains": ["Q4"], "checks": ["behavior_observed"], "artifacts": [observation]}
        review = self.save("evidence/review.json", record)
        self.profile.update(evidence=[review], domain_evidence={"Q4": ["review"]},
                            domain_evidence_levels={**self.profile["domain_evidence_levels"], "Q4": "E2"},
                            highest_evidence_level="E2", claims=[{
                                "id": "c", "kind": "behavior", "scope": "task", "status": "PASS",
                                "evidence_ids": ["review"]}])
        self.profile["domains"]["Q4"] = "PASS"
        self.assertTrue(any("inheritance" in e for e in validate_profile(self.profile, self.root)))

        previous = self.save("evidence/previous.json", {
            "schema": "skill-quality-review/v1", "package_sha256": old_hash, "status": "PASS"})
        record["artifacts"] = [self.observation("behavior_observed", "task", previous)]
        record["inheritance"] = {"previous_package_sha256": old_hash, "source": previous,
                                 "rationale": "Reviewed unchanged behavior", "changed_areas": "formatting",
                                 "revalidation": "Rechecked the affected scope"}
        review.update(self.save("evidence/review.json", record))
        self.assertEqual(validate_profile(self.profile, self.root), [])

        other = self.save("evidence/other.json", {
            "schema": "skill-quality-review/v1", "package_sha256": "b" * 64})
        observation = self.observation("behavior_observed", "task", other)
        record["artifacts"] = [observation]
        review.update(self.save("evidence/review.json", record))
        self.assertTrue(any("inheritance" in e for e in validate_profile(self.profile, self.root)))

        other = self.save("evidence/other.json", {"schema": "skill-quality-review/v1"})
        record["artifacts"] = [self.observation("behavior_observed", "task", other)]
        review.update(self.save("evidence/review.json", record))
        self.assertTrue(any("package SHA-256" in e for e in validate_profile(self.profile, self.root)))

    def test_unstable_run_and_duplicate_ids_are_rejected(self):
        item = self.run_evidence()
        path = self.root / item["path"]
        data = json.loads(path.read_text())
        data["input_fingerprint_after"] = "changed"
        path.write_text(json.dumps(data), encoding="utf-8")
        item["sha256"] = digest(path)
        self.profile["evidence"] = [item, item]
        errors = validate_profile(self.profile, self.root)
        self.assertTrue(any("stable PASS" in e for e in errors))
        self.assertTrue(any("duplicate" in e for e in errors))

    def test_external_paths_and_symlink_escape_are_rejected(self):
        (self.root / "escape").symlink_to(self.root.parent)
        for path in ("../outside", "/etc/passwd", "escape"):
            with self.assertRaises(ValueError):
                repo_file(self.root, path)

    def test_impact_separates_shared_and_package_changes(self):
        result = recommend(["skills/zh/testing-types/sample/scripts/run.py",
                            "skills/en/testing-types/sample/evals/cases/a.yaml", "README.md"])
        self.assertIn("side_effects", result["skills"]["skills/zh/testing-types/sample"]["recommended_checks"])
        self.assertIn("eval_review", result["skills"]["skills/en/testing-types/sample"]["recommended_checks"])
        self.assertEqual(result["shared_files_for_review"], ["README.md"])

    def test_git_impact_includes_untracked_and_staged_files(self):
        def git(*args):
            return subprocess.run(["git", *args], cwd=self.root, capture_output=True, check=True)
        git("init")
        git("add", ".")
        git("-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "-m", "fixture")
        (self.skill / "SKILL.md").write_text("changed", encoding="utf-8")
        git("add", "skills")
        (self.root / "new file").write_text("new", encoding="utf-8")
        self.assertEqual(set(changed_paths(self.root, "HEAD")),
                         {"skills/zh/testing-types/sample/SKILL.md", "new file"})

    def test_snapshot_reports_changed_and_added_files(self):
        manifest = {"files": [{"path": "skills/zh/testing-types/sample/SKILL.md",
                               "sha256": self.hash}]}
        (self.skill / "SKILL.md").write_text("changed", encoding="utf-8")
        (self.skill / "new.md").write_text("new", encoding="utf-8")
        result = audit_snapshot(self.root, manifest)["skills/zh/testing-types/sample"]
        self.assertEqual(result["changed_or_missing"], ["skills/zh/testing-types/sample/SKILL.md"])
        self.assertEqual(result["added"], ["skills/zh/testing-types/sample/new.md"])
        with self.assertRaises(ValueError):
            audit_snapshot(self.root, {"files": [{"path": "../outside", "sha256": "x"}]})


if __name__ == "__main__":
    unittest.main()
