from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import json

from scripts import generate_skill_governance_inventory as inventory


class GovernanceInventoryTest(unittest.TestCase):
    def test_physical_inventory_check_reports_drift_without_overwriting(self):
        from scripts import generate_skill_inventory as physical
        with TemporaryDirectory() as temp, patch.object(physical, "ROOT", Path(temp)):
            snapshot = Path(temp) / "docs/generated/skill-inventory.md"
            snapshot.parent.mkdir(parents=True)
            snapshot.write_text("stale", encoding="utf-8")
            with patch("sys.argv", ["generate_skill_inventory.py", "--check"]):
                with self.assertRaises(SystemExit) as error:
                    physical.main()
                self.assertNotEqual(error.exception.code, 0)
                self.assertEqual(snapshot.read_text(encoding="utf-8"), "stale")
            with patch("sys.argv", ["generate_skill_inventory.py"]):
                physical.main()
            with patch("sys.argv", ["generate_skill_inventory.py", "--check"]):
                physical.main()

    def write_package(self, root: Path, lang: str, slug: str, *, skill: bool = True, inline_cases: bool = False) -> None:
        package = root / "skills" / lang / "testing-workflows" / slug
        (package / "agents").mkdir(parents=True)
        (package / "evals/cases").mkdir(parents=True)
        if skill:
            (package / "SKILL.md").write_text(
                f"---\nname: {slug}\ndescription: {lang} description\n---\n",
                encoding="utf-8",
            )
        (package / "agents/openai.yaml").write_text(f"metadata:\n  key: {slug}\n", encoding="utf-8")
        files = "files: [evals/cases/a.yaml, evals/cases/b.yaml]" if inline_cases else "files:\n  - evals/cases/a.yaml\n  - evals/cases/b.yaml"
        (package / "evals/eval.yaml").write_text(files, encoding="utf-8")
        (package / "evals/cases/a.yaml").write_text("id: a\n", encoding="utf-8")
        (package / "evals/cases/b.yaml").write_text("id: b\n", encoding="utf-8")

    def prepare_root(self, root: Path) -> None:
        for lang in inventory.LANGUAGES:
            for section in inventory.SECTIONS:
                (root / "skills" / lang / section).mkdir(parents=True, exist_ok=True)
        (root / "docs/catalog").mkdir(parents=True)
        (root / "docs/catalog/skills-index.md").write_text("# catalog\n", encoding="utf-8")
        (root / "docs/governance").mkdir(parents=True)
        domains = [
            {
                "id": f"D{index:02d}",
                "name_zh": f"D{index:02d}",
                "name_en": f"D{index:02d}",
                "description_zh": f"D{index:02d}",
                "description_en": f"D{index:02d}",
            }
            for index in range(1, 17)
        ]
        (root / "docs/governance/virtual-domains.yaml").write_text(
            json.dumps(
                {
                    "domains": domains,
                    "section_defaults": {
                        "testing-workflows": "D03",
                        "testing-types": "D04",
                        "skill-engineering": "D14",
                    },
                    "catalog_heading_defaults": {},
                    "ambiguous_catalog_headings": [],
                    "slug_overrides": {},
                }
            ),
            encoding="utf-8",
        )

    def test_counts_inline_eval_case_declarations(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            package = root / "skill"
            (package / "evals/cases").mkdir(parents=True)
            (package / "evals/eval.yaml").write_text(
                "files: [evals/cases/a.yaml, evals/cases/b.yaml]\n", encoding="utf-8"
            )
            (package / "evals/cases/a.yaml").write_text("id: a\n", encoding="utf-8")
            (package / "evals/cases/b.yaml").write_text("id: b\n", encoding="utf-8")
            _, summary = inventory.eval_structure(package)
            self.assertIn("declared=2", summary)

    def test_records_english_only_package_as_structural_gap(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            self.prepare_root(root)
            self.write_package(root, "en", "english-only")
            with patch.object(inventory, "ROOT", root):
                rows = inventory.records()
            self.assertEqual([row.slug for row in rows], ["english-only"])
            self.assertEqual(rows[0].status, "UNASSESSED (structural gap)")

    def test_records_missing_skill_file_as_structural_gap(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            self.prepare_root(root)
            self.write_package(root, "zh", "missing-skill")
            self.write_package(root, "en", "missing-skill", skill=False)
            with patch.object(inventory, "ROOT", root):
                rows = inventory.records()
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0].status, "UNASSESSED (structural gap)")

    def test_records_requires_virtual_domain_manifest(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            self.prepare_root(root)
            (root / "docs/governance/virtual-domains.yaml").unlink()
            with patch.object(inventory, "ROOT", root):
                with self.assertRaisesRegex(ValueError, "Virtual Domain catalog is required"):
                    inventory.records()


if __name__ == "__main__":
    unittest.main()
