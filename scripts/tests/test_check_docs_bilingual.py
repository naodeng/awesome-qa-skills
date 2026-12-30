import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.generate_readme_catalog import START, END, render, update
from scripts.check_docs_bilingual import (
    PROJECT_PAIRS,
    check_catalog,
    check_skill_indexes,
    check_installation_docs,
    check_chinese_readme_metadata_leak,
    check_project_pairs,
    check_registry_sources,
    check_process_artifacts,
    check_relative_links,
    validate,
)


ROOT = Path(__file__).resolve().parents[2]


class DocsBilingualCheckTest(unittest.TestCase):
    def test_generated_catalog_is_complete_and_repeatable(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "docs/catalog").mkdir(parents=True)
            for file in (ROOT / "skills").glob("*/*/*/SKILL.md"):
                target = root / file.relative_to(ROOT)
                target.parent.mkdir(parents=True)
                target.touch()
            for suffix in ("", "_EN"):
                for stem in ("README", "docs/catalog/skills-index"):
                    source = ROOT / f"{stem}{suffix}.md"
                    (root / source.relative_to(ROOT)).write_bytes(source.read_bytes())
            update(root, check=True)
            page = root / "README.md"
            expected = page.read_text()
            changed = expected.replace("data-skill:discover-testing", "data-skill:wrong")
            page.write_text(changed)
            with self.assertRaisesRegex(ValueError, "Stale README"):
                update(root, check=True)
            self.assertEqual(page.read_text(), changed)
            update(root, check=False)
            self.assertEqual(page.read_text(), expected)
            update(root, check=True)
            for invalid in (expected.replace(END, ""), START + expected, "<!-- data-skill:stray -->" + expected):
                page.write_text(invalid)
                with self.assertRaisesRegex(ValueError, "marker"):
                    update(root, check=False)
                self.assertEqual(page.read_text(), invalid)

    def test_catalog_rejects_mislabeled_layers(self):
        for suffix, lang in (("", "zh"), ("_EN", "en")):
            source = (ROOT / f"docs/catalog/skills-index{suffix}.md").read_text()
            html, groups = render(source, lang)
            names = {p.parent.name for p in (ROOT / "skills" / lang).glob("*/*/SKILL.md")}
            self.assertEqual(html.count("<details>"), 6)
            self.assertEqual(html.count("data-skill:"), len(names))
            self.assertCountEqual([name for group in groups for name in group], names)
            with self.assertRaisesRegex(ValueError, "layer"):
                render(source.replace("### Core QA Skills", "### Engineering QA Skills"), lang)

    def test_full_catalog_uses_real_packages_and_order(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            rows = []
            for name in ("a", "b"):
                for lang in ("en", "zh"):
                    path = root / f"skills/{lang}/testing-workflows/{name}"
                    path.mkdir(parents=True)
                    (path / "SKILL.md").touch()
                rows.append(f"| `{name}` | [中文](../../skills/zh/testing-workflows/{name}/) "
                            f"| [English](../../skills/en/testing-workflows/{name}/) | Purpose {name} |")
            folder = root / "docs/catalog"
            folder.mkdir(parents=True)
            zh, en = folder / "skills-index.md", folder / "skills-index_EN.md"
            for doc in (zh, en):
                doc.write_text("\n".join(rows))
            self.assertEqual(check_skill_indexes(root), [])
            en.write_text("Each language contains 1 workflow, 0 types, 0 other: 1 per language and 2 total.\n" + "\n".join(rows))
            self.assertTrue(any("stale package counts" in item for item in check_skill_indexes(root)))
            en.write_text("\n".join(rows))
            readme = root / "README_EN.md"
            readme.write_text("| Workflows | 1 per language |\n| Types | 0 per language |\n| Other | 0 per language |")
            self.assertTrue(any("stale category counts" in item for item in check_skill_indexes(root)))
            readme.write_text(readme.read_text().replace("1 per", "2 per"))
            self.assertEqual(check_skill_indexes(root), [])
            for invalid in (rows[:1], rows[::-1], rows + rows[:1], [rows[0].replace("Purpose a", " "), rows[1]], [rows[0].replace("/en/", "/zh/"), rows[1]]):
                en.write_text("\n".join(invalid))
                self.assertTrue(check_skill_indexes(root), invalid)

    def test_contract_fixtures_stay_under_scripts(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            fixture = root / "scripts/tests/fixtures/workflows/evidence.example.json"
            fixture.parent.mkdir(parents=True)
            fixture.touch()
            self.assertEqual(check_process_artifacts(root), [])
            local = root / "skills/en/testing-types/demo/evals/eval.yaml"
            local.parent.mkdir(parents=True)
            local.touch()
            self.assertEqual(check_process_artifacts(root), [])
            retired = root / "evals/benchmarks/example.json"
            retired.parent.mkdir(parents=True)
            retired.touch()
            self.assertTrue(any("evals/" in item for item in check_process_artifacts(root)))
            old = root / "evidence/skill-quality/summary.json"
            old.parent.mkdir(parents=True)
            old.touch()
            self.assertTrue(any("retired evidence/" in item for item in check_process_artifacts(root)))
            legacy = root / "resources/workflows/examples/evidence.example.json"
            legacy.parent.mkdir(parents=True)
            legacy.touch()
            self.assertTrue(any("resources/" in item for item in check_process_artifacts(root)))

    def test_retired_process_views_cannot_return(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            for name in ("docs/superpowers/plans/obsolete.md", "docs/governance/RELEASE_DOD_V1_4_EN.md",
                         "scripts/generate_v14_closeout.py", "docs/governance/PHASE_1_MATCH_REVIEW.md"):
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()
                self.assertTrue(any(name in item for item in check_process_artifacts(root)))
            (root / "docs/governance/SKILL_GOVERNANCE_V1.md").touch()
            self.assertFalse(any("SKILL_GOVERNANCE_V1.md" in item for item in check_process_artifacts(root)))

    def test_installation_docs_reject_retired_files_and_commands(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            for rel in ("installers/en/demo/mac/codex.sh", "scripts/generate-install-shortcuts.sh"):
                path = root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()
                self.assertTrue(check_installation_docs(root, ()))
                path.unlink()
            guide = root / "FAQ.md"
            for ref in ("bash installers/en/demo/mac/codex.sh", r".\installers\zh\demo\windows\codex.ps1",
                        "bash scripts/generate-install-shortcuts.sh"):
                guide.write_text(ref)
                self.assertTrue(check_installation_docs(root, ("FAQ.md",)))
            guide.write_text("bash scripts/install-skills-mac.sh --dry-run")
            self.assertFalse(check_installation_docs(root, ("FAQ.md",)))

    def test_install_guides_require_both_language_sources(self):
        self.assertIn(("scripts/INSTALL_SKILLS.md", "scripts/INSTALL_SKILLS_EN.md"), PROJECT_PAIRS)
        with TemporaryDirectory() as temp:
            root = Path(temp)
            guide = root / "README.md"
            en = "npx skills add naodeng/awesome-qa-skills --skill functional-testing"
            zh = "npx skills add https://github.com/naodeng/awesome-qa-skills/tree/main/skills/zh --skill functional-testing"
            guide.write_text(en)
            self.assertEqual(len(check_installation_docs(root, ("README.md",))), 1)
            guide.write_text(en + "\n" + zh)
            self.assertFalse(check_installation_docs(root, ("README.md",)))

    def test_leaf_install_examples_use_current_name_and_language(self):
        from scripts.scaffold_tool_specific_skills import SKILLS, readme_md
        with TemporaryDirectory() as temp:
            root = Path(temp)
            spec = SKILLS[0]
            for lang in ("zh", "en"):
                doc = root / "skills" / lang / "testing-types" / spec.skill_id / "README.md"
                doc.parent.mkdir(parents=True)
                paths = (doc.relative_to(root).as_posix(),)
                text = readme_md(spec, lang)
                self.assertIn("npx skills add ", text)
                doc.write_text(text)
                self.assertFalse(check_installation_docs(root, paths))
                doc.write_text(text.replace("--skill " + spec.skill_id, "--skill " + spec.skill_id + " -a codex -g"))
                self.assertFalse(check_installation_docs(root, paths))
                doc.write_text(text.replace("npx skills add", "invalid"))
                self.assertTrue(check_installation_docs(root, paths))
                doc.write_text(text.replace("--skill " + spec.skill_id, "--skill wrong"))
                self.assertTrue(check_installation_docs(root, paths))
                doc.write_text(readme_md(spec, "en" if lang == "zh" else "zh"))
                self.assertTrue(check_installation_docs(root, paths))
                doc.write_text("bash ./scripts/install-skills-mac.sh --skill demo")
                self.assertTrue(check_installation_docs(root, paths))

    def test_validate_checks_sections_inside_skill_examples(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "skills/en/testing-types").mkdir(parents=True)
            package = root / "skills/zh/testing-types/demo"
            (package / "examples").mkdir(parents=True)
            (package / "SKILL.md").write_text("# Demo\n\n## 常见误区\n")
            example = package / "examples/README.md"
            example.write_text("[帮助](../SKILL.md#故障排除)")
            self.assertTrue(any("missing section in skills/zh/testing-types/demo/examples" in f
                                for f in validate(root)))
            example.write_text("[帮助](../SKILL.md#常见误区)")
            self.assertFalse(any("missing section" in f for f in validate(root)))

    def test_active_governance_and_remediation_have_checked_mirrors(self):
        for stem in (
            "docs/governance/SKILL_GOVERNANCE_ROADMAP",
            "docs/governance/DOCUMENTATION_POLICY",
            "docs/reviews/2026-12-19-v22-audit-remediation",
            "docs/reviews/2026-12-20-v22-business-eval-batches",
        ):
            self.assertIn((stem + ".md", stem + "_EN.md"), PROJECT_PAIRS)

    def test_empty_link_reports_a_finding_instead_of_crashing(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "guide.md").write_text("[missing]() [empty](  )", encoding="utf-8")
            self.assertEqual(check_relative_links(root, ("guide.md",)),
                             ["empty relative link in guide.md"] * 2)

    def test_docs_and_language_skill_indexes_are_registered_as_bilingual_pairs(self):
        self.assertIn(("docs/README.md", "docs/README_EN.md"), PROJECT_PAIRS)
        self.assertIn(("skills/zh/README.md", "skills/en/README.md"), PROJECT_PAIRS)

    def test_skill_authoring_rules_and_version_history_are_bilingual_pairs(self):
        self.assertIn(("skills/SKILL_AUTHORING.md", "skills/SKILL_AUTHORING_EN.md"), PROJECT_PAIRS)
        self.assertIn(
            (
                "docs/governance/SKILL_VERSION_HISTORY.md",
                "docs/governance/SKILL_VERSION_HISTORY_EN.md",
            ),
            PROJECT_PAIRS,
        )

    def test_current_review_reports_are_registered_as_bilingual_pairs(self):
        for stem in (
            "2026-12-06-v39-p1-capability-overlap-review",
            "2026-12-07-v39-qa115-dependency-eval",
            "2026-12-14-v39-quality-score-final",
            "2026-12-19-skill-distribution-performance-review",
        ):
            self.assertIn((f"docs/reviews/{stem}.md", f"docs/reviews/{stem}_EN.md"), PROJECT_PAIRS)

    def test_unregistered_docs_are_checked_in_both_directions(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "docs").mkdir()
            (root / "docs/new.md").write_text("# New")
            (root / "docs/orphan_EN.md").write_text("# Orphan")
            findings = check_project_pairs(root)
            self.assertIn("missing English mirror: docs/new_EN.md", findings)
            self.assertIn("missing primary document: docs/orphan.md", findings)

    def test_switch_must_link_to_the_actual_peer(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("[README_EN.md](other.md)")
            (root / "README_EN.md").write_text('<a href="./README.md">中文</a>')
            findings = check_project_pairs(root)
            self.assertIn("missing English switch link: README.md", findings)
            self.assertNotIn("missing Chinese switch link: README_EN.md", findings)

    def test_retained_governance_baselines_preserve_source_records(self):
        data = ROOT / "docs/governance/data"
        for filename, key, hash_key, count in (
            ("2026-12-18-audit-baseline.json", "source_documents", "original_sha256", 9),
            ("2026-12-22-content-migration.json", "sources", "source_sha256", 107),
        ):
            records = json.loads((data / filename).read_text(encoding="utf-8"))[key]
            self.assertEqual(len(records), count)
            for record in records:
                self.assertRegex(record[hash_key], r"^[a-f0-9]{64}$")
        decisions = json.loads((data / "r01-decisions.json").read_text(encoding="utf-8"))
        self.assertEqual(len({row["id"] for row in decisions["rows"]}), 28)
        self.assertCountEqual(
            [row["decision"] for row in decisions["rows"]],
            [key for key, count in decisions["counts"].items() for _ in range(count)],
        )

    def test_draft_and_raw_run_files_are_rejected_but_summaries_are_allowed(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            unwanted = (
                "docs/archive/internal/draft.md",
                "docs/reviews/sample/frozen-packages/en/example/SKILL.md",
                "docs/governance/data/sample/artifacts/transcript.json",
                "docs/governance/data/sample/run-manifest.json",
                "docs/skill-quality-engineering/runs/report.json",
                "docs/reviews/sample/runner.log",
            )
            for rel in (*unwanted, "docs/governance/data/sample/summary.json"):
                (root / rel).parent.mkdir(parents=True, exist_ok=True)
                (root / rel).write_text("example")
            self.assertCountEqual(check_process_artifacts(root),
                                  [f"process artifact in repository: {rel}" for rel in unwanted])

    def test_local_doc_line_numbers_and_missing_html_targets_fail(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "guide.md").write_text(
                '## Overview\n[old](guide.md#L4-L6) [ok](guide.md#overview) <a href="./missing.md">x</a>'
            )
            self.assertCountEqual(check_relative_links(root, ("guide.md",)), [
                "unstable document line link in guide.md: guide.md#L4-L6",
                "broken relative link in guide.md: ./missing.md",
            ])

    def test_sections_support_chinese_duplicates_and_explicit_ids(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "guide.md").write_text(
                '## 中文 Guide\n## 中文 Guide\n<a id="ledger"></a>\n'
                '[one](#中文-guide) [two](#中文-guide-1) [id](#ledger) [missing](#stale)\n'
                '```md\n## Stale\n```\n', encoding="utf-8"
            )
            self.assertEqual(check_relative_links(root, ("guide.md",)),
                             ["missing section in guide.md: #stale"])

    def test_registry_sources_survive_pair_retirement(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            registry = root / "docs/governance/skill-governance-registry.yaml"
            registry.parent.mkdir(parents=True)
            registry.write_text('{"source": "docs/decision.md#v1", "url": "https://example.org/docs/external.md"}')
            self.assertEqual(check_registry_sources(root), ["missing registry source: docs/decision.md"])
            (root / "docs/decision.md").write_text("# V1")
            self.assertEqual(check_registry_sources(root), [])

    def test_sqet_entrypoints_are_registered_as_bilingual_project_pairs(self):
        expected_pairs = (
            (
                "docs/skill-quality-engineering/README.md",
                "docs/skill-quality-engineering/README_EN.md",
            ),
            (
                "docs/skill-quality-engineering/SKILL_QUALITY_EVALUATION_MODEL.md",
                "docs/skill-quality-engineering/SKILL_QUALITY_EVALUATION_MODEL_EN.md",
            ),
            (
                "docs/skill-quality-engineering/SKILL_EVAL_CONTRACT.md",
                "docs/skill-quality-engineering/SKILL_EVAL_CONTRACT_EN.md",
            ),
            (
                "docs/skill-quality-engineering/SKILL_QUALITY_PILOT.md",
                "docs/skill-quality-engineering/SKILL_QUALITY_PILOT_EN.md",
            ),
            ("docs/skill-quality-engineering/EVALUATION_DESIGN.md", "docs/skill-quality-engineering/EVALUATION_DESIGN_EN.md"),
            ("docs/skill-quality-engineering/QUICK_START.md", "docs/skill-quality-engineering/QUICK_START_EN.md"),
            ("docs/skill-quality-engineering/guides/README.md", "docs/skill-quality-engineering/guides/README_EN.md"),
            ("docs/skill-quality-engineering/guides/LEVEL_ACCEPTANCE.md", "docs/skill-quality-engineering/guides/LEVEL_ACCEPTANCE_EN.md"),
            ("docs/skill-quality-engineering/guides/RISK_BASED_EVALUATION.md", "docs/skill-quality-engineering/guides/RISK_BASED_EVALUATION_EN.md"),
            ("docs/skill-quality-engineering/guides/CLAIM_EVIDENCE_MAPPING.md", "docs/skill-quality-engineering/guides/CLAIM_EVIDENCE_MAPPING_EN.md"),
            ("docs/skill-quality-engineering/guides/BENCHMARK_DESIGN.md", "docs/skill-quality-engineering/guides/BENCHMARK_DESIGN_EN.md"),
            ("docs/skill-quality-engineering/guides/JUDGE_CALIBRATION.md", "docs/skill-quality-engineering/guides/JUDGE_CALIBRATION_EN.md"),
            ("docs/skill-quality-engineering/guides/EVIDENCE_LIFECYCLE.md", "docs/skill-quality-engineering/guides/EVIDENCE_LIFECYCLE_EN.md"),
            ("docs/skill-quality-engineering/guides/SKILL_UP_MAPPING.md", "docs/skill-quality-engineering/guides/SKILL_UP_MAPPING_EN.md"),
            ("docs/skill-quality-engineering/examples/analytical-skill.md", "docs/skill-quality-engineering/examples/analytical-skill_EN.md"),
            ("docs/skill-quality-engineering/examples/executable-skill.md", "docs/skill-quality-engineering/examples/executable-skill_EN.md"),
            ("docs/skill-quality-engineering/examples/router-skill.md", "docs/skill-quality-engineering/examples/router-skill_EN.md"),
            ("docs/skill-quality-engineering/templates/BENCHMARK_PLAN_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/BENCHMARK_PLAN_TEMPLATE.md"),
            ("docs/skill-quality-engineering/templates/JUDGE_CALIBRATION_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/JUDGE_CALIBRATION_TEMPLATE.md"),
            ("docs/skill-quality-engineering/templates/PILOT_DECISION_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/PILOT_DECISION_TEMPLATE.md"),
            ("docs/skill-quality-engineering/WORKED_EXAMPLE.md", "docs/skill-quality-engineering/WORKED_EXAMPLE_EN.md"),
            ("docs/skill-quality-engineering/PRACTICE_GUIDE.md", "docs/skill-quality-engineering/PRACTICE_GUIDE_EN.md"),
            ("docs/skill-quality-engineering/templates/SKILL_BEHAVIOR_CONTRACT_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_BEHAVIOR_CONTRACT_TEMPLATE.md"),
            ("docs/skill-quality-engineering/templates/SKILL_EVIDENCE_REPORT_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_EVIDENCE_REPORT_TEMPLATE.md"),
            ("docs/skill-quality-engineering/templates/SKILL_QUALITY_CI_GUIDE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_QUALITY_CI_GUIDE.md"),
            ("docs/skill-quality-engineering/templates/SKILL_QUALITY_PROFILE_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_QUALITY_PROFILE_TEMPLATE.md"),
            ("docs/skill-quality-engineering/templates/SKILL_RISK_PROFILE_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_RISK_PROFILE_TEMPLATE.md"),
        )

        for pair in expected_pairs:
            with self.subTest(pair=pair):
                self.assertIn(pair, PROJECT_PAIRS)

    def test_composition_catalog_is_registered_as_a_bilingual_pair(self):
        self.assertIn(
            ("docs/catalog/skills-composition.md", "docs/catalog/skills-composition_EN.md"),
            PROJECT_PAIRS,
        )

    def test_reports_missing_english_mirror(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("README_EN.md", encoding="utf-8")
            findings = check_project_pairs(root)
            self.assertIn("missing English mirror: README_EN.md", findings)

    def test_reports_missing_reverse_switch(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text("README_EN.md", encoding="utf-8")
            (root / "README_EN.md").write_text("English only", encoding="utf-8")
            findings = check_project_pairs(root)
            self.assertIn("missing Chinese switch link: README_EN.md", findings)

    def test_reports_broken_relative_markdown_link(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "docs").mkdir()
            (root / "docs/guide.md").write_text(
                "See [missing](./missing.md) and [web](https://example.com).\n",
                encoding="utf-8",
            )
            findings = check_relative_links(root, ("docs/guide.md",))
            self.assertEqual(
                findings,
                ["broken relative link in docs/guide.md: ./missing.md"],
            )

    def test_ignores_links_inside_fenced_code(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "guide.md").write_text(
                "```markdown\n[example](./not-a-real-file.md)\n```\n",
                encoding="utf-8",
            )
            self.assertEqual(check_relative_links(root, ("guide.md",)), [])

    def test_reports_english_metadata_leak_in_chinese_readme(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "README.md").write_text(
                "Use this skill when you need an English catalog entry.\n",
                encoding="utf-8",
            )
            self.assertEqual(
                check_chinese_readme_metadata_leak(root),
                ["English Skill metadata leaked into README.md"],
            )

    def test_readme_points_to_catalog_and_real_install_targets(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            for lang, suffix in (("zh", ""), ("en", "_EN")):
                leaf = root / "skills" / lang / "testing-types" / "alpha"
                leaf.mkdir(parents=True)
                (leaf / "SKILL.md").touch()
                (root / f"README{suffix}.md").write_text(
                    f"[Catalog](docs/catalog/skills-index{suffix}.md)\\n"
                    "npx skills add naodeng/awesome-qa-skills --skill alpha\\n")
            self.assertEqual(check_catalog(root), [])
            (root / "README.md").write_text("npx skills add naodeng/awesome-qa-skills --skill missing\\n")
            findings = check_catalog(root)
            self.assertTrue(any("missing catalog link" in item for item in findings))
            self.assertTrue(any("unknown Skill" in item for item in findings))

    def test_catalog_reports_language_directory_drift(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "skills/zh/testing-types/alpha").mkdir(parents=True)
            (root / "skills/en/testing-types/beta").mkdir(parents=True)
            (root / "README.md").write_text("", encoding="utf-8")
            (root / "README_EN.md").write_text("", encoding="utf-8")
            findings = check_catalog(root)
            self.assertIn("zh/en testing-type directory names differ", findings)

    def test_governance_contracts_and_install_sync_are_registered(self):
        pairs = set(PROJECT_PAIRS)
        self.assertIn(
            ("docs/governance/DEPRECATION_DECISION_CONTRACT.md", "docs/governance/DEPRECATION_DECISION_CONTRACT_EN.md"),
            pairs,
        )
        self.assertIn(
            ("docs/governance/BILINGUAL_CONSISTENCY_CONTRACT.md", "docs/governance/BILINGUAL_CONSISTENCY_CONTRACT_EN.md"),
            pairs,
        )
        self.assertIn(
            ("docs/governance/QUALITY_SCORE_EVAL_CONTRACT.md", "docs/governance/QUALITY_SCORE_EVAL_CONTRACT_EN.md"),
            pairs,
        )
        self.assertIn(
            ("docs/governance/WORKFLOW_EVAL_INSTALL_SYNC.md", "docs/governance/WORKFLOW_EVAL_INSTALL_SYNC_EN.md"),
            pairs,
        )
        self.assertIn(
            ("docs/SKILL_MATCHING_REGISTER.md", "docs/SKILL_MATCHING_REGISTER_EN.md"),
            pairs,
        )

    def test_workflow_checklists_match_bilingual_packages(self):
        by_language = {}
        for lang in ("zh", "en"):
            directory = ROOT / "skills" / lang / "testing-workflows"
            by_language[lang] = {p.name for p in directory.iterdir() if (p / "SKILL.md").is_file()}
        self.assertTrue(by_language["zh"])
        self.assertEqual(by_language["zh"], by_language["en"])
        names = by_language["zh"]
        tables = []
        for suffix in ("", "_EN"):
            path = ROOT / f"docs/governance/WORKFLOW_EVAL_INSTALL_SYNC{suffix}.md"
            rows = []
            for line in path.read_text(encoding="utf-8").splitlines():
                if not line.startswith("| `"):
                    continue
                name, zh, en, cases = [cell.strip().strip("`") for cell in line.strip("|").split("|")]
                self.assertEqual(zh, f"skills/zh/testing-workflows/{name}")
                self.assertEqual(en, f"skills/en/testing-workflows/{name}")
                self.assertIn("eval.yaml", cases)
                for package in (zh, en):
                    self.assertTrue((ROOT / package / "evals/eval.yaml").is_file(), package)
                rows.append(name)
            self.assertCountEqual(rows, names, path)
            tables.append(rows)
        self.assertEqual(*tables)

    def test_bilingual_project_pairs_are_unique(self):
        self.assertEqual(
            len(PROJECT_PAIRS),
            len(set(PROJECT_PAIRS)),
        )
        self.assertIn(
            ("docs/SKILL_MATCHING_REGISTER.md", "docs/SKILL_MATCHING_REGISTER_EN.md"),
            PROJECT_PAIRS,
        )

    def test_governance_contracts_expose_required_rules(self):
        required_terms = {
            "docs/governance/DEPRECATION_DECISION_CONTRACT.md": (
                "Deprecated", "Archived", "replacement", "retained_boundary", "migration", "human_decision", "UNASSESSED",
            ),
            "docs/governance/BILINGUAL_CONSISTENCY_CONTRACT.md": (
                "NAME.md", "NAME_EN.md", "SKILL.md", "data-skill", "Generated", "check_docs_bilingual.py",
            ),
            "docs/governance/QUALITY_SCORE_EVAL_CONTRACT.md": (
                "Problem Value", "Scope Clarity", "Eval Coverage", ">=80 Stable", "成功路径", "信息不完整", "范围或风险边界", "NOT_SCORED", "NOT_RUN",
            ),
            "docs/governance/CANDIDATE_SKILL_15_STEP_TEMPLATE.md": (
                "Identify Quality Gap", "Capability Match", "Define Non-goals", "Implement", "Eval", "Observe Usage", "Re-evaluate",
            ),
            "docs/governance/SKILL_GOVERNANCE_V1.md": (
                "Prompt", "Non-goals", "Workflow", "Deprecation", "NOT_RUN", "NOT_SCORED", "release-checks",
            ),
        }
        for rel_path, terms in required_terms.items():
            content = (ROOT / rel_path).read_text(encoding="utf-8")
            for term in terms:
                self.assertIn(term, content, f"{term} missing from {rel_path}")


if __name__ == "__main__":
    unittest.main()
