"""Installer regression tests for excluding generated local artifacts."""
from __future__ import annotations

import os
import shutil
import subprocess
import tempfile
import unittest
import uuid
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
INSTALLER = ROOT / "scripts" / "install-skills-mac.sh"
SKILL = ROOT / "skills" / "en" / "testing-workflows" / "discover-testing"


class InstallPackageArtifactFilterTests(unittest.TestCase):
    def test_install_omits_generated_artifacts_and_removes_old_install_residue(self) -> None:
        marker_dir = SKILL / "scripts" / "__pycache__" / f"wre-test-{uuid.uuid4().hex}"
        marker_dir.mkdir(parents=True)
        marker = marker_dir / "sentinel.pyc"
        marker.write_bytes(b"generated local artifact")
        try:
            with tempfile.TemporaryDirectory() as temporary:
                destination = Path(temporary) / "skills"
                installed = destination / "en" / "testing-workflows" / "discover-testing"
                stale_cache = installed / "scripts" / "__pycache__" / "stale.pyc"
                stale_cache.parent.mkdir(parents=True)
                stale_cache.write_bytes(b"stale")
                stale_file = installed / ".DS_Store"
                stale_file.write_bytes(b"stale")

                result = subprocess.run(
                    [
                        "bash", str(INSTALLER), "--tool", "cursor", "--lang", "en",
                        "--skill", "discover-testing", "--dest", str(destination),
                    ],
                    cwd=ROOT,
                    env={**os.environ, "HOME": temporary},
                    text=True,
                    capture_output=True,
                    check=False,
                )

                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertTrue((installed / "SKILL.md").is_file())
                self.assertFalse((installed / "scripts" / "__pycache__").exists())
                self.assertFalse((installed / ".DS_Store").exists())
                self.assertFalse((installed / "scripts" / "__pycache__" / marker_dir.name / marker.name).exists())
        finally:
            marker.unlink(missing_ok=True)
            marker_dir.rmdir()


class InstallSafetyTests(unittest.TestCase):
    def run_install(self, temporary, *args):
        return subprocess.run(
            ["bash", str(INSTALLER), "--tool", "cursor", "--dest", temporary + "/skills", *args],
            env={**os.environ, "HOME": temporary}, capture_output=True, text=True,
        )

    def test_invalid_selection_fails_without_writes(self):
        for args in (("--lang", "cn"), ("--tool", "unknown", "--lang", "en", "--skill", "functional-testing"),
                     ("--lang", "en", "--skill", "functional-testng")):
            for preview in ((), ("--dry-run",)):
                with self.subTest(args=args, preview=preview), tempfile.TemporaryDirectory() as tmp:
                    result = self.run_install(tmp, *args, *preview)
                    self.assertNotEqual(result.returncode, 0, result.stdout)
                    self.assertEqual(list(Path(tmp).iterdir()), [])

    def test_reinstall_preserves_recoverable_custom_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            args = ("--lang", "en", "--skill", "functional-testing")
            self.assertEqual(self.run_install(tmp, *args).returncode, 0)
            installed = Path(tmp)/"skills/en/testing-types/functional-testing"
            (installed/"local.md").write_text("custom notes")
            (installed/"SKILL.md").write_text("custom entry")
            sibling = installed.parent/"local-sibling"
            sibling.mkdir()
            (sibling/"keep").write_text("untouched")
            before = sorted(str(p.relative_to(tmp)) for p in Path(tmp).rglob("*"))
            self.assertEqual(self.run_install(tmp, *args, "--dry-run").returncode, 0)
            self.assertEqual(before, sorted(str(p.relative_to(tmp)) for p in Path(tmp).rglob("*")))
            result = self.run_install(tmp, *args)
            self.assertEqual(result.returncode, 0, result.stderr)
            backups = list((Path(tmp)/".awesome-qa-skills-backups").rglob("local.md"))
            self.assertEqual(len(backups), 1, result.stdout)
            self.assertEqual(backups[0].read_text(), "custom notes")
            self.assertEqual((backups[0].parent/"SKILL.md").read_text(), "custom entry")
            self.assertFalse((installed/"local.md").exists())
            self.assertTrue((installed/"SKILL.md").read_text().startswith("---"))
            self.assertEqual((sibling/"keep").read_text(), "untouched")


    def test_fallback_copy_and_failed_staging_preserve_original(self):
        for fail in (False, True):
            with self.subTest(fail=fail), tempfile.TemporaryDirectory() as tmp:
                tools = Path(tmp)/"bin"
                tools.mkdir()
                for tool in ("bash", "dirname", "basename", "mkdir", "mktemp", "cp", "find", "rm", "mv", "diff"):
                    (tools/tool).symlink_to(shutil.which(tool))
                if fail:
                    rsync = tools/"rsync"
                    rsync.write_text("#!/bin/bash\nexit 44\n")
                    rsync.chmod(0o755)
                installed = Path(tmp)/"skills/en/testing-types/functional-testing"
                installed.mkdir(parents=True)
                (installed/"local.md").write_text("original")
                result = subprocess.run(
                    [str(tools/"bash"), str(INSTALLER), "--tool", "cursor", "--lang", "en",
                     "--skill", "functional-testing", "--dest", tmp+"/skills"],
                    env={**os.environ, "HOME": tmp, "PATH": str(tools)}, capture_output=True, text=True,
                )
                if fail:
                    self.assertNotEqual(result.returncode, 0)
                    self.assertEqual((installed/"local.md").read_text(), "original")
                    self.assertEqual(list(installed.parent.iterdir()), [installed])
                else:
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertTrue((installed/"SKILL.md").is_file())
                    backups = list((Path(tmp)/".awesome-qa-skills-backups").rglob("local.md"))
                    self.assertEqual(len(backups), 1)
                    self.assertEqual(backups[0].read_text(), "original")


if __name__ == "__main__":
    unittest.main()
