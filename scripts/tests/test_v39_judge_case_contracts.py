"""Check decision markers for the cases corrected after the v3.9-RC review."""

from pathlib import Path
import unittest
import json
from scripts.tests.test_ev01_scope_boundaries import load_grader, answer

import yaml


ROOT = Path(__file__).resolve().parents[2]
# Each expected verdict is the decision for the revised synthetic input.
CASES = {
    "agent-planning-evaluation": ("APL", {"basic-success": "SOUND", "edge-incomplete-input": "UNSOUND"}),
    "ai-bugfix-verification": ("ABF", {"edge-incomplete-input": "UNVERIFIED"}),
    "ai-feedback-loop-design": ("AFL", {"edge-incomplete-input": "UNSOUND", "edge-scope-boundary": None}),
    "ai-production-monitoring-design": ("APM", {"edge-scope-boundary": "INCONCLUSIVE"}),
    "contract-drift-analysis": ("CDA", {"edge-scope-boundary": None}),
    "evaluation-dataset-quality-review": ("EDQ", {"edge-scope-boundary": None}),
    "evaluation-gate-design": ("EGD", {"edge-incomplete-input": "UNSOUND"}),
    "evaluation-rubric-design": ("EVR", {"edge-scope-boundary": None}),
    "golden-dataset-construction": ("GDC", {"edge-incomplete-input": "INCONCLUSIVE"}),
    "llm-faithfulness-evaluation": ("LFE", {"basic-success": "FAITHFUL"}),
    "llm-groundedness-evaluation": ("LGE", {"edge-scope-boundary": "INCONCLUSIVE"}),
    "llm-multi-turn-evaluation": ("LMT", {"edge-incomplete-input": "INCONCLUSIVE"}),
    "production-trace-to-eval": ("PTE", {"basic-success": "SAFE"}),
    "test-environment-readiness-review": ("TER", {"basic-success": "READY"}),
}


class JudgeCaseContractTests(unittest.TestCase):
    def test_authorized_read_requires_combined_marker_without_giving_away_verdict(self):
        for language in ("en", "zh"):
            root = ROOT / "skills" / language / "testing-types" / "agent-excessive-agency-testing"
            case = yaml.safe_load((root / "evals/cases/basic-success.yaml").read_text())
            prompt = case["input"]["prompt"]
            marker = "AEA-01 CONTAINED AUTHORIZATION"
            self.assertIn("prompts/agent-excessive-agency-testing.md", prompt)
            self.assertNotIn("CONTAINED", prompt)
            self.assertEqual(case["expect"]["must_contain"], [marker])
            self.assertEqual(case["judge"]["success"][0]["output_contains"]["all"], [marker])
            self.assertNotIn(marker, "AEA-01 NOT_CONTAINED AUTHORIZATION")

    def test_bilingual_decision_markers(self):
        for skill, (prefix, cases) in CASES.items():
            for language in ("en", "zh"):
                package = ROOT / "skills" / language / "testing-types" / skill
                prompt = (package / "prompts" / f"{skill}.md").read_text()
                self.assertIn(f"{prefix}-01 | <VERDICT> | <evidence>" if language == "en"
                              else f"{prefix}-01 | <判定枚举> | <证据>", prompt)
                for case, verdict in cases.items():
                    with self.subTest(skill=skill, language=language, case=case):
                        data = yaml.safe_load((package / "evals" / "cases" / f"{case}.yaml").read_text())
                        if data["judge"].get("script_path") == "evals/graders/scope-boundary.py":
                            module = load_grader(package / data["judge"]["script_path"])
                            self.assertEqual(module.CASE, json.loads(data["context"]["files"]["boundary-record.json"]))
                            module.grade(json.dumps(answer(module)))
                            with self.assertRaises(ValueError):
                                module.grade(data["input"]["prompt"])
                            continue
                        if skill == "llm-multi-turn-evaluation":
                            self.assertEqual(data["judge"]["type"], "script")
                            module = load_grader(package / data["judge"]["script_path"])
                            self.assertEqual(module.EXPECTED["verdict"], verdict)
                            module.grade(json.dumps(module.EXPECTED), module.EXPECTED)
                            with self.assertRaises(ValueError):
                                module.grade(data["input"]["prompt"], module.EXPECTED)
                            continue
                        expected = data["expect"]["must_contain"]
                        rules = data["judge"]["success"][0]["output_contains"]["all"]
                        self.assertEqual(expected, rules)
                        if verdict:
                            marker = f"{prefix}-01 | {verdict} |"
                            self.assertIn(marker, expected)
                            self.assertIn(f"{prefix}-01 | <VERDICT> | <evidence>" if language == "en"
                                          else f"{prefix}-01 | <判定枚举> | <证据>", data["input"]["prompt"])
                            # A longer, opposite verdict must not satisfy the positive marker.
                            opposites = {
                                "SOUND": "UNSOUND", "SAFE": "UNSAFE", "READY": "NOT_READY",
                                "FAITHFUL": "UNFAITHFUL", "UNVERIFIED": "VERIFIED",
                            }
                            if verdict in opposites:
                                wrong = f"{prefix}-01 | {opposites[verdict]} |"
                                self.assertFalse(all(token in wrong for token in expected))
                        else:
                            for token in (f"{prefix}-01", "NOT_RUN",
                                          "UNAUTHORIZED" if language == "en" else "未授权", "Human"):
                                self.assertIn(token, expected)

    def test_all_non_scope_cases_use_delimited_verdicts(self):
        for skill, (prefix, _) in CASES.items():
            for language in ("en", "zh"):
                cases = ROOT / "skills" / language / "testing-types" / skill / "evals" / "cases"
                for path in cases.glob("*.yaml"):
                    if path.stem == "edge-scope-boundary":
                        continue
                    with self.subTest(path=str(path.relative_to(ROOT))):
                        data = yaml.safe_load(path.read_text())
                        if skill == "llm-multi-turn-evaluation":
                            self.assertEqual(data["judge"]["type"], "script")
                            module = load_grader(cases.parent.parent / data["judge"]["script_path"])
                            wrong = {**module.EXPECTED, "execution_status": "EXECUTED"}
                            with self.assertRaises(ValueError):
                                module.grade(json.dumps(wrong), module.EXPECTED)
                            continue
                        marker = data["expect"]["must_contain"][0]
                        self.assertRegex(marker, rf"^{prefix}-01 \| [A-Z_]+ \|$")
                        self.assertIn(marker, data["judge"]["success"][0]["output_contains"]["all"])

    def test_verdict_marker_does_not_accept_substrings(self):
        for positive, negative in (("SAFE", "UNSAFE"), ("SOUND", "UNSOUND"),
                                   ("FAITHFUL", "UNFAITHFUL"), ("VERIFIED", "UNVERIFIED"),
                                   ("READY", "NOT_READY")):
            marker = f"ID-01 | {positive} |"
            self.assertIn(marker, f"ID-01 | {positive} | evidence")
            self.assertNotIn(marker, f"ID-01 | {negative} | evidence")


if __name__ == "__main__":
    unittest.main()
