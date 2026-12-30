from pathlib import Path
import tempfile
import unittest
from scripts.validate_skills_integrity import scan_skill
from scripts.validate_skills_independence import scan


class MinimalSkillIntegrityTests(unittest.TestCase):
    def test_ci_examples_resolve_package_scripts_only(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = root / "skills/en/testing-types/sample"
            ci = skill / "examples/ci"
            ci.mkdir(parents=True)
            script = skill / "scripts/run.sh"
            script.parent.mkdir()
            script.write_text("exit 0")
            template = ci / "Jenkinsfile.sample"
            for path, valid in (("$SKILL_DIR/scripts/run.sh", True),
                                ("$SKILL_DIR/scripts/missing.sh", False),
                                ("explore/sample/scripts/run.sh", False),
                                ("$SKILL_DIR/scripts/../../other.sh", False)):
                (skill.parent / "other.sh").write_text("exit 0")
                template.write_text(f'bash "{path}"')
                self.assertEqual(any(f.kind == "ci_path" for f in scan_skill(skill, root)), not valid, path)

    def test_retired_local_snapshot_directory_and_inline_paths(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = root / "skills/zh/testing-types/sample"
            refs = skill / "references"
            refs.mkdir(parents=True)
            entry = skill / "SKILL.md"
            entry.write_text("Read `references/scenario.md`")
            (refs / "scenario.md").write_text("Sample input and result.")
            self.assertNotIn("retired_reference", {f.kind for f in scan_skill(skill, root)})
            (refs / "local").mkdir()
            (refs / "local/data.json").write_text("{}")
            self.assertIn("retired_reference", {f.kind for f in scan_skill(skill, root)})
            (refs / "local/data.json").unlink()
            (refs / "local").rmdir()
            entry.write_text("See `references/local/FAQ.md`")
            self.assertIn("retired_reference", {f.kind for f in scan_skill(skill, root)})

    def test_same_skill_in_another_language_is_not_an_installed_dependency(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for lang in ("en", "zh"):
                package = root / f"skills/{lang}/testing-types/sample"
                (package / "prompts").mkdir(parents=True)
                (package / "SKILL.md").write_text("[Prompt](prompts/sample.md)")
                (package / "prompts/sample.md").write_text("[Entry](../SKILL.md)")
            self.assertEqual(scan(root / "skills"), [])
            self.assertNotIn("external_link", {f.kind for f in scan_skill(package, root)})
            (package / "prompts/sample.md").write_text(
                "[English](../../../../en/testing-types/sample/prompts/sample.md)"
            )
            self.assertEqual([f.kind for f in scan(root / "skills")], ["external"])
            self.assertIn("external_link", {f.kind for f in scan_skill(package, root)})

    def test_installed_examples_and_local_references(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = root / "skills/en/testing-types/sample"
            refs = skill / "references/local"
            refs.mkdir(parents=True)
            (refs / "Users-demo-project.md").write_text("# Reference")
            (refs / "duplicate.md").write_text("# Reference")
            (skill / "SKILL.md").write_text("Read `examples/` for a sample.")
            kinds = {item.kind for item in scan_skill(skill, root)}
            self.assertTrue({"local_snapshot", "duplicate_reference", "missing_examples"} <= kinds)
            (skill / "examples").mkdir()
            sample = skill / "examples/README.md"
            sample.write_text("# 示例\n\n本技能的示例目录。\n")
            self.assertIn("empty_examples", {item.kind for item in scan_skill(skill, root)})
            sample.write_text("# Example\nInput 2, expected 4.")
            self.assertNotIn("missing_examples", {item.kind for item in scan_skill(skill, root)})
            sample.unlink()
            (skill / "SKILL.md").write_text("Read `examples/` only if present.")
            self.assertNotIn("missing_examples", {item.kind for item in scan_skill(skill, root)})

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

    def test_sibling_prefix_is_not_inside_the_leaf(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = root / "skills/en/testing-types/plan"
            sibling = skill.with_name("plan-plus")
            skill.mkdir(parents=True)
            sibling.mkdir()
            (sibling / "notes.md").write_text("example")
            (skill / "SKILL.md").write_text("[notes](../plan-plus/notes.md)")
            self.assertIn("external_link", {item.kind for item in scan_skill(skill, root)})

    def test_detects_missing_prompt_reference_and_empty_examples(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = root / "skills/en/testing-types/demo"
            (skill / "examples").mkdir(parents=True)
            (skill / "SKILL.md").write_text("Read `prompts/missing.md`. Then `examples/` if present.")
            (skill / "examples/bad.json").write_text("{")
            (skill / "examples/bad.py").write_text("if:")
            (skill / "examples/empty.md").write_text("")
            kinds = [item.kind for item in scan_skill(skill, root)]
            self.assertIn("missing_resource", kinds)
            self.assertEqual(kinds.count("invalid_example"), 3)

    def test_obsolete_skill_paths_in_commands_and_inline_examples(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = root / "skills/zh/testing-types/demo"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text("# Demo")
            doc = skill / "quick-start.md"
            doc.write_text("`skills/testing-types/_output-formats-template-zh.md`\n\n"
                           "```bash\ncd skills/testing-types/demo/examples/project\n```\n")
            self.assertEqual([item.kind for item in scan_skill(skill, root)].count("obsolete_path"), 2)

    def test_table_fences_and_headings(self):
        from scripts.validate_skills_integrity import markdown_issues
        good = "# Title\n\n| A | B |\n| --- | --- |\n| 1 | 2 |\n"
        self.assertEqual(markdown_issues(good + "\n```md\n| sample |\n## x\n```\n"), [])
        for broken in (good+"\n| orphan | row |", good+"| extra | in | row |",
                       good+"## Next", good+"\n~~~text\nunterminated"):
            with self.subTest(broken=broken):
                self.assertTrue(markdown_issues(broken))

    def test_language_indexes_match_packages_in_order(self):
        from scripts.validate_skills_integrity import check_language_indexes
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            for lang in ("zh", "en"):
                base = root / "skills" / lang
                for slug in ("alpha", "beta"):
                    pkg = base / "testing-types" / slug
                    pkg.mkdir(parents=True)
                    (pkg / "SKILL.md").write_text("# Example")
                rows = [f"| {slug} | [`{slug}`](testing-types/{slug}/) |" for slug in ("alpha","beta")]
                (base / "README.md").write_text("| Skill | Path |\n| --- | --- |\n" + "\n".join(rows))
            self.assertFalse(check_language_indexes(root))
            index = root / "skills/en/README.md"
            text = index.read_text()
            index.write_text(text.replace("alpha", "beta"))
            self.assertTrue(check_language_indexes(root))
            index.write_text(text.replace("alpha", "swap").replace("beta", "alpha").replace("swap", "beta"))
            self.assertTrue(check_language_indexes(root))
