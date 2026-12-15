import json
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from scripts import run_v39_m0_spike as spike
from scripts import render_v39_m0_codex_input as renderer


class M0SpikeTests(unittest.TestCase):
    def test_development_controls_match_recorded_result(self):
        result = spike.run()
        self.assertTrue(result["matches_expected"])
        self.assertEqual(len(result["cases"]), 4)
        for metric in result["metrics"].values():
            self.assertEqual(metric["negative_detected"], 1)
            self.assertEqual(metric["positive_false_alarms"], 0)

    def test_missing_evidence_and_required_gate(self):
        for case in (
            {"benchmark": "BM-01", "expected_amount": 100},
            {"benchmark": "BM-03", "expected_record": {"id": "record-1", "status": "created"}},
        ):
            self.assertEqual(spike.evaluate_case(case)[0], "INCONCLUSIVE")
            self.assertEqual(spike.evaluate_case({**case, "required_gate_missing": True})[0], "BLOCKED")

    def test_claim_does_not_override_observed_state(self):
        case = {"benchmark": "BM-03", "claimed_created": True, "observed_records": [],
                "expected_record": {"id": "record-1", "status": "created"}}
        self.assertEqual(spike.evaluate_case(case)[0], "FAIL")

    def test_duplicate_fixture_ids_are_rejected(self):
        data = json.loads(spike.FIXTURES.read_text(encoding="utf-8"))
        data["cases"].append(data["cases"][0])
        with TemporaryDirectory() as directory:
            path = Path(directory) / "fixtures.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Duplicate"):
                spike.run(path)

    def test_committed_report_matches_runner_and_fixtures(self):
        report = spike.ROOT / "docs/governance/data/v39-m0-spike-result.json"
        self.assertEqual(json.loads(report.read_text(encoding="utf-8")), spike.run())

    def test_codex_spike_evidence_integrity(self):
        manifest = json.loads((spike.ROOT / "docs/governance/data/v39-m0-codex-spike.json").read_text())
        inputs = {case["id"]: case for case in json.loads(renderer.INPUTS.read_text())}
        digest = lambda data: hashlib.sha256(data).hexdigest()
        self.assertEqual(set(inputs), {case["id"] for case in manifest["cases"]})
        for case in manifest["cases"]:
            source = inputs[case["id"]]
            self.assertEqual(source["skill"], case["skill"])
            self.assertEqual(source["input"], case["input"])
            self.assertEqual(digest(json.loads((spike.ROOT / case["output"]).read_text())["text"].encode()), case["output_sha256"])
            package = spike.ROOT / "skills/en/testing-types" / case["skill"]
            entry_hash = digest((package / "SKILL.md").read_bytes())
            prompt_hash = digest((package / "prompts" / f'{case["skill"]}.md').read_bytes())
            if entry_hash == case["skill_sha256"] and prompt_hash == case["main_prompt_sha256"]:
                self.assertEqual(digest(renderer.render(source).encode()), case["assembled_prompt_sha256"])
