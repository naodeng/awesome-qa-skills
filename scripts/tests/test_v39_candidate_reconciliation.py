from __future__ import annotations

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import yaml

from scripts.import_v39_review_package import build_payload as build_import_payload
from scripts.import_v39_review_package import parse_ledger
from scripts.reconcile_v39_candidates import build_payload as build_reconciliation_payload
from scripts.reconcile_v39_candidates import extract_dimensions, scan_inventory


LEDGER = """\
| ID | Skill | 原优先级 | 设计来源 | 审批 |
|---|---|---|---|---|
| QA-001 | exact-skill | P0 | SPECIALIZED_DESIGNS_001_059.md | Pending |
| QA-002 | alias-candidate | P1 | SPECIALIZED_DESIGNS_060_092.md | Pending |
| QA-003 | missing-skill | P0 | SPECIALIZED_DESIGNS_125_148.md | Pending |
"""


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def make_package(root: Path) -> Path:
    package = root / "package"
    for relative in (
        "README.md",
        "REVIEW.md",
        "baseline-review/START_HERE.md",
        "baseline-review/GLOBAL_REVIEW.md",
        "baseline-review/DECISION_RULES.md",
        "baseline-review/M0_BACKLOG.md",
        "baseline-review/QD_DEPENDENCY_CHECK.md",
    ):
        write_text(package / relative, "# fixture\n")
    write_text(package / "baseline-review/CANDIDATE_LEDGER.md", LEDGER)
    write_text(
        package / "baseline-review/AUDIT.json",
        json.dumps({"source_files": 8, "candidate_count": 3, "approved_pending": 3}),
    )
    return package


def make_skill(root: Path, language: str, slug: str, version: str = "1.0.0") -> None:
    directory = root / "skills" / language / "testing-types" / slug
    write_text(
        directory / "SKILL.md",
        "---\n"
        f'name: {slug}\n'
        f'description: Use this skill when reviewing {slug} evidence; triggers include {slug}.\n'
        "license: PolyForm-Noncommercial-1.0.0\n"
        "metadata:\n"
        f'  version: "{version}"\n'
        "---\n\n"
        f"# {slug}\n\n## How to Use\n\n1. Read the prompt.\n",
    )
    if language == "zh":
        prompt = "## 输入\n\n需求条款。\n\n## 输出\n\n发现合同。\n\n## 执行规则\n\n保留来源。\n"
    else:
        prompt = "## Input\n\nRequirement clauses.\n\n## Output\n\nFinding contract.\n\n## Execution Rules\n\nKeep sources.\n"
    write_text(directory / "prompts" / f"{slug}.md", f"# {slug}\n\n{prompt}")


def make_repository(root: Path) -> None:
    make_skill(root, "zh", "exact-skill")
    make_skill(root, "en", "exact-skill")
    write_text(
        root / "docs/governance/skill-governance-registry.yaml",
        yaml.safe_dump(
            {
                "skills": [
                    {
                        "slug": "exact-skill",
                        "workflow": "fixture workflow role",
                    }
                ],
                "candidates": [
                    {
                        "slug": "alias-candidate",
                        "target": "exact-skill",
                        "conclusion": "MERGE",
                        "decision_state": "REVIEWED_WITH_LIMITATION",
                        "target_evidence_paths": [
                            "skills/zh/testing-types/exact-skill/SKILL.md",
                            "docs/reviews/example-review.md",
                        ],
                    }
                ],
                "match_reviews": [],
            }
        ),
    )


def write_ledger(root: Path, candidates: list[dict[str, str]]) -> Path:
    path = root / "docs/governance/data/v39-candidates.json"
    payload = {
        "schema_version": 1,
        "package": {"name": "fixture", "audit": {}, "files": []},
        "baseline": {"commit": "fixture-commit", "tree": "fixture-tree"},
        "candidates": candidates,
    }
    write_text(path, json.dumps(payload))
    return path


class ImportPackageTest(unittest.TestCase):
    def test_parse_ledger_keeps_priority_and_approval(self):
        candidates = parse_ledger(LEDGER)
        self.assertEqual([candidate["id"] for candidate in candidates], ["QA-001", "QA-002", "QA-003"])
        self.assertEqual(candidates[0]["source_priority"], "P0")
        self.assertEqual(candidates[0]["approval"], "Pending")

    def test_parse_ledger_rejects_duplicate_ids(self):
        duplicated = LEDGER + "| QA-001 | other-skill | P0 | x | Pending |\n"
        with self.assertRaises(ValueError):
            parse_ledger(duplicated)

    def test_import_payload_records_hashes_and_audit(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            package = make_package(root)
            payload = build_import_payload(package, root)
            self.assertEqual(len(payload["candidates"]), 3)
            self.assertEqual(payload["package"]["audit"]["candidate_count"], 3)
            self.assertEqual(payload["package"]["priority_counts"], {"P0": 2, "P1": 1, "P2": 0, "Unassigned": 0})
            self.assertGreater(len(payload["package"]["files"]), 0)
            self.assertTrue(all(len(record["sha256"]) == 64 for record in payload["package"]["files"]))


class ReconcileTest(unittest.TestCase):
    def test_inventory_counts_bilingual_packages(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_repository(root)
            inventory = scan_inventory(root)
            self.assertEqual(inventory["logical_skills"], 1)
            self.assertEqual(inventory["directories"], 2)
            self.assertEqual(inventory["missing_language"], [])
            self.assertEqual(inventory["sections"]["testing-types"], {"zh": 1, "en": 1, "logical": 1})

    def test_six_dimensions_are_full_when_both_languages_have_sections(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_repository(root)
            dimensions, evidence = extract_dimensions(root, "exact-skill", "fixture workflow role")
            self.assertEqual({name: value["level"] for name, value in dimensions.items()}, {
                "name": "FULL",
                "purpose": "FULL",
                "inputs": "FULL",
                "outputs": "FULL",
                "decision_logic": "FULL",
                "workflow_role": "FULL",
            })
            self.assertIn("skills/zh/testing-types/exact-skill", evidence)

    def test_reconciliation_classifies_exact_alias_and_unknown(self):
        with TemporaryDirectory() as temporary:
            root = Path(temporary)
            make_repository(root)
            input_path = write_ledger(
                root,
                [
                    {
                        "id": "QA-001",
                        "slug": "exact-skill",
                        "source_priority": "P0",
                        "design_source": "fixture",
                        "approval": "Pending",
                    },
                    {
                        "id": "QA-002",
                        "slug": "alias-candidate",
                        "source_priority": "P1",
                        "design_source": "fixture",
                        "approval": "Pending",
                    },
                    {
                        "id": "QA-003",
                        "slug": "missing-skill",
                        "source_priority": "P0",
                        "design_source": "fixture",
                        "approval": "Pending",
                    },
                ],
            )
            payload = build_reconciliation_payload(input_path, root)
            rows = {row["slug"]: row for row in payload["candidates"]}
            self.assertEqual(rows["exact-skill"]["match_state"], "EXACT_NAME")
            self.assertEqual(rows["alias-candidate"]["match_state"], "ALIAS_MATCH")
            self.assertEqual(rows["alias-candidate"]["target"], "exact-skill")
            self.assertEqual(rows["alias-candidate"]["register_conclusion"]["conclusion"], "MERGE")
            self.assertIn("docs/reviews/example-review.md", rows["alias-candidate"]["evidence_paths"])
            self.assertNotIn(
                "skills/zh/testing-types/exact-skill/SKILL.md",
                rows["alias-candidate"]["evidence_paths"],
            )
            self.assertEqual(rows["missing-skill"]["match_state"], "UNKNOWN")
            self.assertEqual(rows["missing-skill"]["dimensions"]["name"]["level"], "UNKNOWN")
            self.assertEqual(payload["summary"]["state_counts"], {
                "EXACT_NAME": 1,
                "ALIAS_MATCH": 1,
                "PARTIAL_LANGUAGE": 0,
                "UNKNOWN": 1,
            })
            self.assertEqual(payload["summary"]["p0_unknown"], ["missing-skill"])


if __name__ == "__main__":
    unittest.main()
