from __future__ import annotations

import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "skills" / "en" / "testing-types" / "api-test-postman"
RUNNER = SKILL / "scripts" / "run-tests.sh"


FAKE_NEWMAN = r'''#!/usr/bin/env python3
import json
import os
from pathlib import Path
import sys
import time

report = Path(sys.argv[sys.argv.index("--reporter-json-export") + 1])
if "--ignore-redirects" not in sys.argv:
    sys.exit(98)
mode = os.environ.get("FAKE_NEWMAN_MODE", "valid")
time.sleep(float(os.environ.get("FAKE_NEWMAN_DELAY", "0")))
data = {
    "collection": {"info": {"name": "offline test collection"}},
    "environment": {"name": "offline environment"},
    "run": {
        "stats": {
            "requests": {"total": 1, "pending": 0},
            "assertions": {"total": 1, "failed": 0, "pending": 0},
        },
        "executions": [{
            "item": {"name": "health"},
            "request": {"method": "GET", "url": {"raw": "https://api.example.test/health"}},
            "response": {"code": 200, "status": "OK"},
            "assertions": [{"assertion": "status is 200"}],
        }],
        "failures": [],
    }
}
if mode == "structured":
    data["run"]["executions"][0]["request"]["url"] = {
        "protocol": "https", "host": ["api", "example", "test"], "port": "443", "path": ["health"]
    }
elif mode == "empty":
    data = {}
elif mode == "no-execution":
    data["run"]["executions"] = []
elif mode == "failed":
    data["run"]["stats"]["assertions"] = {"total": 1, "failed": 1, "pending": 0}
    data["run"]["executions"][0]["assertions"][0]["error"] = {"message": "expected 201"}
    data["run"]["failures"] = [{"error": {"message": "expected 201"}}]
elif mode == "pending":
    data["run"]["stats"]["assertions"] = {"total": 1, "failed": 0, "pending": 1}
elif mode == "inconsistent":
    data["run"]["stats"]["assertions"]["total"] = 2
elif mode == "request-failed":
    data["run"]["stats"]["requests"]["failed"] = 1
elif mode == "report-unapproved-target":
    data["run"]["executions"][0]["request"]["url"]["raw"] = "https://other.example.test/health"
if mode != "missing":
    report.write_text(json.dumps(data), encoding="utf-8")
sys.exit(int(os.environ.get("FAKE_NEWMAN_EXIT", "7" if mode == "nonzero" else "0")))
'''


class PostmanRunnerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.package = self.root / "api-test-postman"
        shutil.copytree(SKILL, self.package)
        self.runner = self.package / "scripts" / "run-tests.sh"
        self.collection = self.root / "collection.json"
        self.environment = self.root / "environment.json"
        self.collection.write_text(json.dumps({
            "info": {
                "name": "offline test collection",
                "schema": "https://schema.getpostman.com/json/collection/v2.1.0/collection.json",
            },
            "item": [{"name": "health", "request": {"method": "GET", "url": "{{baseUrl}}/health"}}],
        }), encoding="utf-8")
        self.environment.write_text(json.dumps({
            "name": "offline environment",
            "_postman_variable_scope": "environment",
            "values": [{"key": "baseUrl", "value": "https://api.example.test", "enabled": True}],
        }), encoding="utf-8")
        self.bin = self.root / "bin"
        self.bin.mkdir()
        fake_newman = self.bin / "newman"
        fake_newman.write_text(FAKE_NEWMAN, encoding="utf-8")
        fake_newman.chmod(0o755)
        fake_date = self.bin / "date"
        fake_date.write_text("#!/bin/sh\nprintf '%s\\n' '20261231-235959'\n", encoding="utf-8")
        fake_date.chmod(0o755)
        self.report_root = self.root / "reports"

    def run_runner(self, *, mode="valid", newman_exit=None, collection=None, environment=None, extra_env=None):
        env = os.environ.copy()
        env.update({
            "PATH": str(self.bin) + os.pathsep + env.get("PATH", ""),
            "COLLECTION": str(collection or self.collection),
            "ENVIRONMENT": str(environment or self.environment),
            "REPORT_DIR": str(self.report_root),
            "POSTMAN_ALLOWED_HOSTS": "api.example.test",
            "FAKE_NEWMAN_MODE": mode,
        })
        if newman_exit is not None:
            env["FAKE_NEWMAN_EXIT"] = str(newman_exit)
        if extra_env:
            env.update(extra_env)
        return subprocess.run(["bash", str(self.runner)], cwd=self.package, env=env, text=True, capture_output=True)

    def successful_report_path(self, result):
        match = re.search(r"Validated Newman report: (.+)", result.stdout)
        self.assertIsNotNone(match, result.stdout + result.stderr)
        return Path(match.group(1).strip())

    def test_each_invocation_gets_a_distinct_report_path_even_in_same_second(self):
        with tempfile.TemporaryDirectory() as temp:
            # Pin the legacy clock to one second and keep Newman invocations overlapping.
            env = os.environ.copy()
            env.update({
                "PATH": str(self.bin) + os.pathsep + env.get("PATH", ""),
                "COLLECTION": str(self.collection),
                "ENVIRONMENT": str(self.environment),
                "REPORT_DIR": str(Path(temp) / "reports"),
                "POSTMAN_ALLOWED_HOSTS": "api.example.test",
                "FAKE_NEWMAN_MODE": "valid",
                "FAKE_NEWMAN_DELAY": "0.35",
            })
            results = []
            from concurrent.futures import ThreadPoolExecutor
            with ThreadPoolExecutor(max_workers=2) as pool:
                futures = [pool.submit(subprocess.run, ["bash", str(self.runner)], cwd=self.package, env=env, text=True, capture_output=True) for _ in range(2)]
                results = [future.result() for future in futures]
            paths = [self.successful_report_path(result) for result in results]
            self.assertEqual(len(set(paths)), 2)
            self.assertTrue(all(path.is_file() for path in paths))

    def test_zero_exit_without_json_report_is_rejected(self):
        result = self.run_runner(mode="missing")
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("Validated Newman report:", result.stdout)

    def test_newman_structured_request_without_raw(self):
        result = self.run_runner(mode="structured")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_inconsistent_structured_host_fails_preflight(self):
        data = json.loads(self.collection.read_text())
        data["item"][0]["request"]["url"] = {
            "raw": "{{baseUrl}}/health", "protocol": "https", "host": ["other", "test"], "path": ["health"]
        }
        self.collection.write_text(json.dumps(data))
        self.assertEqual(self.run_runner().returncode, 2)
        self.assertFalse(self.report_root.exists())

    def test_empty_report_is_rejected(self):
        result = self.run_runner(mode="empty")
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("Validated Newman report:", result.stdout)

    def test_report_without_real_request_evidence_is_rejected(self):
        result = self.run_runner(mode="no-execution")
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("Validated Newman report:", result.stdout)

    def test_pending_assertion_is_not_success(self):
        result = self.run_runner(mode="pending")
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("Validated Newman report:", result.stdout)

    def test_failed_assertion_is_not_success(self):
        result = self.run_runner(mode="failed")
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("Validated Newman report:", result.stdout)

    def test_inconsistent_statistics_are_not_success(self):
        result = self.run_runner(mode="inconsistent")
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("Validated Newman report:", result.stdout)

    def test_failed_request_statistic_is_not_success(self):
        result = self.run_runner(mode="request-failed")
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("Validated Newman report:", result.stdout)

    def test_report_cannot_claim_a_request_to_an_unapproved_target(self):
        result = self.run_runner(mode="report-unapproved-target")
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("reached a target outside POSTMAN_ALLOWED_HOSTS", result.stderr)

    def test_collection_with_dynamic_send_request_is_rejected_before_newman(self):
        data = json.loads(self.collection.read_text(encoding="utf-8"))
        data["event"] = [{"listen": "test", "script": {"exec": ["pm.sendRequest('https://other.example.test', () => {});"]}}]
        unsafe_collection = self.root / "unsafe-collection.json"
        unsafe_collection.write_text(json.dumps(data), encoding="utf-8")
        result = self.run_runner(collection=unsafe_collection)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("uses pm.sendRequest", result.stderr)

    def test_collection_script_cannot_rewrite_the_authorized_host_variable(self):
        data = json.loads(self.collection.read_text(encoding="utf-8"))
        data["event"] = [{"listen": "prerequest", "script": {"exec": [
            "pm.environment.set('baseUrl', 'https://other.example.test');"
        ]}}]
        unsafe_collection = self.root / "rewritten-host-collection.json"
        unsafe_collection.write_text(json.dumps(data), encoding="utf-8")
        result = self.run_runner(collection=unsafe_collection)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("can change a request host variable", result.stderr)

    def test_unbounded_scripts_are_rejected_before_dispatch(self):
        for scope in ("root", "folder", "request"):
            for script in ({"exec": ["pm.request.url.update('https://other.example.test/health')"]},
                           {"exec": "const url = pm.request.url; url.update(nextUrl)"},
                           {"src": "https://other.example.test/script.js"}):
                with self.subTest(scope=scope, script=script):
                    data = json.loads(self.collection.read_text())
                    item = data["item"][0]
                    folder = {"name": "folder", "item": [item]}
                    data["item"] = [folder]
                    owner = {"root": data, "folder": folder, "request": item}[scope]
                    owner["event"] = [{"listen": "prerequest", "script": script}]
                    path = self.root / "preflight.json"
                    path.write_text(json.dumps(data))
                    result = self.run_runner(collection=path)
                    self.assertEqual(result.returncode, 2, result.stderr)
                    self.assertFalse(self.report_root.exists())

    def test_empty_pre_request_and_inline_response_assertion_are_allowed(self):
        data = json.loads(self.collection.read_text())
        data["event"] = [{"listen": "prerequest", "script": {"exec": [" "]}},
                         {"listen": "test", "script": {"exec": [
                             'pm.test("ok", () => pm.response.to.have.status(200))']}}]
        self.collection.write_text(json.dumps(data))
        result = self.run_runner()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_folder_scripts_are_checked_for_dynamic_targets(self):
        data = json.loads(self.collection.read_text(encoding="utf-8"))
        request_item = data["item"][0]
        data["item"] = [{
            "name": "folder",
            "item": [request_item],
            "event": [{"listen": "prerequest", "script": {"exec": [
                "pm.sendRequest('https://other.example.test', () => {});"
            ]}}],
        }]
        unsafe_collection = self.root / "folder-script-collection.json"
        unsafe_collection.write_text(json.dumps(data), encoding="utf-8")
        result = self.run_runner(collection=unsafe_collection)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("uses pm.sendRequest", result.stderr)

    def test_tool_failure_code_is_preserved_even_with_a_valid_report(self):
        result = self.run_runner(mode="nonzero")
        self.assertEqual(result.returncode, 7, result.stdout + result.stderr)
        self.assertNotIn("Validated Newman report:", result.stdout)

    def test_valid_report_is_only_announced_after_validation(self):
        result = self.run_runner()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        report_path = self.successful_report_path(result)
        self.assertTrue(report_path.is_file())
        self.assertNotEqual(report_path.parent, self.report_root)
        report = json.loads(report_path.read_text(encoding="utf-8"))
        self.assertNotIn("passed", report["run"]["stats"]["assertions"])

    def test_unapproved_target_is_rejected_before_newman_runs(self):
        result = self.run_runner(extra_env={"POSTMAN_ALLOWED_HOSTS": "other.example.test"})
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("not in POSTMAN_ALLOWED_HOSTS", result.stderr)

    def test_collection_and_environment_are_preflighted(self):
        invalid_collection = self.root / "invalid-collection.json"
        invalid_collection.write_text("[]", encoding="utf-8")
        result = self.run_runner(collection=invalid_collection)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Collection", result.stderr)
        self.assertNotIn("Validated Newman report:", result.stdout)

        invalid_environment = self.root / "invalid-environment.json"
        invalid_environment.write_text(json.dumps({"values": {}}), encoding="utf-8")
        result = self.run_runner(environment=invalid_environment)
        self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("Environment", result.stderr)

    def test_bilingual_setup_docs_initialize_report_and_explain_execution_boundary(self):
        for lang in ("en", "zh"):
            setup = (SKILL.parent.parent.parent / lang / "testing-types" / "api-test-postman" / "references" / "setup-and-ci.md").read_text(encoding="utf-8")
            skill = (SKILL.parent.parent.parent / lang / "testing-types" / "api-test-postman" / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("REPORT_DIR", setup)
            self.assertIn("POSTMAN_ALLOWED_HOSTS", setup)
            self.assertIn("Newman", setup)
            self.assertRegex(skill, r'version: "1\.0\.6"')

    def test_english_and_chinese_packages_ship_the_same_local_runner(self):
        for name in ("run-tests.sh", "run-newman.py"):
            english = (ROOT / "skills/en/testing-types/api-test-postman/scripts" / name).read_bytes()
            chinese = (ROOT / "skills/zh/testing-types/api-test-postman/scripts" / name).read_bytes()
            self.assertEqual(english, chinese, name)

    def test_runner_does_not_install_newman_or_other_dependencies(self):
        runner = (SKILL / "scripts" / "run-newman.py").read_text(encoding="utf-8").lower()
        self.assertIn('shutil.which("newman")', runner)
        self.assertNotRegex(runner, r"\b(?:npx|npm\s+install|pip\s+install)\b")

    def test_missing_newman_fails_without_invoking_an_installer(self):
        no_newman_bin = self.root / "no-newman-bin"
        no_newman_bin.mkdir()
        python_shim = no_newman_bin / "python3"
        python_shim.write_text(f"#!/bin/sh\nexec {shlex.quote(sys.executable)} \"$@\"\n", encoding="utf-8")
        python_shim.chmod(0o755)
        dirname_shim = no_newman_bin / "dirname"
        dirname_shim.write_text("#!/bin/sh\ncase \"$1\" in */*) printf '%s\\n' \"${1%/*}\" ;; *) printf '.\\n' ;; esac\n", encoding="utf-8")
        dirname_shim.chmod(0o755)
        install_marker = self.root / "installer-was-called"
        installer = no_newman_bin / "npx"
        installer.write_text("#!/bin/sh\nprintf called > \"$INSTALL_MARKER\"\n", encoding="utf-8")
        installer.chmod(0o755)
        env = os.environ.copy()
        env.update({
            "PATH": str(no_newman_bin),
            "COLLECTION": str(self.collection),
            "ENVIRONMENT": str(self.environment),
            "POSTMAN_ALLOWED_HOSTS": "api.example.test",
            "INSTALL_MARKER": str(install_marker),
        })
        result = subprocess.run(["/bin/bash", str(self.runner)], cwd=self.package, env=env, text=True, capture_output=True)
        self.assertEqual(result.returncode, 127, result.stdout + result.stderr)
        self.assertIn("Newman is not on PATH", result.stderr)
        self.assertFalse(install_marker.exists())


if __name__ == "__main__":
    unittest.main()
