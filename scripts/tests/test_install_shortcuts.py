import os
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
TOOLS = ("codex", "cursor", "claudecode", "kiro", "opencode", "trae")


class InstallShortcutsTest(unittest.TestCase):
    def test_every_skill_has_all_install_shortcuts(self):
        findings = []
        for lang in ("zh", "en"):
            names = [
                path.parent.name
                for path in (ROOT / "skills" / lang).glob("*/*/SKILL.md")
            ]
            self.assertTrue(names, f"No skills found for {lang}")
            self.assertEqual(len(names), len(set(names)), f"Duplicate skill names in {lang}")
            for name in sorted(names):
                for tool in TOOLS:
                    for system, extension in (("mac", ".sh"), ("windows", ".ps1")):
                        path = ROOT / "installers" / lang / name / system / (tool + extension)
                        if not path.is_file():
                            findings.append(f"Missing {path.relative_to(ROOT)}")
                            continue
                        if system == "mac" and not os.access(path, os.X_OK):
                            findings.append(f"Not executable {path.relative_to(ROOT)}")
                        content = path.read_text(encoding="utf-8")
                        args = (
                            f'--tool "{tool}" --lang "{lang}" --skill "{name}"'
                            if system == "mac"
                            else f'-Tool "{tool}" -Lang "{lang}" -Skill "{name}"'
                        )
                        if args not in content:
                            findings.append(f"Incorrect target {path.relative_to(ROOT)}")
        self.assertFalse(findings, "\n".join(findings[:20]) + f"\nTotal findings: {len(findings)}")


if __name__ == "__main__":
    unittest.main()
