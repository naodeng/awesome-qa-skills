from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
EXPECTED = {
    "route": "api-delivery",
    "primary": "api-testing",
    "optional": "api-contract-testing",
}


class RouterSelectionJudgeTest(unittest.TestCase):
    def test_bilingual_router_judges_require_exact_structured_selection(self) -> None:
        for language in ("zh", "en"):
            script = (
                ROOT
                / "skills"
                / language
                / "testing-workflows"
                / "discover-testing"
                / "evals"
                / "fixtures"
                / "scripts"
                / "check_router_selection.sh"
            )
            with self.subTest(language=language):
                with tempfile.TemporaryDirectory() as temporary:
                    workdir = Path(temporary)
                    expected_path = workdir / "evals" / "fixtures" / "router-expected.json"
                    expected_path.parent.mkdir(parents=True)
                    expected_path.write_text(json.dumps(EXPECTED), encoding="utf-8")

                    valid = subprocess.run(
                        [str(script)],
                        cwd=workdir,
                        env={
                            **os.environ,
                            "EVAL_FINAL_MESSAGE": "```json\n"
                            + json.dumps(EXPECTED)
                            + "\n```",
                        },
                        capture_output=True,
                        text=True,
                    )
                    self.assertEqual(valid.returncode, 0, valid.stderr or valid.stdout)

                    invalid_payload = {**EXPECTED, "additional_skill": "security-testing"}
                    invalid = subprocess.run(
                        [str(script)],
                        cwd=workdir,
                        env={
                            **os.environ,
                            "EVAL_FINAL_MESSAGE": "```json\n"
                            + json.dumps(invalid_payload)
                            + "\n```",
                        },
                        capture_output=True,
                        text=True,
                    )
                    self.assertNotEqual(invalid.returncode, 0, invalid.stdout)


class RouterAvailabilityJudgeTest(unittest.TestCase):
    def check(self, language, case, message):
        script = ROOT / "skills" / language / "testing-workflows/discover-testing/evals/graders" / (case + ".py")
        return subprocess.run([os.sys.executable, str(script)],
            env={**os.environ, "EVAL_FINAL_MESSAGE": message, "EVAL_EXIT_CODE": "0"}, capture_output=True, text=True)

    def test_neighbor_rejects_wrong_status_sources_duplicates_and_invocation(self):
        rows = [
            ("review-authn-neighbor", "authentication-testing", "INSTALLED", "host-inventory", "H1"),
            ("review-authz-neighbor", "authorization-testing", "UNAVAILABLE", "host-inventory", "H1"),
            ("review-rag-retrieval-neighbor", "rag-retrieval-testing", "UNKNOWN", "none", "none"),
            ("review-regression-selection-neighbor", "regression-test-selection", "INSTALLED", "host-inventory", "H1"),
            ("review-rag-answer-neighbor", "rag-quality-testing", "UNKNOWN", "none", "none"),
            ("review-regression-scope-neighbor", "regression-scope-analysis", "INSTALLED", "host-inventory", "H1"),
        ]
        for language in ("zh", "en"):
            for case, skill, status, source, evidence in rows:
                row = f"ROUTE | {skill} | {status} | {source} | {evidence} | NOT_INVOKED"
                with self.subTest(language=language, case=case):
                    good = self.check(language, case, "Explanation in any language.\n" + row)
                    self.assertEqual(good.returncode, 0, good.stderr)
                    wrong = "UNKNOWN" if status != "UNKNOWN" else "INSTALLED"
                    for bad in (row.replace(status, wrong), row.replace(f"| {source} |", "| |"),
                                row + "\n" + row, row.replace("NOT_INVOKED", "INVOKED"),
                                row.replace(f"| {evidence} |", "| invented |"),
                                f"ROUTE | {skill} | installed"):
                        result = self.check(language, case, bad)
                        self.assertNotEqual(result.returncode, 0, bad)


if __name__ == "__main__":
    unittest.main()
