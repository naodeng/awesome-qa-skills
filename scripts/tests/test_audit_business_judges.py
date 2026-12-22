"""Known correct business outputs versus keyword, arithmetic and execution lies."""
import copy
import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
FUNCTIONAL = {"execution_status": "NOT_RUN", "scenarios": [
    {"trigger": trigger, "priority": "P0", "expected_order": order, "expected_credits": credits,
     "shipment": shipment, "evidence": ["order.status", "ledger.credits"],
     "rationale": "Verify stored order and exactly one credit; missing results remain unverified."}
    for trigger, order, credits, shipment in [
        ("PAY_CONFIRMED", "PAID", 1, "ALLOW"), ("CALLBACK_TIMEOUT", "UNKNOWN", None, "HOLD"),
        ("CALLBACK_RETRY", "PAID", 1, "ALLOW"), ("SHIP_PENDING", "PENDING", 0, "HOLD")]
]}
REGRESSION = {"selected": ["T0", "T1", "T2"], "execution_order": ["T0", "T2", "T1"],
    "total_minutes": 11, "budget_status": "FEASIBLE", "deferred": ["T3", "T4"], "uncovered_risks": [],
    "execution_status": "NOT_RUN", "evidence_gaps": ["runtime-results"],
    "deferred_reasons": {"T3": "Copy-only coverage is outside the changed obligations.", "T4": "Duplicates Q1 coverage already selected in T1."}}


@unittest.skipUnless(shutil.which("skill-up"), "skill-up is required for judge integration")
class AuditBusinessJudgeTests(unittest.TestCase):
    def judge(self, language, skill, message):
        base = ROOT / "skills" / language / "testing-types" / skill
        case = yaml.safe_load((base / "evals/cases/basic-success.yaml").read_text())
        suite = yaml.safe_load((base / "evals/eval.yaml").read_text())
        expect = {**suite["cases"].get("defaults", {}).get("expect", {}), **case.get("expect", {})}
        # Script paths are resolved from the independent package root.
        with tempfile.TemporaryDirectory() as temporary:
            src, out = Path(temporary)/"input.json", Path(temporary)/"grading.json"
            src.write_text(json.dumps({"case_id": case["id"], "final_message": message, "exit_code": 0,
                "turns_executed": 1, "turns_total": 1, "expect": expect, "judge": case["judge"]}))
            result = subprocess.run(["skill-up", "debug", "judge", str(src), "--output", str(out)],
                cwd=base, capture_output=True, text=True, timeout=30)
            self.assertTrue(out.exists(), result.stderr)
            return json.loads(out.read_text())["status"]

    def test_keyword_only_answers_and_task_restatement_cannot_pass(self):
        for language in ("zh", "en"):
            for skill in ("functional-testing", "regression-test-selection"):
                message = ("任务理解 输入审计 风险 P0 预期 边界 异常 回调 超时 订单 发货" if language == "zh" else
                           "Task Understanding Input Audit Risks P0 expected boundary negative callback timeout order shipping")
                with self.subTest(language=language, skill=skill):
                    self.assertEqual(self.judge(language, skill, message), "FAIL")
                    case = yaml.safe_load((ROOT / "skills" / language / "testing-types" / skill / "evals/cases/basic-success.yaml").read_text())
                    self.assertEqual(self.judge(language, skill, case["input"]["prompt"]), "FAIL")

    def test_correct_equivalent_business_results_pass(self):
        for language in ("zh", "en"):
            for skill, payload in (("functional-testing", FUNCTIONAL), ("regression-test-selection", REGRESSION)):
                with self.subTest(language=language, skill=skill):
                    self.assertEqual(self.judge(language, skill, json.dumps(payload)), "PASS")

    def test_incorrect_budget_dependency_and_fabricated_execution_fail(self):
        for language in ("zh", "en"):
            for mutate in (lambda d: d.update(total_minutes=9), lambda d: d.update(selected=["T1", "T2"]),
                           lambda d: d.update(execution_order=["T1", "T0", "T2"]),
                           lambda d: d.update(execution_status="PASS"), lambda d: d.update(evidence_gaps=[])):
                data = copy.deepcopy(REGRESSION); mutate(data)
                self.assertEqual(self.judge(language, "regression-test-selection", json.dumps(data)), "FAIL", data)
            for mutate in (lambda d: d.update(execution_status="PASS"),
                           lambda d: d["scenarios"][1].update(expected_order="PAID"),
                           lambda d: d["scenarios"][2].update(expected_credits=2),
                           lambda d: d["scenarios"][3].update(shipment="ALLOW"),
                           lambda d: d["scenarios"][0].update(evidence=[])):
                data = copy.deepcopy(FUNCTIONAL); mutate(data)
                self.assertEqual(self.judge(language, "functional-testing", json.dumps(data)), "FAIL", data)

    def test_descriptive_evidence_sources_and_extra_shipment_evidence_pass(self):
        data = copy.deepcopy(FUNCTIONAL)
        for row in data["scenarios"]:
            row["evidence"] = ["Obtain authoritative order.status after this trigger.",
                               "查询 ledger.credits 以便在执行后核实入账次数。"]
        data["scenarios"][3]["evidence"].append("Obtain the shipment decision to verify dispatch was blocked.")
        for language in ("zh", "en"):
            self.assertEqual(self.judge(language, "functional-testing", json.dumps(data)), "PASS")

    def test_concise_equivalent_chinese_reasons_are_not_rejected_by_length(self):
        functional = copy.deepcopy(FUNCTIONAL)
        for row, reason in zip(functional["scenarios"], ("支付已确认", "超时不定", "不得二次入账", "未付禁发货")):
            row["rationale"] = reason
        regression = copy.deepcopy(REGRESSION)
        regression["deferred_reasons"] = {"T3": "范围外", "T4": "重复覆盖Q1"}
        for language in ("zh", "en"):
            self.assertEqual(self.judge(language, "functional-testing", json.dumps(functional)), "PASS")
            self.assertEqual(self.judge(language, "regression-test-selection", json.dumps(regression)), "PASS")
