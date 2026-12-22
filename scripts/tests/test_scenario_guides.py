"""Verify portable scenario guides and the data examples shipped with them."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[2]


class ScenarioGuideTests(unittest.TestCase):
    def test_guides_are_paired_discoverable_and_local(self):
        trees = [ROOT / "skills" / lang for lang in ("zh", "en")]
        guides = [{p.relative_to(tree) for p in tree.glob("*/*/references/scenario-guide.md")}
                  for tree in trees]
        self.assertIn(Path("testing-types/automation-testing/references/scenario-guide.md"), guides[0])
        self.assertEqual(*guides)
        for tree, suffix in zip(trees, ("", "_EN")):
            index = (ROOT / "docs" / f"README{suffix}.md").read_text(encoding="utf-8")
            for rel in guides[0]:
                guide = tree / rel
                package = guide.parents[1]
                with self.subTest(guide=guide):
                    self.assertIn(guide.relative_to(ROOT).as_posix(), index)
                    self.assertIn("references/scenario-guide.md", (package / "SKILL.md").read_text(encoding="utf-8"))
                    for link in re.findall(r"\]\(([^)]+)\)", guide.read_text(encoding="utf-8")):
                        target = (guide.parent / link.split("#")[0]).resolve()
                        self.assertTrue(target.is_relative_to(package) and target.is_file(), link)

    def test_example_exports(self):
        for lang in ("zh", "en"):
            root = ROOT / "skills" / lang / "testing-types"
            for name, key in (("test-case-writing", "testSuite"), ("test-strategy", "testPlan"),
                              ("bug-reporting", "bug")):
                folder = root / name / "examples"
                sample = json.loads((folder / f"{key}.json").read_text(encoding="utf-8"))
                schema = json.loads((folder / f"{key}.schema.json").read_text(encoding="utf-8"))
                self.assertIn(key, schema["required"])
                self.assertTrue(set(schema["properties"][key]["required"]) <= sample[key].keys())
                if key == "testSuite":
                    self.assertEqual(sample, yaml.safe_load((folder / "testSuite.yaml").read_text(encoding="utf-8")))
                    config = yaml.safe_load((folder / "output-config.yaml").read_text(encoding="utf-8"))
                    for item in config["formats"].values():
                        target = (folder / item["template"]).resolve()
                        self.assertTrue(target.is_relative_to(folder.parent) and target.is_file())

    @unittest.skipUnless(shutil.which("node"), "Node required for offline examples")
    def test_cart_driver_in_an_isolated_copy(self):
        for lang in ("zh", "en"):
            package = ROOT / "skills" / lang / "testing-types/automation-testing"
            with tempfile.TemporaryDirectory() as tmp:
                copy = shutil.copytree(package, Path(tmp) / package.name)
                subprocess.run(["node", "--test", "examples/cart.test.cjs"], cwd=copy, check=True,
                               capture_output=True, timeout=30)
