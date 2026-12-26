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


    def test_phase1_strict_replay_is_distinct_from_historical_passes(self):
        for suffix in ("", "_EN"):
            review = ROOT / f"docs/governance/PHASE_1_MATCH_REVIEW{suffix}.md"
            text = review.read_text(encoding="utf-8")
            for marker in ("32/32", "720s", "ERROR", "INSUFFICIENT_EVIDENCE"):
                self.assertIn(marker, text, review)
