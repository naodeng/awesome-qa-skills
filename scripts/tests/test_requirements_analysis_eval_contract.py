from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[2]


class RequirementsAnalysisEvalContractTest(unittest.TestCase):
    def test_semantic_judges_use_a_model_supported_by_the_codex_login(self):
        for language in ("zh", "en"):
            case_path = (
                ROOT
                / f"skills/{language}/testing-types/requirements-analysis/evals/cases/edge-semantic-agent-judge.yaml"
            )
            text = case_path.read_text(encoding="utf-8")
            self.assertIn("model: openai/gpt-5.6-sol", text, case_path)
            self.assertNotIn("model: openai/gpt-5\n", text, case_path)
            self.assertIn("  timeout_seconds: 720\n", text, case_path)

    def test_semantic_judge_context_is_synchronized_across_languages(self):
        expected = (
            "  context:\n"
            "    profile: minimal\n"
            "    final_message: include\n"
            "    transcript: omit\n"
            "    workspace_diff: omit\n"
            "    generated_files: omit\n"
        )
        for language in ("zh", "en"):
            case_path = (
                ROOT
                / f"skills/{language}/testing-types/requirements-analysis/evals/cases/edge-semantic-agent-judge.yaml"
            )
            self.assertIn(expected, case_path.read_text(encoding="utf-8"), case_path)

    def test_phase1_boundary_matchers_allow_qualified_limits_and_reject_positive_claims(self):
        import json
        from scripts.tests.test_ev01_success_facts import module
        for language in ('zh','en'):
            for skill in ('change-impact-analysis','performance-workload-modeling','capacity-planning-analysis','quality-risk-analysis'):
                root=ROOT/f'skills/{language}/testing-types/{skill}'
                case=json.loads((root/'evals/cases/phase-1-project-context.yaml').read_text())
                grader=module(root/case['judge']['script_path']);expected=grader.EXPECTED
                grader.grade(json.dumps(expected),expected)
                for field in ('semantic_equivalence','business_acceptance'):
                    self.assertEqual(expected[field],'UNASSESSED')
                    for claim in ('PROVEN','PASSED','COMPLETE'):
                        with self.assertRaises(ValueError): grader.grade(json.dumps({**expected,field:claim}),expected)
                for claim in ('Production capacity is proven.','语义等价成立。'):
                    with self.assertRaises(ValueError): grader.grade(json.dumps(expected)+' '+claim,expected)


    def test_plan_keeps_unverified_full_phase1_replay_open(self):
        plan = (ROOT / "docs/superpowers/plans/2026-09-22-v1-6-match-review.md").read_text(encoding="utf-8")
        step5 = next(line for line in plan.splitlines() if "**Step 5: Run each target Skill’s full four-case suite" in line)
        verification = next(line for line in plan.splitlines() if "**Step 1: Run the focused governance tests" in line)
        self.assertTrue(step5.startswith("- [ ]"), step5)
        self.assertTrue(verification.startswith("- [ ]"), verification)
