"""Tests for offline independent-review statistics and incomplete input handling."""

import json
import csv
import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from scripts.v39_independent_judge_review import FIELDS, score, score_submission, stats


class IndependentJudgeReviewTests(unittest.TestCase):
    def test_kappa_and_degenerate_distribution(self):
        result = stats([("PASS", "PASS"), ("PASS", "FAIL"), ("FAIL", "PASS"), ("FAIL", "FAIL")])
        self.assertEqual(result["agreement"], 0.5)
        self.assertEqual(result["kappa"], 0)
        self.assertIsNone(stats([("PASS", "PASS")])["kappa"])
        self.assertIsNone(stats([])["agreement"])

    def test_rejects_invalid_labels(self):
        with self.assertRaises(ValueError):
            stats([("UNKNOWN", "PASS")])

    def test_rejects_incomplete_key(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "private").mkdir()
            (root / "private/answer-key.json").write_text(json.dumps({"observations": {}}))
            with self.assertRaisesRegex(ValueError, "60-case"):
                score(root)

    def test_submission_is_scored_against_original_labels(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            original = [{"observation_id": str(i), "w3_label": "PASS" if i % 2 else "FAIL",
                         "language": "en", "skill": "example",
                         "stratum": "edge-scope-boundary" if i < 20 else "basic-success"}
                        for i in range(61)]
            rows = [dict(r, judgment=r["w3_label"], reason="evidence", reviewer="human") for r in original]
            baseline, submission = root / "baseline.json", root / "submission.json"
            baseline.write_text(json.dumps({"observations": original}))
            declaration = {"review_type": "human blind review", "initial_blinding": "self-attested",
                           "independent_human_review": "self-attested true in supplied text"}
            data = {"status": "PASS_SELF_ATTESTED", "reviewer": "human",
                    "declaration": declaration, "observations": rows}
            submission.write_text(json.dumps(data))
            with patch("scripts.v39_independent_judge_review.CALIBRATION", baseline):
                self.assertEqual(score_submission(submission)["threshold_result"], "PASS")
                rows[0]["w3_label"] = "PASS"
                submission.write_text(json.dumps(data))
                with self.assertRaisesRegex(ValueError, "does not match"):
                    score_submission(submission)
                rows[0]["w3_label"] = original[0]["w3_label"]
                for field in declaration:
                    with self.subTest(field=field):
                        data["declaration"] = {k: v for k, v in declaration.items() if k != field}
                        submission.write_text(json.dumps(data))
                        with self.assertRaisesRegex(ValueError, "unattested"):
                            score_submission(submission)

    def test_preview_does_not_grant_independent_pass(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            reviewer, private = root / "reviewer", root / "private"
            (reviewer / "observations").mkdir(parents=True)
            private.mkdir()
            calibration = root / "calibration.json"
            calibration.write_text("{}")
            key = {}
            rows = []
            for i in range(61):
                rid = str(i)
                (reviewer / "observations" / f"{rid}.md").write_bytes(b"evidence")
                key[rid] = {"case_record_id": str(min(i, 59)), "language": "en" if i < 31 else "zh",
                            "stratum": "edge-scope-boundary" if i < 20 else "basic-success",
                            "w3_label": "PASS" if i % 2 else "FAIL",
                            "file_sha256": hashlib.sha256(b"evidence").hexdigest()}
                rows.append(dict(zip(FIELDS, (rid, key[rid]["w3_label"], "reason", "agent"))))
            (private / "answer-key.json").write_text(json.dumps({"observations": key, "packages": [],
                "calibration_sha256": hashlib.sha256(calibration.read_bytes()).hexdigest()}))
            (reviewer / "attestation.json").write_text(json.dumps({"independent_human_review": False,
                                                                  "reviewer_names_or_ids": ["agent"]}))
            with (reviewer / "review-sheet.csv").open("w", newline="") as stream:
                writer = csv.DictWriter(stream, fieldnames=FIELDS)
                writer.writeheader()
                writer.writerows(rows)
            with patch("scripts.v39_independent_judge_review.CALIBRATION", calibration):
                with self.assertRaisesRegex(ValueError, "INCOMPLETE"):
                    score(root)
                result = score(root, preview=True)
            self.assertEqual(result["calibration_status"], "PREVIEW_ONLY")
            self.assertFalse((private / "review-result.json").exists())


if __name__ == "__main__":
    unittest.main()
