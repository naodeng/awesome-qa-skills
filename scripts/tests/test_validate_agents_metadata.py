# coding: utf-8
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts import validate_agents_metadata as validator


class ValidateAgentsMetadataLocaleTests(unittest.TestCase):
    def validate_sample(self, language: str, default_prompt: str):
        with tempfile.TemporaryDirectory() as temporary:
            skill_dir = Path(temporary) / "skills" / language / "testing-types" / "demo-skill"
            (skill_dir / "agents").mkdir(parents=True)
            (skill_dir / "SKILL.md").write_text(
                "---\nname: demo-skill\ndescription: Use this skill when needed.\n---\n# Demo\n",
                encoding="utf-8",
            )
            (skill_dir / "agents" / "openai.yaml").write_text(
                "version: 1\n"
                "metadata:\n  key: demo-skill\n"
                "interface:\n"
                "  display_name: Demo\n"
                "  short_description: Review a demo task.\n"
                f'  default_prompt: "{default_prompt}"\n'
                "policy:\n  allow_implicit_invocation: true\n",
                encoding="utf-8",
            )
            with patch.object(validator, "SKILL_DIRS", [skill_dir]):
                return validator.validate()

    def test_chinese_skill_rejects_english_only_default_prompt(self):
        findings = self.validate_sample("zh", "Use the demo-skill skill to review this task.")

        self.assertTrue(
            any(f.severity == "high" and "Chinese" in f.message for f in findings),
            findings,
        )

    def test_chinese_skill_rejects_english_lead_with_chinese_trigger_only(self):
        findings = self.validate_sample("zh", "Use the demo-skill skill for \u53ef\u8bbf\u95ee\u6027\u6d4b\u8bd5.")

        self.assertTrue(
            any(f.severity == "high" and "Chinese" in f.message for f in findings),
            findings,
        )

    def test_chinese_skill_accepts_localized_default_prompt(self):
        findings = self.validate_sample("zh", "\u8bf7\u4f7f\u7528 demo-skill \u6280\u80fd\u5b8c\u6210\u4efb\u52a1\u3002")

        self.assertFalse(any("default_prompt" in f.message for f in findings), findings)

    def test_english_skill_keeps_english_default_prompt(self):
        findings = self.validate_sample("en", "Use the demo-skill skill to review this task.")

        self.assertFalse(any("Chinese" in f.message for f in findings), findings)


if __name__ == "__main__":
    unittest.main()
