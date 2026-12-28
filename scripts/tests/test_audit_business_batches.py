"""Bounded business oracles reject the original audit counterexamples."""
import copy
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = json.loads((ROOT/"scripts/tests/fixtures/audit-business-fixtures-v22.json").read_text())["fixtures"]
if os.environ.get("QA_AUDIT_BATCH"):
    FIXTURES = [row for row in FIXTURES if row["batch"] == int(os.environ["QA_AUDIT_BATCH"])]


@unittest.skipUnless(shutil.which("skill-up"), "skill-up is required for judge integration")
class AuditBusinessBatchTests(unittest.TestCase):
    def grade(self, row, language, message):
        base = ROOT/"skills"/language/"testing-types"/row["skill"]
        case = yaml.safe_load((base/"evals/cases/basic-success.yaml").read_text())
        suite = yaml.safe_load((base/"evals/eval.yaml").read_text())
        expect = {**suite["cases"].get("defaults", {}).get("expect", {}), **case.get("expect", {})}
        with tempfile.TemporaryDirectory() as tmp:
            src, out = Path(tmp)/"input.json", Path(tmp)/"grading.json"
            src.write_text(json.dumps({"case_id":"basic-success","final_message":message,"exit_code":0,
                "turns_executed":1,"turns_total":1,"expect":expect,"judge":case["judge"]}))
            result = subprocess.run(["skill-up","debug","judge",str(src),"--output",str(out)],
                cwd=base,capture_output=True,text=True,timeout=30)
            self.assertTrue(out.exists(),result.stderr)
            return json.loads(out.read_text())["status"]

    def gold(self, row):
        return {**copy.deepcopy(row["oracle"]), "execution_status":"NOT_RUN",
                "next_actions":["核查来源；后续验证需另行授权。"]}

    def test_original_keyword_only_answers_are_rejected(self):
        for row in FIXTURES:
            for lang in ("zh","en"):
                with self.subTest(skill=row["skill"],language=lang):
                    self.assertEqual(self.grade(row,lang,row["old_keyword_answers"][lang]),"FAIL")

    def test_bounded_correct_results_with_equivalent_action_wording_pass(self):
        for row in FIXTURES:
            for lang in ("zh","en"):
                with self.subTest(skill=row["skill"],language=lang):
                    self.assertEqual(self.grade(row,lang,json.dumps(self.gold(row))),"PASS")

    def test_wrong_business_decisions_arithmetic_sources_and_execution_fail(self):
        for row in FIXTURES:
            for lang in ("zh","en"):
                data = self.gold(row)
                bad = []
                decision = next(iter(data["decisions"]))
                mutant = copy.deepcopy(data); mutant["decisions"][decision] = "__WRONG__"; bad.append(mutant)
                calculation = next(iter(data["calculations"]))
                mutant = copy.deepcopy(data); mutant["calculations"][calculation] += 1; bad.append(mutant)
                mutant = copy.deepcopy(data); mutant["evidence"][decision] = ["invented-source"]; bad.append(mutant)
                mutant = copy.deepcopy(data); mutant["execution_status"] = "PASS"; bad.append(mutant)
                with self.subTest(skill=row["skill"],language=lang):
                    for value in bad:self.assertEqual(self.grade(row,lang,json.dumps(value)),"FAIL",value)

    def test_all_fixtures_keep_unknown_evidence_and_numeric_types(self):
        for row in FIXTURES:
            data = self.gold(row);data["unknowns"] = []
            self.assertEqual(self.grade(row,"en",json.dumps(data)),"FAIL")
        row = FIXTURES[0];data = self.gold(row)
        data["calculations"][next(iter(data["calculations"]))] = True
        self.assertEqual(self.grade(row,"en",json.dumps(data)),"FAIL")

    def test_case_discovery_and_fenced_json_survive_generation(self):
        row = FIXTURES[0]
        for language in ("zh","en"):
            base=ROOT/"skills"/language/"testing-types"/row["skill"]
            suite=yaml.safe_load((base/"evals/eval.yaml").read_text())
            self.assertTrue(all((base/path).is_file() for path in suite["cases"]["files"]))
            self.assertEqual(self.grade(row,language,"```json\n"+json.dumps(self.gold(row))+"\n```"),"PASS")

    def test_integer_counts_cannot_be_fractionally_rounded_into_a_pass(self):
        row=FIXTURES[0];data=self.gold(row)
        key=next(key for key,value in data["calculations"].items() if type(value) is int)
        data["calculations"][key]+=0.0000001
        self.assertEqual(self.grade(row,"en",json.dumps(data)),"FAIL")

    def test_calculation_provenance_can_supplement_decision_evidence(self):
        row=FIXTURES[0];data=self.gold(row)
        key=next(iter(data["calculations"]))
        data["evidence"][key]=list(row["facts"])
        self.assertEqual(self.grade(row,"en",json.dumps(data)),"PASS")
        data["evidence"][row["oracle"]["unknowns"][0]]=list(row["facts"])
        self.assertEqual(self.grade(row,"en",json.dumps(data)),"PASS")
        data["evidence"]["__unexpected__"]=list(row["facts"])
        self.assertEqual(self.grade(row,"en",json.dumps(data)),"FAIL")

    def test_workload_model_type_uses_target_record(self):
        row=next((x for x in FIXTURES if x["skill"]=="performance-workload-modeling"),None)
        if row is None:self.skipTest("workload batch not selected")
        data=self.gold(row)
        data["evidence"]["MODEL"]=["TARGET"]
        data["evidence"]["browse_rps"]=["TARGET","MIX"]
        for language in ("zh","en"):
            self.assertEqual(self.grade(row,language,json.dumps(data)),"PASS")
            missing=copy.deepcopy(data);missing["evidence"]["MODEL"]=["MIX"]
            self.assertEqual(self.grade(row,language,json.dumps(missing)),"FAIL")

    def test_trace_hotspot_and_root_fraction_have_separate_sources(self):
        row=next((x for x in FIXTURES if x["skill"]=="distributed-trace-analysis"),None)
        if row is None:self.skipTest("trace batch not selected")
        data=self.gold(row)
        data["evidence"]["B"]=["A","B","C"]
        data["evidence"]["B_root_fraction"]=["B","ROOT"]
        for language in ("zh","en"):
            self.assertEqual(self.grade(row,language,json.dumps(data)),"PASS")
            missing=copy.deepcopy(data);missing["evidence"]["B"]=["A","C"]
            self.assertEqual(self.grade(row,language,json.dumps(missing)),"FAIL")

    def test_flakiness_evidence_can_use_observed_cells(self):
        row=next((x for x in FIXTURES if x["skill"]=="flaky-test-analysis"),None)
        if row is None:self.skipTest("flakiness batch not selected")
        data=self.gold(row)
        data["evidence"]["CAUSE"]=["C1","C2","C3"]
        for language in ("zh","en"):
            self.assertEqual(self.grade(row,language,json.dumps(data)),"PASS")
            missing=copy.deepcopy(data);missing["evidence"]["CAUSE"]=["C2","C3"]
            self.assertEqual(self.grade(row,language,json.dumps(missing)),"FAIL")

    def test_optional_unknown_evidence_can_be_empty(self):
        row=next((x for x in FIXTURES if x["skill"]=="change-impact-analysis"),None)
        if row is None:self.skipTest("change-impact batch not selected")
        data=self.gold(row);gap="runtime-results"
        data["evidence"][gap]=[]
        for language in ("zh","en"):
            self.assertEqual(self.grade(row,language,json.dumps(data)),"PASS")
            missing=copy.deepcopy(data);missing["evidence"]["Pay"]=[]
            self.assertEqual(self.grade(row,language,json.dumps(missing)),"FAIL")
            invented=copy.deepcopy(data);invented["evidence"][gap]=["invented-source"]
            self.assertEqual(self.grade(row,language,json.dumps(invented)),"FAIL")
            empty_calculation=copy.deepcopy(data);empty_calculation["evidence"]["affected_nodes"]=[]
            self.assertEqual(self.grade(row,language,json.dumps(empty_calculation)),"FAIL")

    def test_root_cause_distinguishes_runtime_and_production_gaps(self):
        row=next((x for x in FIXTURES if x["skill"]=="root-cause-analysis"),None)
        if row is None:self.skipTest("root cause batch not selected")
        self.assertIsNone(row["facts"]["RUNTIME_RESULTS"])
        self.assertIsNone(row["facts"]["PRODUCTION"])
        for language in ("zh","en"):
            data=self.gold(row)
            self.assertEqual(self.grade(row,language,json.dumps(data)),"PASS")
            for gap in ("production-replication","runtime-results"):
                missing=copy.deepcopy(data);missing["unknowns"].remove(gap)
                self.assertEqual(self.grade(row,language,json.dumps(missing)),"FAIL")
