"""Offline regressions for JMeter JTL validation and exit propagation."""
from pathlib import Path
import os
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
CSV_SUCCESS = (
    "timeStamp,elapsed,label,responseCode,success\n"
    "1710000000000,12,GET /health,200,true\n"
)
CSV_FAILURE = (
    "timeStamp,elapsed,label,responseCode,success\n"
    "1710000000000,12,GET /health,500,false\n"
)
XML_SUCCESS = (
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<testResults version="1.2"><httpSample t="12" ts="1710000000000" '
    'lb="GET /health" rc="200" s="true"/>'
    '<sample t="4" ts="1710000000001" lb="GET /ready" rc="200" success="true"/>'
    '</testResults>\n'
)
XML_FAILURE = (
    '<testResults version="1.2"><httpSample t="12" ts="1710000000000" '
    'lb="GET /health" rc="500" s="false"/></testResults>\n'
)


XML_ASSERTION_FAILURE = (
    '<testResults version="1.2"><httpSample t="12" ts="1710000000000" '
    'lb="GET /health" rc="200" s="true">'
    '<assertionResult><failure>true</failure><error>false</error>'
    '<failureMessage>assertion did not match</failureMessage></assertionResult>'
    '</httpSample></testResults>\n'
)


def validate(language, data):
    checker = ROOT / "skills" / language / "testing-types" / "performance-test-jmeter" / "scripts" / "validate_jtl.py"
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp) / "results.jtl"
        if data is not None:
            path.write_text(data, encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(checker), str(path)],
            capture_output=True, text=True, timeout=10,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
        )


def fake_jmeter(folder):
    executable = folder / "jmeter"
    executable.write_text(
        "#!/bin/sh\n"
        "set -eu\n"
        "report=\n"
        "while [ \"$#\" -gt 0 ]; do\n"
        "  if [ \"$1\" = -l ]; then report=$2; shift 2; else shift; fi\n"
        "done\n"
        "printf '%s\\n' \"$JMETER_STATUS\" > \"$HOME/jmeter-status\"\n"
        "if [ \"$JMETER_STATUS\" -ne 0 ]; then exit \"$JMETER_STATUS\"; fi\n"
        "case \"$JTL_MODE\" in\n"
        "  missing) ;;\n"
        "  empty) : > \"$report\" ;;\n"
        "  malformed) printf 'not a JMeter result\\n' > \"$report\" ;;\n"
        "  failed) printf 'timeStamp,elapsed,label,responseCode,success\\n1710000000000,12,GET /health,500,false\\n' > \"$report\" ;;\n"
        "  valid) printf 'timeStamp,elapsed,label,responseCode,success\\n1710000000000,12,GET /health,200,true\\n' > \"$report\" ;;\n"
        "  *) exit 98 ;;\n"
        "esac\n"
        "exit 0\n"
    )
    executable.chmod(0o755)


class JMeterRunnerTests(unittest.TestCase):
    def test_validator_accepts_supported_csv_and_xml_samples(self):
        for language in ("en", "zh"):
            for content in (CSV_SUCCESS, XML_SUCCESS):
                with self.subTest(language=language, format=content[:20]):
                    result = validate(language, content)
                    self.assertEqual(result.returncode, 0, result.stderr)

    def test_validator_rejects_missing_empty_malformed_and_unsupported_results(self):
        cases = (
            None,
            "",
            "not a JMeter result\n",
            "timeStamp,elapsed,label,responseCode,success\n"
            "not-a-timestamp,12,GET /health,200,true\n",
            "timeStamp,elapsed,label,responseCode,success\n"
            "1710000000000,12,GET /health,200,unknown\n",
            "<notJtl/>",
            "<testResults version=\"1.2\"/>",
            "<testResults><httpSample t=\"12\" lb=\"GET /health\"/></testResults>",
        )
        for language in ("en", "zh"):
            for content in cases:
                with self.subTest(language=language, content=content):
                    result = validate(language, content)
                    self.assertNotEqual(result.returncode, 0)

    def test_validator_rejects_failed_samples_in_both_supported_formats(self):
        for language in ("en", "zh"):
            for content in (CSV_FAILURE, XML_FAILURE, XML_ASSERTION_FAILURE):
                with self.subTest(language=language, format=content[:20]):
                    result = validate(language, content)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("fail", result.stderr.lower())

    def test_runner_checks_jtl_after_zero_exit_and_preserves_tool_failure_code(self):
        for language in ("en", "zh"):
            package = ROOT / "skills" / language / "testing-types" / "performance-test-jmeter"
            for mode in ("missing", "empty", "malformed", "failed"):
                with self.subTest(language=language, mode=mode), tempfile.TemporaryDirectory() as temp:
                    cwd = Path(temp)
                    leaf = shutil.copytree(package, cwd / "package")
                    fake_jmeter(cwd)
                    plan = cwd / "plan.jmx"
                    plan.write_text("<jmeterTestPlan/>", encoding="utf-8")
                    env = {
                        "PATH": str(cwd) + os.pathsep + os.defpath,
                        "HOME": str(cwd),
                        "TEST_PLAN": str(plan),
                        "JMETER_STATUS": "0",
                        "JTL_MODE": mode,
                        "PYTHONDONTWRITEBYTECODE": "1",
                    }
                    result = subprocess.run(
                        ["bash", str(leaf / "scripts/run-tests.sh")],
                        cwd=cwd, env=env, capture_output=True, text=True, timeout=15,
                    )
                    self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)

            with self.subTest(language=language, mode="valid"), tempfile.TemporaryDirectory() as temp:
                cwd = Path(temp)
                leaf = shutil.copytree(package, cwd / "package")
                fake_jmeter(cwd)
                plan = cwd / "plan.jmx"
                plan.write_text("<jmeterTestPlan/>", encoding="utf-8")
                env = {
                    "PATH": str(cwd) + os.pathsep + os.defpath,
                    "HOME": str(cwd),
                    "TEST_PLAN": str(plan),
                    "JMETER_STATUS": "0",
                    "JTL_MODE": "valid",
                    "PYTHONDONTWRITEBYTECODE": "1",
                }
                result = subprocess.run(
                    ["bash", str(leaf / "scripts/run-tests.sh")],
                    cwd=cwd, env=env, capture_output=True, text=True, timeout=15,
                )
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                redirected = subprocess.run(
                    ["bash", str(leaf / "scripts/run-tests.sh")], cwd=cwd,
                    env={**env, "JMETER_REPORT_DIR": "external reports"},
                    capture_output=True, text=True, timeout=15,
                )
                self.assertEqual(redirected.returncode, 0, redirected.stderr)
                self.assertEqual(len(list((cwd / "external reports").glob("run.*/results.jtl"))), 1)
                self.assertEqual(len(list((leaf / "reports").glob("run.*"))), 1)
                default_reports = leaf / "reports"
                cache = cwd / "cache"
                default_reports.chmod(0o555)
                try:
                    if not os.access(default_reports, os.W_OK):
                        readonly = subprocess.run(
                            ["bash", str(leaf / "scripts/run-tests.sh")],
                            cwd=cwd, env={**env, "XDG_CACHE_HOME": str(cache)},
                            capture_output=True, text=True, timeout=15,
                        )
                        self.assertEqual(readonly.returncode, 0, readonly.stderr)
                        self.assertEqual(len(list(cache.glob("awesome-qa-skills/performance-test-jmeter/reports/run.*/results.jtl"))), 1)
                        self.assertEqual(len(list(default_reports.glob("run.*"))), 1)
                finally:
                    default_reports.chmod(0o755)



            with self.subTest(language=language, mode="tool failure"), tempfile.TemporaryDirectory() as temp:
                cwd = Path(temp)
                leaf = shutil.copytree(package, cwd / "package")
                fake_jmeter(cwd)
                plan = cwd / "plan.jmx"
                plan.write_text("<jmeterTestPlan/>", encoding="utf-8")
                env = {
                    "PATH": str(cwd) + os.pathsep + os.defpath,
                    "HOME": str(cwd),
                    "TEST_PLAN": str(plan),
                    "JMETER_STATUS": "23",
                    "JTL_MODE": "missing",
                    "PYTHONDONTWRITEBYTECODE": "1",
                }
                result = subprocess.run(
                    ["bash", str(leaf / "scripts/run-tests.sh")],
                    cwd=cwd, env=env, capture_output=True, text=True, timeout=15,
                )
                self.assertEqual(result.returncode, 23, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
