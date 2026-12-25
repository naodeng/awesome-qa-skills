from pathlib import Path
import json
import subprocess
from threading import Barrier, Lock
import time
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from scripts import run_skillevaluator as runner


EN = "skills/en/testing-types/functional-testing"
ZH = "skills/zh/testing-types/functional-testing"


class SkillEvaluatorTest(unittest.TestCase):
    def setUp(self):
        self.temp = TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        for skill in (EN, ZH):
            (self.root / skill).mkdir(parents=True)
            (self.root / skill / "SKILL.md").write_text("sample", encoding="utf-8")

    def report_process(self, passed=True, code=0, status="passed", write=True):
        def run(command, **kwargs):
            # 模拟上游报告以验证退出码与原始证据的交叉检查。
            if write:
                destination = Path(command[-1])
                data = {"version": runner.VERSION, "overall_passed": passed,
                        "results": [{"status": status, "quality": {"overall_score": 78, "grade": "C"}}]}
                (destination / "skillevaluator-quality.json").write_text(json.dumps(data), encoding="utf-8")
            return subprocess.CompletedProcess(command, code)
        return run

    def test_discovery_keeps_language_identity_and_excludes_other_trees(self):
        extra = self.root / "evidence/skills/en/testing-types/sample"
        extra.mkdir(parents=True)
        (extra / "SKILL.md").touch()
        self.assertEqual(runner.discover(self.root), [EN, ZH])

    def test_changed_path_selects_only_its_package(self):
        changed = subprocess.CompletedProcess([], 0, stdout=(ZH + "/prompts/sample.md\0").encode())
        with patch.object(runner.subprocess, "run", return_value=changed):
            self.assertEqual(runner.select(self.root, [], "base"), [ZH])

    def test_shared_runner_change_selects_all_packages(self):
        changed = subprocess.CompletedProcess([], 0, stdout=b"scripts/run_skillevaluator.py\0")
        with patch.object(runner.subprocess, "run", return_value=changed):
            self.assertEqual(runner.select(self.root, [], "base"), [EN, ZH])

    def test_removed_or_unrelated_paths_do_not_select_surviving_packages(self):
        changed = subprocess.CompletedProcess([], 0, stdout=b"README.md\0skills/en/testing-types/removed/SKILL.md\0")
        with patch.object(runner.subprocess, "run", return_value=changed):
            self.assertEqual(runner.select(self.root, [], "base"), [])

    def test_explicit_non_package_path_is_rejected(self):
        with self.assertRaises(ValueError):
            runner.select(self.root, ["skills/en"], None)

    def test_native_report_and_exit_code_must_agree(self):
        for passed, code, native, expected in (
            (True, 0, "passed", "PASS"), (False, 1, "failed", "FAIL"),
            (True, 1, "passed", "BLOCKED"), (False, 0, "failed", "BLOCKED"),
            (False, 1, "incomplete", "BLOCKED"),
        ):
            with self.subTest(expected=expected, native=native, code=code), TemporaryDirectory() as output:
                with patch.object(runner.subprocess, "run", side_effect=self.report_process(passed, code, native)):
                    row = runner.run_quality(self.root, EN, Path(output), 70)
                self.assertEqual(row["status"], expected)

    def test_concurrent_workers_overlap_and_summary_keeps_selection_order(self):
        output = self.root / "parallel"
        barrier = Barrier(2)
        lock = Lock()
        active = 0
        peak_active = 0

        def run(root, skill, destination, min_score):
            nonlocal active, peak_active
            with lock:
                active += 1
                peak_active = max(peak_active, active)
            barrier.wait(timeout=2)
            time.sleep(0.01)
            with lock:
                active -= 1
            return {"skill": skill, "status": "PASS", "score": 80, "grade": "B", "report": None}

        with patch.object(runner, "ROOT", self.root), patch.object(runner, "version", return_value=runner.VERSION), \
                patch.object(runner, "select", return_value=[ZH, EN]), patch.object(runner, "run_quality", side_effect=run):
            self.assertEqual(runner.main(["--base", "base", "--workers", "2", "--output-dir", str(output)]), 0)
        summary = json.loads((output / "summary.json").read_text())
        self.assertEqual(peak_active, 2)
        self.assertEqual([row["skill"] for row in summary["results"]], [ZH, EN])
        self.assertEqual(summary["workers"], 2)

    def test_worker_limit_is_validated(self):
        with self.assertRaises(SystemExit):
            runner.main(["--workers", "0"])
        with self.assertRaises(SystemExit):
            runner.main(["--workers", str(runner.MAX_WORKERS + 1)])

    def test_missing_report_and_timeout_block(self):
        for effect in (self.report_process(write=False), subprocess.TimeoutExpired("scan", 120)):
            with TemporaryDirectory() as output, patch.object(runner.subprocess, "run", side_effect=effect):
                self.assertEqual(runner.run_quality(self.root, EN, Path(output), 70)["status"], "BLOCKED")

    def test_advisory_keeps_failed_status_but_does_not_hide_blocked_execution(self):
        for row_status, expected in (("FAIL", 0), ("BLOCKED", 2)):
            output = self.root / row_status
            row = {"skill": EN, "status": row_status, "score": None, "grade": None}
            with patch.object(runner, "ROOT", self.root), patch.object(runner, "version", return_value=runner.VERSION), \
                    patch.object(runner, "run_quality", return_value=row):
                code = runner.main(["--skill", EN, "--advisory", "--output-dir", str(output)])
            self.assertEqual(code, expected)
            self.assertEqual(json.loads((output / "summary.json").read_text())["status"], row_status)

    def test_missing_dependency_is_blocked_and_recorded(self):
        output = self.root / "missing"
        with patch.object(runner, "ROOT", self.root), patch.object(runner, "version", side_effect=runner.PackageNotFoundError("skillevaluator")):
            self.assertEqual(runner.main(["--all", "--output-dir", str(output)]), 2)
        self.assertEqual(json.loads((output / "summary.json").read_text())["status"], "BLOCKED")

    def test_empty_diff_is_skipped_without_requiring_evaluator(self):
        output = self.root / "empty"
        with patch.object(runner, "ROOT", self.root), patch.object(runner, "select", return_value=[]), \
                patch.object(runner, "version", side_effect=AssertionError("should not load evaluator")):
            self.assertEqual(runner.main(["--base", "base", "--output-dir", str(output)]), 0)
        self.assertEqual(json.loads((output / "summary.json").read_text())["status"], "SKIPPED")

    def test_existing_report_directory_is_not_reused(self):
        output = self.root / "old"
        output.mkdir()
        (output / "summary.json").write_text("old evidence")
        with patch.object(runner, "ROOT", self.root), self.assertRaises(SystemExit):
            runner.main(["--all", "--output-dir", str(output)])
        self.assertEqual((output / "summary.json").read_text(), "old evidence")


if __name__ == "__main__":
    unittest.main()
