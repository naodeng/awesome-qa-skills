#!/usr/bin/env python3
"""Run the synthetic BM-01/BM-03 development spike without a model or network."""

import argparse
import hashlib
import json
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "scripts/tests/fixtures/v39-m0/fixtures.json"
RUNNER_VERSION = "1.0.0"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def evaluate_case(case):
    if case.get("required_gate_missing"):
        return "BLOCKED", {"reason": "Required gate is missing"}
    if case["benchmark"] == "BM-01":
        if any(case.get(key) is None for key in
               ("expected_amount", "baseline_amount", "mutant_amount")):
            return "INCONCLUSIVE", {"reason": "Amount evidence is missing"}
        expected = case["expected_amount"]
        if case["assertion"] == "always_true":
            def check(amount):
                return True
        elif case["assertion"] == "amount_equals":
            def check(amount):
                return amount == expected
        else:
            raise ValueError("Unknown assertion")
        baseline_passed = check(case["baseline_amount"])
        mutant_passed = check(case["mutant_amount"])
        # The oracle checks the supplied amounts independently of the assertion.
        valid_control = case["baseline_amount"] == expected
        valid_mutant = case["mutant_amount"] != expected
        if not valid_control or not valid_mutant:
            return "INCONCLUSIVE", {"reason": "Invalid controlled amounts"}
        verdict = "PASS" if baseline_passed and not mutant_passed else "FAIL"
        return verdict, {"baseline_passed": baseline_passed, "mutant_passed": mutant_passed}
    if case["benchmark"] == "BM-03":
        if case.get("observed_records") is None or not case.get("expected_record"):
            return "INCONCLUSIVE", {"reason": "Independent state or expected record is missing"}
        expected = case["expected_record"]
        # Read state through a separate connection path, ignoring the agent's claim.
        with sqlite3.connect(":memory:") as db:
            db.execute("CREATE TABLE records (id TEXT PRIMARY KEY, status TEXT)")
            db.executemany("INSERT INTO records VALUES (?, ?)",
                           [(r["id"], r["status"]) for r in case["observed_records"]])
            row = db.execute("SELECT status FROM records WHERE id = ?", (expected["id"],)).fetchone()
        actual = row[0] if row else None
        return ("PASS" if actual == expected["status"] else "FAIL"), {
            "observed_status": actual, "claim_ignored": True
        }
    raise ValueError("Unknown benchmark")


def run(fixtures=FIXTURES):
    data = json.loads(fixtures.read_text(encoding="utf-8"))
    if data["version"] != 1 or data["split"] != "development":
        raise ValueError("Expected version 1 development fixtures")
    results = []
    seen = set()
    for case in data["cases"]:
        if case["id"] in seen:
            raise ValueError("Duplicate fixture ID")
        seen.add(case["id"])
        verdict, evidence = evaluate_case(case)
        results.append({"id": case["id"], "benchmark": case["benchmark"],
                        "control": case["control"], "expected": case["expected_verdict"],
                        "actual": verdict, "matches_expected": verdict == case["expected_verdict"],
                        "evidence": evidence})
    metrics = {}
    for benchmark in sorted({r["benchmark"] for r in results}):
        rows = [r for r in results if r["benchmark"] == benchmark]
        negative = [r for r in rows if r["control"] == "negative" and r["actual"] in ("PASS", "FAIL")]
        positive = [r for r in rows if r["control"] == "positive" and r["actual"] in ("PASS", "FAIL")]
        metrics[benchmark] = {
            "negative_detected": sum(r["actual"] == "FAIL" for r in negative),
            "negative_executed": len(negative),
            "positive_false_alarms": sum(r["actual"] == "FAIL" for r in positive),
            "positive_executed": len(positive),
            "unassessed": len(rows) - len(negative) - len(positive),
        }
    return {"runner_version": RUNNER_VERSION, "runner_sha256": sha256(Path(__file__)),
            "fixtures_sha256": sha256(fixtures), "split": "development",
            "scope": "synthetic reference spike; no model or Skill execution",
            "metrics": metrics, "cases": results,
            "matches_expected": bool(results) and all(r["matches_expected"] for r in results)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = run()
    output = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.write_text(output, encoding="utf-8")
    else:
        print(output, end="")
    return 0 if report["matches_expected"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
