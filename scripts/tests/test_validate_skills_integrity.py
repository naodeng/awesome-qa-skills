from pathlib import Path
import tempfile
import unittest
from scripts.validate_skills_integrity import scan_skill


class MinimalSkillIntegrityTests(unittest.TestCase):
    def test_optional_support_dirs_do_not_fail_minimal_skill(self):
        with tempfile.TemporaryDirectory() as temporary:
            tmp_path = Path(temporary)
            skill = tmp_path / "skills" / "zh" / "testing-types" / "minimal-skill"
            (skill / "prompts").mkdir(parents=True)
            (skill / "agents").mkdir()
            (skill / "evals" / "cases").mkdir(parents=True)

            (skill / "SKILL.md").write_text(
                "---\nname: minimal-skill\ndescription: Use this skill when testing optional dirs.\n---\n",
                encoding="utf-8",
            )
            (skill / "prompts" / "minimal-skill.md").write_text("# Prompt\n", encoding="utf-8")
            (skill / "agents" / "openai.yaml").write_text("version: 1\n", encoding="utf-8")
            (skill / "evals" / "eval.yaml").write_text("schema_version: v1alpha1\n", encoding="utf-8")
            (skill / "evals" / "cases" / "basic-success.yaml").write_text("id: basic-success\n", encoding="utf-8")

            findings = scan_skill(skill, tmp_path)

            self.assertEqual([f.detail for f in findings], [])
