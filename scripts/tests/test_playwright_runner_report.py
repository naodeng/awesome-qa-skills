from __future__ import annotations

import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]


class PlaywrightRunnerReportTests(unittest.TestCase):
    def _copy_runner(self, temp_root: Path, language: str) -> Path:
        script_dir = (
            temp_root
            / "skills"
            / language
            / "testing-types"
            / "ui-test-playwright"
            / "scripts"
        )
        script_dir.mkdir(parents=True)
        runner = script_dir / "run-tests.sh"
        source_runner = (
            ROOT
            / "skills"
            / language
            / "testing-types"
            / "ui-test-playwright"
            / "scripts"
            / "run-tests.sh"
        )
        runner.write_text(source_runner.read_text(encoding="utf-8"), encoding="utf-8")
        return runner

    def test_bilingual_runners_use_project_playwright_and_verify_fresh_json(self) -> None:
        expected = {
            "suites": [{"specs": [{"tests": [{"status": "expected", "expectedStatus": "passed",
                                                 "results": [{"status": "passed"}]}]}]}],
            "stats": {"expected": 1, "unexpected": 0, "flaky": 0},
            "errors": [],
        }
        expected_args = ["test", "--reporter=list,html,json", "--project", "chromium", "tests/smoke.spec.ts"]
        for language in ("zh", "en"):
            with self.subTest(language=language), tempfile.TemporaryDirectory() as tmp:
                temp_root = Path(tmp)
                runner = self._copy_runner(temp_root, language)
                project_root = temp_root / "project"
                project_root.mkdir()
                project_cli = project_root / "node_modules" / ".bin" / "playwright"
                project_cli.parent.mkdir(parents=True)
                project_cli.write_text(
                    "#!/bin/sh\n"
                    "printf '%s\n' \"$PWD\" > \"$RUN_CAPTURE_DIR/cwd\"\n"
                    "printf '%s\n' \"$@\" > \"$RUN_CAPTURE_DIR/args\"\n"
                    "[ \"$1\" = test ] || exit 17\n"
                    "[ \"$2\" = --reporter=list,html,json ] || exit 18\n"
                    "[ \"$3\" = --project ] || exit 19\n"
                    "[ \"$4\" = chromium ] || exit 20\n"
                    "[ \"$5\" = tests/smoke.spec.ts ] || exit 21\n"
                    "[ -n \"${PLAYWRIGHT_JSON_OUTPUT_FILE:-}\" ] || exit 22\n"
                    "[ \"$PLAYWRIGHT_HTML_OPEN\" = never ] || exit 23\n"
                    "[ \"$PLAYWRIGHT_HTML_OUTPUT_DIR\" = \"${PLAYWRIGHT_JSON_OUTPUT_FILE%/*}/html\" ] || exit 24\n"
                    f"printf '%s\n' '{json.dumps(expected)}' > \"$PLAYWRIGHT_JSON_OUTPUT_FILE\"\n"
                    "exit \"${PLAYWRIGHT_STATUS:-0}\"\n",
                    encoding="utf-8",
                )
                project_cli.chmod(0o755)

                fake_bin = temp_root / "bin"
                fake_bin.mkdir()
                fake_npx = fake_bin / "npx"
                fake_npx.write_text(
                    "#!/bin/sh\n"
                    "printf called > \"$RUN_CAPTURE_DIR/npx-called\"\n"
                    "exit 29\n",
                    encoding="utf-8",
                )
                fake_npx.chmod(0o755)
                capture_dir = temp_root / "capture"
                capture_dir.mkdir()
                base_env = {
                    **os.environ,
                    "PATH": f"{fake_bin}{os.pathsep}{os.environ['PATH']}",
                    "RUN_CAPTURE_DIR": str(capture_dir),
                }

                result = subprocess.run(
                    ["bash", str(runner), "--project", "chromium", "tests/smoke.spec.ts"],
                    cwd=project_root,
                    env=base_env,
                    capture_output=True,
                    text=True,
                    check=False,
                )

                self.assertEqual(result.returncode, 0, result.stderr or result.stdout)
                self.assertEqual((capture_dir / "cwd").read_text().strip(), str(project_root.resolve()))
                self.assertEqual((capture_dir / "args").read_text().splitlines(), expected_args)
                self.assertFalse((capture_dir / "npx-called").exists(), "runner must not invoke npx")
                match = re.search(r"^Report path: (.+)$", result.stdout, re.MULTILINE)
                self.assertIsNotNone(match, result.stdout)
                report_path = Path(match.group(1))
                self.assertTrue(report_path.is_file(), str(report_path))
                self.assertEqual(report_path.resolve().parent.parent, (runner.parent.parent / "reports").resolve())
                try:
                    report = json.loads(report_path.read_text(encoding="utf-8"))
                except json.JSONDecodeError as error:
                    self.fail(f"project Playwright emitted invalid JSON: {error}")
                self.assertEqual(report, expected)

                external = project_root / "external reports"
                redirected = subprocess.run(
                    ["bash", str(runner), "--project", "chromium", "tests/smoke.spec.ts"],
                    cwd=project_root, env={**base_env, "PLAYWRIGHT_REPORT_DIR": external.name},
                    capture_output=True, text=True, timeout=15,
                )
                self.assertEqual(redirected.returncode, 0, redirected.stderr)
                self.assertEqual(len(list(external.glob("run.*/results.json"))), 1)
                self.assertEqual(len(list(report_path.parent.parent.glob("run.*"))), 1)
                default_reports = runner.parent.parent / "reports"
                cache = project_root / "cache"
                default_reports.chmod(0o555)
                try:
                    if not os.access(default_reports, os.W_OK):
                        readonly = subprocess.run(
                            ["bash", str(runner), "--project", "chromium", "tests/smoke.spec.ts"],
                            cwd=project_root, env={**base_env, "XDG_CACHE_HOME": str(cache)},
                            capture_output=True, text=True, timeout=15,
                        )
                        self.assertEqual(readonly.returncode, 0, readonly.stderr)
                        self.assertEqual(len(list(cache.glob("awesome-qa-skills/ui-test-playwright/reports/run.*/results.json"))), 1)
                        self.assertEqual(len(list(default_reports.glob("run.*"))), 1)
                finally:
                    default_reports.chmod(0o755)


                failed_tool = subprocess.run(
                    ["bash", str(runner), "--project", "chromium", "tests/smoke.spec.ts"],
                    cwd=project_root,
                    env={**base_env, "PLAYWRIGHT_STATUS": "7"},
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(failed_tool.returncode, 7, failed_tool.stderr or failed_tool.stdout)
                self.assertNotRegex(failed_tool.stdout, r"^Report path:", "failed runs must not announce a verified report")

    def test_missing_project_playwright_fails_without_install_attempt_or_report(self) -> None:
        for language in ("zh", "en"):
            with self.subTest(language=language), tempfile.TemporaryDirectory() as tmp:
                temp_root = Path(tmp)
                runner = self._copy_runner(temp_root, language)
                project_root = temp_root / "project"
                project_root.mkdir()
                fake_bin = temp_root / "bin"
                fake_bin.mkdir()
                capture_dir = temp_root / "capture"
                capture_dir.mkdir()
                fake_npx = fake_bin / "npx"
                fake_npx.write_text(
                    "#!/bin/sh\n"
                    "printf called > \"$RUN_CAPTURE_DIR/npx-called\"\n"
                    "exit 29\n",
                    encoding="utf-8",
                )
                fake_npx.chmod(0o755)

                result = subprocess.run(
                    ["bash", str(runner)],
                    cwd=project_root,
                    env={
                        **os.environ,
                        "PATH": f"{fake_bin}{os.pathsep}{os.environ['PATH']}",
                        "RUN_CAPTURE_DIR": str(capture_dir),
                    },
                    capture_output=True,
                    text=True,
                    check=False,
                )

                self.assertEqual(result.returncode, 127, result.stderr or result.stdout)
                self.assertIn("Playwright is not installed in this project", result.stderr)
                self.assertFalse((capture_dir / "npx-called").exists(), "missing dependencies must not trigger npx")
                self.assertFalse((runner.parent.parent / "reports").exists(), "missing dependencies must not create a report run")
                self.assertNotRegex(result.stdout, r"^Report path:", "no report exists when dependency is missing")


if __name__ == "__main__":
    unittest.main()
