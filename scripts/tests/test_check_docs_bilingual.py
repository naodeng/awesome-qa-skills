from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts.check_docs_bilingual import (
    PROJECT_PAIRS,
    check_catalog,
    check_chinese_readme_metadata_leak,
    check_project_pairs,
    check_relative_links,
)


class DocsBilingualCheckTest(unittest.TestCase):
    def test_active_governance_and_remediation_have_checked_mirrors(self):
        for stem in (
            "docs/governance/SKILL_GOVERNANCE_ROADMAP",
            "docs/governance/V39_RC_FOLLOWUP_PLAN",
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
        expected_pairs = (
            (
                "docs/reviews/2026-09-10-requirement-strategy-governance.md",
                "docs/reviews/2026-09-10-requirement-strategy-governance_EN.md",
            ),
            (
                "docs/reviews/2026-10-06-all-skills-review.md",
                "docs/reviews/2026-10-06-all-skills-review_EN.md",
            ),
            (
                "docs/reviews/2026-10-07-all-skills-repair-review.md",
                "docs/reviews/2026-10-07-all-skills-repair-review_EN.md",
            ),
            (
                "docs/reviews/2026-11-30-v3.9-rc-candidate-reconciliation.md",
                "docs/reviews/2026-11-30-v3.9-rc-candidate-reconciliation_EN.md",
            ),
            (
                "docs/reviews/2026-11-30-v3.9-rc-first-batch.md",
                "docs/reviews/2026-11-30-v3.9-rc-first-batch_EN.md",
            ),
            (
                "docs/reviews/2026-11-30-v3.9-rc-batch-2.md",
                "docs/reviews/2026-11-30-v3.9-rc-batch-2_EN.md",
            ),
            (
                "docs/reviews/2026-11-30-v3.9-rc-batch-3.md",
                "docs/reviews/2026-11-30-v3.9-rc-batch-3_EN.md",
            ),
            (
                "docs/reviews/2026-11-30-v3.9-rc-batch-4.md",
                "docs/reviews/2026-11-30-v3.9-rc-batch-4_EN.md",
            ),
            (
                "docs/reviews/2026-11-30-v3.9-rc-evidence-readiness.md",
                "docs/reviews/2026-11-30-v3.9-rc-evidence-readiness_EN.md",
            ),
            (
                "docs/reviews/2026-11-30-v3.9-rc-eval-results.md",
                "docs/reviews/2026-11-30-v3.9-rc-eval-results_EN.md",
            ),
            (
                "docs/reviews/2026-11-30-v3.9-rc-m0-closeout.md",
                "docs/reviews/2026-11-30-v3.9-rc-m0-closeout_EN.md",
            ),
            (
                "docs/reviews/2026-11-30-v3.9-rc-batch-5.md",
                "docs/reviews/2026-11-30-v3.9-rc-batch-5_EN.md",
            ),
            (
                "docs/reviews/2026-11-30-v3.9-rc-batch-6.md",
                "docs/reviews/2026-11-30-v3.9-rc-batch-6_EN.md",
            ),
            (
                "docs/reviews/2026-12-05-v39-rc-p1-unknown-semantic-review.md",
                "docs/reviews/2026-12-05-v39-rc-p1-unknown-semantic-review_EN.md",
            ),
            (
                "docs/reviews/2026-12-06-v39-p1-capability-overlap-review.md",
                "docs/reviews/2026-12-06-v39-p1-capability-overlap-review_EN.md",
            ),
            (
                "docs/reviews/2026-12-06-v39-script-grader-calibration.md",
                "docs/reviews/2026-12-06-v39-script-grader-calibration_EN.md",
            ),
            (
                "docs/reviews/2026-12-07-v39-qa115-dependency-eval.md",
                "docs/reviews/2026-12-07-v39-qa115-dependency-eval_EN.md",
            ),
            (
                "docs/reviews/2026-12-07-v39-w3-stability-sampling.md",
                "docs/reviews/2026-12-07-v39-w3-stability-sampling_EN.md",
            ),
            (
                "docs/reviews/2026-12-14-v39-human-judge-calibration/README.md",
                "docs/reviews/2026-12-14-v39-human-judge-calibration/README_EN.md",
            ),
            (
                "docs/reviews/2026-12-14-v39-quality-score-batch-01.md",
                "docs/reviews/2026-12-14-v39-quality-score-batch-01_EN.md",
            ),
            (
                "docs/reviews/2026-12-14-v39-quality-score-final.md",
                "docs/reviews/2026-12-14-v39-quality-score-final_EN.md",
            ),
            (
                "docs/reviews/2026-12-15-v39-canonical-score-followup.md",
                "docs/reviews/2026-12-15-v39-canonical-score-followup_EN.md",
            ),
            (
                "docs/reviews/2026-12-15-v39-independent-review-preparation.md",
                "docs/reviews/2026-12-15-v39-independent-review-preparation_EN.md",
            ),
            (
                "docs/reviews/2026-12-15-v39-judge-assisted-recheck.md",
                "docs/reviews/2026-12-15-v39-judge-assisted-recheck_EN.md",
            ),
            (
                "docs/reviews/2026-12-15-v39-judge-calibration.md",
                "docs/reviews/2026-12-15-v39-judge-calibration_EN.md",
            ),
            (
                "docs/reviews/2026-12-15-v39-judge-human-submission.md",
                "docs/reviews/2026-12-15-v39-judge-human-submission_EN.md",
            ),
            (
                "docs/reviews/2026-12-15-v39-judge-remediation.md",
                "docs/reviews/2026-12-15-v39-judge-remediation_EN.md",
            ),
            (
                "docs/reviews/2026-10-07-review-runtime-followup.md",
                "docs/reviews/2026-10-07-review-runtime-followup_EN.md",
            ),
            (
                "docs/reviews/2026-10-08-review-runtime-continuation.md",
                "docs/reviews/2026-10-08-review-runtime-continuation_EN.md",
            ),
            (
                "docs/reviews/2026-10-09-free-qa-skills-learning-review.md",
                "docs/reviews/2026-10-09-free-qa-skills-learning-review_EN.md",
            ),
            (
                "docs/reviews/2026-10-16-ai-native-qa-development-landscape.md",
                "docs/reviews/2026-10-16-ai-native-qa-development-landscape_EN.md",
            ),
            (
                "docs/reviews/2026-10-16-all-skills-review-update.md",
                "docs/reviews/2026-10-16-all-skills-review-update_EN.md",
            ),
            (
                "docs/reviews/2026-10-25-github-qa-skills-iteration-research.md",
                "docs/reviews/2026-10-25-github-qa-skills-iteration-research_EN.md",
            ),
            (
                "docs/reviews/2026-11-23-ai-native-qa-skill-gap-review.md",
                "docs/reviews/2026-11-23-ai-native-qa-skill-gap-review_EN.md",
            ),
        )

        for pair in expected_pairs:
            with self.subTest(pair=pair):
                self.assertIn(pair, PROJECT_PAIRS)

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
            ("docs/skill-quality-engineering/CURRENT_EVIDENCE_REVIEW.md", "docs/skill-quality-engineering/CURRENT_EVIDENCE_REVIEW_EN.md"),
            ("docs/skill-quality-engineering/PRACTICE_GUIDE.md", "docs/skill-quality-engineering/PRACTICE_GUIDE_EN.md"),
            ("docs/skill-quality-engineering/templates/SKILL_BEHAVIOR_CONTRACT_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_BEHAVIOR_CONTRACT_TEMPLATE.md"),
            ("docs/skill-quality-engineering/templates/SKILL_EVIDENCE_REPORT_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_EVIDENCE_REPORT_TEMPLATE.md"),
            ("docs/skill-quality-engineering/templates/SKILL_QUALITY_CI_GUIDE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_QUALITY_CI_GUIDE.md"),
            ("docs/skill-quality-engineering/templates/SKILL_QUALITY_PROFILE_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_QUALITY_PROFILE_TEMPLATE.md"),
            ("docs/skill-quality-engineering/templates/SKILL_RISK_PROFILE_TEMPLATE_ZH.md", "docs/skill-quality-engineering/templates/SKILL_RISK_PROFILE_TEMPLATE.md"),
            ("evals/README.md", "evals/README_EN.md"),
            (
                "evidence/skill-quality/README.md",
                "evidence/skill-quality/README_EN.md",
            ),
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

    def test_catalog_reports_duplicate_and_missing_markers(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            for lang in ("zh", "en"):
                (root / f"skills/{lang}/testing-types/alpha").mkdir(parents=True)
                (root / f"skills/{lang}/testing-types/beta").mkdir(parents=True)
            body = "<!-- data-skill:alpha -->\n<!-- data-skill:alpha -->\n"
            (root / "README.md").write_text(body, encoding="utf-8")
            (root / "README_EN.md").write_text(body, encoding="utf-8")
            findings = check_catalog(root)
            self.assertTrue(any("duplicate Skill markers" in item for item in findings))
            self.assertTrue(any("missing Skill markers" in item for item in findings))

    def test_catalog_reports_language_directory_drift(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "skills/zh/testing-types/alpha").mkdir(parents=True)
            (root / "skills/en/testing-types/beta").mkdir(parents=True)
            (root / "README.md").write_text("", encoding="utf-8")
            (root / "README_EN.md").write_text("", encoding="utf-8")
            findings = check_catalog(root)
            self.assertIn("zh/en testing-type directory names differ", findings)


if __name__ == "__main__":
    unittest.main()
