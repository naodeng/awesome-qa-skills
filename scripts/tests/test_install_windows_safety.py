"""Run the PowerShell installer in an isolated tiny repository and user home."""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PWSH = os.environ.get("QA_PWSH_BIN") or shutil.which("pwsh") or shutil.which("powershell")


@unittest.skipUnless(PWSH, "PowerShell runtime unavailable")
class WindowsInstallSafetyTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.repo = self.root / "repo"
        (self.repo / "scripts").mkdir(parents=True)
        shutil.copy2(ROOT / "scripts/install-skills-windows.ps1", self.repo / "scripts")
        for lang in ("zh", "en"):
            skill = self.repo / "skills" / lang / "testing-types" / "demo"
            (skill / "prompts").mkdir(parents=True)
            (skill / "SKILL.md").write_text("official entry")
            (skill / "prompts/main.md").write_text("official prompt")
            (skill / ".hidden").write_text("hidden source")
            (skill / "__pycache__").mkdir()
            (skill / "__pycache__/old.pyc").write_bytes(b"cache")
            (skill / ".DS_Store").write_bytes(b"cache")
        self.destination = self.root / "installed"
        self.home = self.root / "home"
        self.home.mkdir()
        self.env = {**os.environ, "HOME": str(self.home), "USERPROFILE": str(self.home)}
        subprocess.run([PWSH, "-NoProfile", "-NonInteractive", "-Command", "$null"], env=self.env, check=True, capture_output=True)
        self.home_baseline = sorted(str(p.relative_to(self.home)) for p in self.home.rglob("*"))

    def install(self, *args):
        return subprocess.run(
            [PWSH, "-NoProfile", "-NonInteractive", "-File", str(self.repo / "scripts/install-skills-windows.ps1"),
             "-Tool", "cursor", "-Lang", "en", "-Skill", "demo", "-Dest", str(self.destination), *args],
            env=self.env, text=True, capture_output=True, timeout=60,
        )

    def test_reinstall_retains_custom_files_and_filters_caches(self):
        self.assertEqual(self.install().returncode, 0)
        target = self.destination / "en/testing-types/demo"
        (target / "local.md").write_text("user notes")
        (target / "prompts/main.md").write_text("user prompt")
        sibling = target.parent / "sibling"
        sibling.mkdir()
        (sibling / "keep").write_text("keep")
        before = sorted(str(p.relative_to(self.root)) for p in self.root.rglob("*"))
        result = self.install("-DryRun")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(before, sorted(str(p.relative_to(self.root)) for p in self.root.rglob("*")))
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((target / "prompts/main.md").read_text(), "official prompt")
        self.assertEqual((target / ".hidden").read_text(), "hidden source")
        self.assertFalse((target / "__pycache__").exists())
        self.assertFalse((target / ".DS_Store").exists())
        backups = list((self.home / ".awesome-qa-skills-backups").rglob("local.md"))
        self.assertEqual(len(backups), 1, result.stdout)
        self.assertEqual(backups[0].read_text(), "user notes")
        self.assertEqual((backups[0].parent / "prompts/main.md").read_text(), "user prompt")
        self.assertEqual((sibling / "keep").read_text(), "keep")
        before = list((self.home / ".awesome-qa-skills-backups").iterdir())
        self.assertEqual(self.install().returncode, 0)
        self.assertEqual(before, list((self.home / ".awesome-qa-skills-backups").iterdir()))

    def test_unknown_skill_fails_before_writing_including_preview(self):
        for preview in (False, True):
            # Edit only the controlled fixture name; do not rely on duplicate CLI parameters.
            for lang in ("zh", "en"):
                source = self.repo / "skills" / lang / "testing-types/demo"
                if source.exists(): source.rename(source.with_name("another"))
            result = self.install(*(["-DryRun"] if preview else []))
            self.assertNotEqual(result.returncode, 0, result.stdout)
            self.assertFalse(self.destination.exists())
            self.assertEqual(sorted(str(p.relative_to(self.home)) for p in self.home.rglob("*")), self.home_baseline)

    def test_failed_staging_leaves_existing_package_untouched(self):
        target = self.destination / "en/testing-types/demo"
        target.mkdir(parents=True)
        (target / "local.md").write_text("original")
        # A broken source link forces a real Copy-Item failure after staging starts.
        link = self.repo / "skills/en/testing-types/demo/broken"
        try:
            link.symlink_to(self.root / "missing")
        except OSError:
            self.skipTest("Creating symlinks requires privileges on this host")
        result = self.install()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertTrue((target / "local.md").exists(), result.stderr)
        self.assertEqual((target / "local.md").read_text(), "original")
        self.assertEqual(list(target.parent.iterdir()), [target])

    def test_failed_promotion_restores_the_original_package(self):
        target = self.destination / "en/testing-types/demo"
        target.mkdir(parents=True)
        (target / "local.md").write_text("original")
        wrapper = self.root / "fail-promotion.ps1"
        wrapper.write_text(r'''
$ErrorActionPreference = "Stop"
function Move-Item {
    param([string]$LiteralPath, [string]$Destination)
    if ((Split-Path -Leaf $LiteralPath) -like ".skill-install.*") { throw "controlled promotion failure" }
    Microsoft.PowerShell.Management\Move-Item -LiteralPath $LiteralPath -Destination $Destination
}
& $env:QA_INSTALLER -Tool cursor -Lang en -Skill demo -Dest $env:QA_DEST
''')
        result = subprocess.run([PWSH, "-NoProfile", "-NonInteractive", "-File", str(wrapper)],
            env={**self.env, "QA_INSTALLER": str(self.repo / "scripts/install-skills-windows.ps1"),
                 "QA_DEST": str(self.destination)}, text=True, capture_output=True, timeout=60)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual((target / "local.md").read_text(), "original")
        self.assertEqual(list(target.parent.iterdir()), [target])
