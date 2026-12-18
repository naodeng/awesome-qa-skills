"""四个测试设计 Skill 的双语交付与批量转换回归。"""
import csv
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[2]
NAMES = ("requirements-analysis", "functional-testing", "test-case-writing", "test-case-reviewer")
PACKAGES = [ROOT / "skills" / lang / "testing-types" / name
            for lang in ("zh", "en") for name in NAMES]


class DesignPackages(unittest.TestCase):
    def test_record_templates_and_batch_export(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "records.json"
            for package in PACKAGES:
                with self.subTest(package=package):
                    folder = package / "output-templates"
                    record, = json.loads((folder / "template-json.json").read_text())
                    self.assertTrue({"id", "Trace"} <= record.keys())
                    rows = [dict(record, id=str(i), Trace=["R1", "含逗号,换行\n制表\t"]) for i in range(201)]
                    rows[-1]["extra"] = "late\tfield\nvalue"
                    source.write_text(json.dumps(rows))
                    for fmt, suffix, sep in (("csv", "csv", ","), ("excel", "tsv", "\t")):
                        template = folder / f"template-{fmt}.{suffix}"
                        self.assertEqual(template.read_text().strip().split(sep), list(record))
                        output = Path(tmp) / ("out." + suffix)
                        command = [sys.executable, "-B", str(package / "scripts/convert_formats.py"),
                                   str(source), "--to", fmt, "--output", str(output)]
                        for mode in ([], ["--records"]):
                            subprocess.run(command + mode, check=True, capture_output=True)
                            with output.open(newline="") as stream:
                                result = list(csv.DictReader(stream, delimiter=sep))
                            self.assertEqual(len(result), 201)
                            if mode:
                                self.assertEqual([r["id"] for r in result], [str(i) for i in range(201)])
                                self.assertEqual(result[-1]["extra"], rows[-1]["extra"])
                                self.assertEqual(json.loads(result[-1]["Trace"]), rows[-1]["Trace"])
                            else:
                                self.assertEqual(json.loads(result[-1]["value" if fmt == "csv" else "Value"].strip()), rows[-1])

                    source.write_text("[]")
                    subprocess.run(command + ["--records"], check=True, capture_output=True)
                    self.assertEqual(output.read_text().splitlines(), ["\t".join(record)])

    def test_payment_decisions_require_observed_facts(self):
        table = """ID | DECISION | Evidence
F1 | FAIL | order=PENDING,credits=0
F2 | PASS | order=PAID,credits=1
F3 | FAIL | credits=2"""
        for package in PACKAGES:
            if package.name != "functional-testing":
                continue
            grade = runpy.run_path(str(package / "evals/graders/review-repair-regression.py"))["grade"]
            grade(table, 0)
            for incorrect in ("x", "credits=1"):
                with self.assertRaises(ValueError):
                    grade(table.replace("credits=2", incorrect), 0)


            with self.assertRaises(ValueError):
                grade(table + "\n\nF1 | PASS | x", 0)

    def test_merge_keeps_exact_candidate_membership_and_risks(self):
        for package in PACKAGES:
            if package.name != "test-case-writing":
                continue
            root = package / "evals"
            case = yaml.safe_load((root / "cases/review-role-merge-split-trace.yaml").read_text())
            candidates = json.loads(case["context"]["files"]["candidates.json"])
            grade = runpy.run_path(str(root / "graders/review-role-merge-split-trace.py"))["grade"]
            rows = []
            for group in (candidates[:4], candidates[4:]):
                rows.append(dict(group[0], candidate_ids=[c["id"] for c in group],
                                 source_role=[c["source_role"] for c in group],
                                 risk_tags=[tag for c in group for tag in c["risk_tags"]],
                                 sources=[dict(source_id=c["source_id"], version=c.get("version") or "unknown")
                                          for c in group], steps=["submit qty1", "read qty"]))
            grade({"cases": rows})
            for index, patch in [(0, {"candidate_ids": ["C1", "C2", "C3", "C4", "C1"]}),
                                 (1, {"risk_tags": []}), (1, {"id": ""})]:
                broken = rows.copy()
                broken[index] = dict(rows[index], **patch)
                with self.subTest(lang=package.parts[-3], patch=patch), self.assertRaises(ValueError):
                    grade({"cases": broken})

    def test_r7_export_requires_exact_input_mapping(self):
        for package in PACKAGES:
            if package.name != "test-case-writing":
                continue
            grade = runpy.run_path(str(package / "evals/graders/design-export.py"))["grade"]
            rows = [dict(id="TC-" + value, title="Submit " + value, priority="P1",
                         preconditions="none", data=value, expected=result, steps=["submit " + value],
                         Trace=["R7"], source_role=["direct_input"], executionStatus="NOT_RUN")
                    for value, result in (("A", "OK"), ("B", "INVALID"))]
            grade(json.dumps(rows[::-1]), 0)
            for patch in ({"expected": "OK"}, {"Trace": []}, {"id": "TC-A"}, {"steps": []},
                          {"source_role": ["qa"]}, {"executionStatus": "PASS"}):
                with self.subTest(patch=patch), self.assertRaises(ValueError):
                    grade(json.dumps([rows[0], dict(rows[1], **patch)]), 0)
            with self.assertRaises(ValueError):
                grade(json.dumps(rows).replace('"expected": "OK"', '"expected":"INVALID","expected":"OK"'), 0)

    def test_handoff_preserves_trace_and_business_result(self):
        for lang in ("zh", "en"):
            records = []
            for name in NAMES:
                package = ROOT / "skills" / lang / "testing-types" / name
                example, = json.loads((package / "examples/handoff.json").read_text())
                template, = json.loads((package / "output-templates/template-json.json").read_text())
                self.assertEqual(list(example), list(template))
                records.append(example)
            rule, scenario, case, finding = records
            point, = rule["testPoints"]
            self.assertEqual(scenario["Trace"], [rule["id"], point["id"]])
            self.assertEqual(case["Trace"], scenario["Trace"] + [scenario["id"]])
            self.assertEqual(finding["Trace"], case["Trace"])
            self.assertEqual(finding["caseId"], case["id"])
            self.assertEqual([point["data"], scenario["data"], case["data"]], [11] * 3)
            for record in (point, scenario, case):
                self.assertEqual(record["expected"], finding["correction"])
            self.assertEqual(scenario["executionStatus"], "NOT_RUN")
            self.assertEqual(case["executionStatus"], "NOT_RUN")
