"""Offline regressions for copied bilingual packages. Never contact a test target."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[2]
TYPES = [ROOT / "skills" / lang / "testing-types" for lang in ("en", "zh")]


def copy_package(package, tmp):
    return shutil.copytree(package, Path(tmp) / "leaf", ignore=shutil.ignore_patterns(
        "__pycache__", "node_modules", "reports", "target"))


def invoke(cmd, cwd, **env):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=20,
                          env={"PATH": str(cwd) + os.pathsep + os.environ["PATH"],
                               "HOME": str(cwd), "PYTHONDONTWRITEBYTECODE": "1", **env})


def stub(folder, tool, body):
    script = folder / tool
    script.write_text("#!/bin/sh\nset -eu\n" + body + "\n")
    script.chmod(0o755)


class StandaloneEntrypoints(unittest.TestCase):
    def test_all_output_paths_preserve_inputs(self):
        cases = [(p.parents[1], "convert_formats.py", ["req.md", "--to", "markdown"], "req.md")
                 for p in ROOT.glob("skills/*/*/*/scripts/convert_formats.py")]
        self.assertTrue(cases)
        for root in TYPES:
            cases.extend([
                (root / "requirements-analysis-plus", "run_analysis.py", ["--input", "req.md"], "req.md"),
                (root / "testcase-writer-plus", "run_writer.py", ["--requirement", "req.md", "--analysis", "case.md"], "case.md"),
                (root / "test-case-reviewer-plus", "run_review.py", ["--requirement", "req.md", "--testcase", "case.md"], "case.md"),
                (root / "test-strategy-plus", "run_strategy.py", ["--requirement", "req.md", "--other", "case.md"], "case.md"),
            ])
        for package, script, args, protected in cases:
            with self.subTest(package=package), tempfile.TemporaryDirectory() as tmp:
                cwd = Path(tmp)
                leaf = copy_package(package, tmp)
                source = "REQ-1: Reject 5. Allow 6."
                for name in ("req.md", "case.md"):
                    (cwd / name).write_text(source)
                alias = cwd / "alias.md"
                os.link(cwd / protected, alias)
                for dest in (protected, alias):
                    r = invoke([sys.executable, leaf / "scripts" / script, *args, "--output", dest], cwd)
                    self.assertNotEqual(r.returncode, 0)
                    self.assertIn("input", r.stderr.lower())
                    self.assertEqual((cwd / protected).read_text(), source)

    def test_api_example_reaches_only_the_requested_runner(self):
        for root in TYPES:
            for name, tool, selected in [("pytest", "python3", "test_generated_api.py"),
                                          ("restassure", "mvn", "-Dtest=GeneratedApiTest"),
                                          ("supertest", "npm", "generated.api.test.js"),
                                          ("bruno", "bru", "run")]:
                with self.subTest(package=name, root=root), tempfile.TemporaryDirectory() as tmp:
                    leaf = copy_package(root / ("api-test-" + name), tmp)
                    cwd = leaf / "scripts"
                    if name == "supertest":
                        modules = cwd / "templates/supertest/node_modules"
                        for folder in (".bin", "supertest", "express"):
                            (modules / folder).mkdir(parents=True, exist_ok=True)
                        stub(modules / ".bin", "jest", "exit 1")
                    elif name == "pytest":
                        for module in ("pytest", "requests"):
                            (cwd / (module + ".py")).touch()
                    body = 'echo "$@" >> "$HOME/calls"\nexit 47'
                    if tool == "python3":
                        body = 'if [ "$1" != -m ]; then exec "' + sys.executable + '" "$@"; fi\n' + body
                    stub(cwd, tool, body)
                    for args in ([], ["../examples"]):
                        r = invoke(["bash", "run.sh", *args], cwd, BASE_URL="http://127.0.0.1:4040",
                                   API_BASE_URL="http://127.0.0.1:4040")
                        self.assertEqual(r.returncode, 47, r.stderr)
                        if name == "bruno":
                            runs = list((leaf / "generated-bruno").glob("run.*"))
                            self.assertEqual(len(runs), 2 if args else 1)
                            for run in runs:
                                self.assertIn("http://127.0.0.1:4040", (run / "environments/staging.bru").read_text())
                                self.assertEqual(len(list((run / "requests").glob("*.bru"))), 1)
                        self.assertIn(selected, (cwd / "calls").read_text())
                        (cwd / "calls").unlink()
                    r = invoke(["bash", "run.sh", "../examples/sample.openapi.yaml"], cwd)
                    self.assertNotEqual(r.returncode, 0)
                    self.assertFalse((cwd / "calls").exists())

    def test_api_direct_commands_reject_source_aliases(self):
        for root in TYPES:
            for tool in ("pytest", "restassure", "supertest", "bruno"):
                with self.subTest(tool=tool, root=root), tempfile.TemporaryDirectory() as tmp:
                    cwd = Path(tmp)
                    leaf = copy_package(root / ("api-test-" + tool), tmp)
                    source = cwd / "source.json"
                    original = (leaf / "examples/quick-start.json").read_bytes()
                    source.write_bytes(original)
                    os.link(source, cwd / "generated.api.test.js")
                    for script in (leaf / "scripts/parse_api_sources.py", next((leaf / "scripts").glob("generate*.py"))):
                        dest = ["--output-dir", "."] if tool in ("supertest", "bruno") and script.name.startswith("generate") else ["--output", "source.json"]
                        result = invoke([sys.executable, script, "--input", source, *dest], cwd)
                        self.assertNotEqual(result.returncode, 0)
                        self.assertEqual(source.read_bytes(), original)

    def test_ci_templates_use_the_copied_skill_entrypoint(self):
        for root in TYPES:
            for tool in ("pytest", "restassure", "supertest", "bruno"):
                leaf = root / ("api-test-" + tool)
                ci = leaf / "examples/ci"
                target = "API_BASE_URL" if tool == "supertest" else "BASE_URL"
                with self.subTest(leaf=leaf):
                    workflow = yaml.safe_load((ci / f"github-actions-{tool}.yml").read_text())
                    jenkins = (ci / f"Jenkinsfile.{tool}").read_text()
                    job = workflow["jobs"]["test"]
                    self.assertEqual(job["env"]["SKILL_DIR"], "qa/" + leaf.name)
                    run = next(step for step in job["steps"] if "scripts/run.sh" in step.get("run", ""))
                    self.assertIn("$SKILL_DIR/scripts/run.sh", run["run"])
                    self.assertIn("secrets.API_BASE_URL", run["env"][target])
                    self.assertIn(f"SKILL_DIR = 'qa/{leaf.name}'", jenkins)
                    self.assertIn(f"{target} = credentials('api-base-url')", jenkins)
                    self.assertIn("$SKILL_DIR/scripts/run.sh", jenkins)
                    self.assertTrue((leaf / "scripts/run.sh").is_file())
                    for path in ci.iterdir():
                        self.assertNotIn("explore/", path.read_text())

    def test_direct_bruno_target_is_explicit_and_passed_to_cli(self):
        for root in TYPES:
            with self.subTest(root=root), tempfile.TemporaryDirectory() as tmp:
                cwd = Path(tmp)
                leaf = copy_package(root / "api-test-bruno", tmp)
                cmd = ["bash", leaf / "scripts/run-tests.sh"]
                stub(cwd, "bru", 'printf "%s\\n" "$@" > "$HOME/args"\nexit 47')
                for target in ("", "ftp://localhost", "http://user@localhost", "http://localhost:invalid"):
                    self.assertNotEqual(invoke(cmd, cwd, BASE_URL=target).returncode, 0)
                    self.assertFalse((cwd / "args").exists(), target)
                target = "http://127.0.0.1:4040/app"
                self.assertEqual(invoke(cmd, cwd, BASE_URL=target + "/").returncode, 47)
                args = (cwd / "args").read_text().splitlines()
                self.assertEqual(args[args.index("--env-var") + 1], "baseUrl=" + target)

    def test_bruno_report_paths_are_unique_even_in_the_same_second(self):
        for root in TYPES:
            with self.subTest(root=root), tempfile.TemporaryDirectory() as tmp:
                cwd = Path(tmp)
                leaf = copy_package(root / "api-test-bruno", tmp)
                stub(cwd, "date", "echo constant")
                stub(cwd, "bru", 'echo "$5" >> "$HOME/paths"')
                for _ in range(2):
                    result = invoke(["bash", leaf / "scripts/run-tests.sh"], cwd, BASE_URL="http://127.0.0.1:4040")
                    self.assertNotEqual(result.returncode, 0, "missing report must fail")
                paths = (cwd / "paths").read_text().splitlines()
                self.assertEqual(len(set(paths)), 2, paths)

    def test_bruno_preserves_existing_output_and_reuses_header_values(self):
        for root in TYPES:
            with self.subTest(root=root), tempfile.TemporaryDirectory() as tmp:
                cwd = Path(tmp)
                leaf = copy_package(root / "api-test-bruno", tmp)
                cmd = [sys.executable, leaf / "scripts/generate_bruno_requests.py", "--input", "ep.json", "--output-dir", "out"]
                ep = {"method": "GET", "path": "/first", "expected_statuses": [200],
                      "headers_env": {"X-A": "TRACE", "X-B": "TRACE"}}
                (cwd / "ep.json").write_text(json.dumps({"endpoints": [ep]}))
                r = invoke(cmd, cwd)
                self.assertEqual(r.returncode, 0, r.stderr)
                source = next((cwd / "out/requests").glob("*.bru")).read_text()
                self.assertEqual(source.count("req.setHeader("), 2)
                self.assertLessEqual(source.count("const TRACE ="), 1)
                cfg = cwd / "out/environments/staging.bru"
                cfg.write_text("keep")
                ep["path"] = "/second"
                (cwd / "ep.json").write_text(json.dumps({"endpoints": [ep]}))
                self.assertNotEqual(invoke(cmd, cwd).returncode, 0)
                self.assertEqual(cfg.read_text(), "keep")
                self.assertEqual(len(list((cwd / "out/requests").glob("*.bru"))), 1)

    def test_release_scope_has_independent_inclusion_and_exclusion_checks(self):
        for lang in ("en", "zh"):
            path = ROOT / "skills" / lang / "testing-workflows/release-testing-workflow/prompts/release-testing-workflow.md"
            text = path.read_text()
            for condition in ("actual ⊆ approved", "actual ∩ excluded = ∅", "required ⊆ actual"):
                self.assertIn(condition, text, path)

    def test_fresh_reports_and_tool_exit_codes(self):
        for package, command, variable, label in (
            ("performance-test-k6", "k6", "K6_SUMMARY_EXPORT", "Summary exported:"),
            ("ui-test-playwright", "playwright", "PLAYWRIGHT_JSON_OUTPUT_FILE", "Report path:"),
        ):
            for root in TYPES:
                with self.subTest(root=root, package=package), tempfile.TemporaryDirectory() as tmp:
                    cwd = Path(tmp)
                    leaf = copy_package(root / package, tmp)
                    source = (leaf / "scripts/run-tests.sh").read_text()
                    if command == "playwright":
                        self.assertIn("node_modules/.bin/playwright", source)
                        self.assertNotIn("npx playwright", source)
                        self.assertIn('"$@"', source)
                        bin_dir = cwd / "node_modules" / ".bin"
                        bin_dir.mkdir(parents=True)
                    else:
                        bin_dir = cwd
                    body = (
                        'printf "%s\\n" "$PWD" > "$HOME/cwd"\n'
                        'printf "%s\\n" "$@" > "$HOME/args"\n'
                        'if [ "$DATA" != missing ]; then printf "%s" "$DATA" > "$' + variable + '"; fi\n'
                        'exit "$STATUS"'
                    )
                    stub(bin_dir, command, body)
                    cmd = ["bash", leaf / "scripts/run-tests.sh"]
                    if command == "playwright":
                        cmd.extend(["--project", "chromium", "tests/smoke.spec.ts"])
                    if command == "k6":
                        config = (leaf / "scripts/config.js").read_text()
                        self.assertIn("checks: ['rate==1']", config)
                        good = {"metrics": {"http_reqs": {"count": 3}, "checks": {"passes": 3, "fails": 0, "value": 1}}}
                        bad = {"metrics": {"http_reqs": {"count": 3}, "checks": {"passes": 2, "fails": 1, "value": 0.67}}}
                    else:
                        record = {"status": "expected", "expectedStatus": "passed", "results": [{"status": "passed"}]}
                        good = {"suites": [{"suites": [{"specs": [{"tests": [record]}]}]}], "stats": {"expected": 1, "unexpected": 0, "flaky": 0}, "errors": []}
                        bad = {**good, "suites": [{"specs": []}]}
                    for data, status, ok in [(json.dumps(good), 0, True), ("missing", 0, False),
                                              ("", 0, False), ("{", 0, False), ("{}", 0, False),
                                              (json.dumps(bad), 0, False), (json.dumps(good), 7, False)]:
                        r = invoke(cmd, cwd, DATA=data, STATUS=str(status), BASE_URL="http://127.0.0.1:4040")
                        self.assertEqual(r.returncode == 0, ok, (data, r.stderr))
                        self.assertEqual(label in r.stdout, ok)
                        if status:
                            self.assertEqual(r.returncode, status)
                        if command == "playwright":
                            self.assertEqual((cwd / "cwd").read_text().strip(), str(cwd.resolve()))
                            self.assertEqual(
                                (cwd / "args").read_text().splitlines(),
                                ["test", "--reporter=list,html,json", "--project", "chromium", "tests/smoke.spec.ts"],
                            )

                    if command == "playwright":
                        with tempfile.TemporaryDirectory() as missing_tmp:
                            missing_cwd = Path(missing_tmp)
                            missing_leaf = copy_package(root / package, missing_tmp)
                            stub(missing_cwd, "npx", 'printf called > "$HOME/npx-called"\nexit 29')
                            missing = invoke(["bash", missing_leaf / "scripts/run-tests.sh"], missing_cwd)
                            self.assertEqual(missing.returncode, 127, missing.stderr)
                            self.assertIn("Playwright is not installed in this project", missing.stderr)
                            self.assertFalse((missing_cwd / "npx-called").exists())
                            self.assertFalse((missing_leaf / "reports").exists())
                            self.assertNotIn("Report path:", missing.stdout)
