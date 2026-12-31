#!/usr/bin/env python3
"""Offline regressions for standalone template batch conversion."""
from __future__ import annotations

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]
REAL_BATCH_SCRIPT = ROOT / "skills/en/testing-types/functional-testing/scripts/batch_convert_templates.py"


class BatchConvertTemplatesTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.package = self.root / "installed" / "demo-skill"
        self.scripts_dir = self.package / "scripts"
        self.scripts_dir.mkdir(parents=True)
        shutil.copy2(REAL_BATCH_SCRIPT, self.scripts_dir / "batch_convert_templates.py")
        (self.scripts_dir / "convert_formats.py").write_text(
            "from pathlib import Path\n"
            "import argparse\n"
            "p = argparse.ArgumentParser()\n"
            "p.add_argument('input')\n"
            "p.add_argument('--from', dest='from_fmt')\n"
            "p.add_argument('--to')\n"
            "p.add_argument('--output')\n"
            "a = p.parse_args()\n"
            "Path(a.output).write_text('converted:' + Path(a.input).read_text(), encoding='utf-8')\n",
            encoding="utf-8",
        )
        self.templates_dir = self.package / "output-templates"
        self.templates_dir.mkdir()
        (self.templates_dir / "template-markdown.md").write_text("# Package template\n", encoding="utf-8")
        self.cwd = self.root / "caller"
        self.cwd.mkdir()
        self.home = self.root / "home"
        self.home.mkdir()

    def test_explicit_inputs_cannot_overwrite_bundled_templates_or_aliases(self):
        source = self.templates_dir / "case.to-json.json"
        source.write_text("original")
        inputs = self.cwd / "inputs"
        inputs.mkdir()
        (inputs / "case.md").write_text("replacement")
        for kind in ("direct", "hardlink", "symlink"):
            with self.subTest(kind=kind):
                dest = self.templates_dir if kind == "direct" else self.cwd / kind
                if kind != "direct":
                    dest.mkdir()
                    alias = dest / source.name
                    if kind == "hardlink":
                        os.link(source, alias)
                    else:
                        alias.symlink_to(source)
                result = self.run_batch("--templates-dir", "inputs", "--artifacts-dir", str(dest),
                                        "--targets", "json", "--overwrite")
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(source.read_text(), "original")

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def run_batch(self, *args: str) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        env["HOME"] = str(self.home)
        return subprocess.run(
            [sys.executable, str(self.scripts_dir / "batch_convert_templates.py"), *args],
            cwd=self.cwd,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_defaults_to_package_templates_and_user_artifacts_from_external_cwd(self) -> None:
        result = self.run_batch("--targets", "json", "--skip-same")

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        output = self.home / ".cache/awesome-qa-skills/demo-skill/artifacts/template-markdown.to-json.json"
        self.assertTrue(output.is_file())
        self.assertTrue(output.read_text(encoding="utf-8").startswith("converted:# Package template"))
        self.assertFalse((self.package / "artifacts").exists())
        self.assertFalse((self.cwd / "artifacts").exists())

    def test_explicit_relative_template_and_artifact_paths_still_use_caller_cwd(self) -> None:
        explicit_templates = self.cwd / "custom-templates"
        explicit_templates.mkdir()
        (explicit_templates / "custom.md").write_text("# Explicit template\n", encoding="utf-8")

        result = self.run_batch(
            "--templates-dir", "custom-templates",
            "--artifacts-dir", "custom-artifacts",
            "--targets", "json",
            "--skip-same",
        )

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        output = self.cwd / "custom-artifacts/custom.to-json.json"
        self.assertTrue(output.is_file())
        self.assertTrue(output.read_text(encoding="utf-8").startswith("converted:# Explicit template"))
        self.assertFalse((self.home / ".cache/awesome-qa-skills/demo-skill/artifacts").exists())

    def test_explicit_absolute_template_and_artifact_paths_are_preserved(self) -> None:
        explicit_templates = self.root / "absolute-templates"
        explicit_templates.mkdir()
        (explicit_templates / "absolute.md").write_text("# Absolute template\n", encoding="utf-8")
        explicit_artifacts = self.root / "absolute-artifacts"

        result = self.run_batch(
            "--templates-dir", str(explicit_templates),
            "--artifacts-dir", str(explicit_artifacts),
            "--targets", "json",
            "--skip-same",
        )

        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        output = explicit_artifacts / "absolute.to-json.json"
        self.assertTrue(output.is_file())
        self.assertTrue(output.read_text(encoding="utf-8").startswith("converted:# Absolute template"))
        self.assertFalse((self.home / ".cache/awesome-qa-skills/demo-skill/artifacts").exists())

    def test_refuses_to_overwrite_any_template_source(self) -> None:
        collision = self.templates_dir / "template-markdown.to-json.json"
        collision.write_text("# Existing source file\n", encoding="utf-8")

        result = self.run_batch(
            "--templates-dir", str(self.templates_dir),
            "--artifacts-dir", str(self.templates_dir),
            "--targets", "json",
            "--skip-same",
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("source", result.stdout.lower() + result.stderr.lower())
        self.assertEqual(collision.read_text(encoding="utf-8"), "# Existing source file\n")

    def test_existing_artifacts_require_explicit_overwrite(self) -> None:
        artifacts = self.cwd / "custom-artifacts"
        artifacts.mkdir()
        output = artifacts / "template-markdown.to-json.json"
        output.write_text("keep me\n", encoding="utf-8")
        args = (
            "--templates-dir", str(self.templates_dir),
            "--artifacts-dir", str(artifacts),
            "--targets", "json",
            "--skip-same",
        )

        blocked = self.run_batch(*args)
        self.assertNotEqual(blocked.returncode, 0)
        self.assertEqual(output.read_text(encoding="utf-8"), "keep me\n")

        allowed = self.run_batch(*args, "--overwrite")
        self.assertEqual(allowed.returncode, 0, allowed.stdout + allowed.stderr)
        self.assertTrue(output.read_text(encoding="utf-8").startswith("converted:# Package template"))


if __name__ == "__main__":
    unittest.main()
