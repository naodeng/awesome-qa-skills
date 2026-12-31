"""Offline checks for commands advertised by standalone Skill packages."""
from pathlib import Path
import os
import re
import shutil
import sys
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]


K6_OUTPUT = """if [ -n "${K6_SUMMARY_EXPORT:-}" ]; then
  echo '{"metrics":{"http_reqs":{"count":1},"checks":{"value":1,"passes":1,"fails":0}}}' > "$K6_SUMMARY_EXPORT"
fi
"""


GATLING_OUTPUT = """while [ "$#" -gt 1 ]; do
  if [ "$1" = --results-folder ]; then
    mkdir -p "$2/simulation"
    echo '<html><body>Gatling simulation</body></html>' > "$2/simulation/index.html"
    exit 0
  fi
  shift
done
exit 2
"""


class LeafUsabilityTests(unittest.TestCase):
    def test_performance_runners_require_explicit_input_before_tool_invocation(self):
        for lang in ("en", "zh"):
            base = ROOT / "skills" / lang / "testing-types"
            packages = [(base / ("performance-test-" + tool), tool) for tool in ("gatling", "k6", "jmeter")]
            if lang == "zh":
                packages.append((base / "performance-testing/examples/k6-load-testing", "k6"))
            for package, tool in packages:
                with self.subTest(package=package), tempfile.TemporaryDirectory() as temp:
                    dest = Path(temp) / "copy"
                    shutil.copytree(package, dest)
                    runner = dest / ("scripts/run-tests.sh" if package.name.startswith("performance-test-") else "run-tests.sh")
                    stub = Path(temp) / tool
                    if tool == "jmeter":
                        stub.write_text(
                            "#!/bin/sh\n"
                            "set -eu\n"
                            "printf '%s\\n' \"$@\" > \"$HOME/marker\"\n"
                            "report=\n"
                            "while [ \"$#\" -gt 0 ]; do\n"
                            "  if [ \"$1\" = -l ]; then report=$2; shift 2; else shift; fi\n"
                            "done\n"
                            "printf 'timeStamp,elapsed,label,responseCode,success\\n1710000000000,12,GET /health,200,true\\n' > \"$report\"\n"
                        )
                    else:
                        stub.write_text("#!/bin/sh\nprintf '%s\\n' \"$@\" > \"$HOME/marker\"\n" + (GATLING_OUTPUT if tool == "gatling" else K6_OUTPUT))
                    stub.chmod(0o755)
                    env = {"PATH": temp + os.pathsep + os.defpath, "HOME": temp}
                    result = subprocess.run(["bash", str(runner), "load"], cwd=temp, env=env,
                                            capture_output=True, text=True, timeout=10)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("TEST_PLAN" if tool == "jmeter" else "BASE_URL", result.stderr)
                    self.assertFalse((Path(temp) / "marker").exists())
                    key = "TEST_PLAN" if tool == "jmeter" else "BASE_URL"
                    env[key] = "missing.jmx" if tool == "jmeter" else "file:///tmp"
                    cmd = ["bash", str(runner), "load"]
                    result = subprocess.run(cmd, cwd=temp, env=env, capture_output=True, text=True, timeout=10)
                    self.assertNotEqual(result.returncode, 0)
                    self.assertFalse((Path(temp) / "marker").exists())
                    plan = Path(temp) / "test plan.jmx"
                    plan.write_text("<jmeterTestPlan/>")
                    env[key] = str(plan) if tool == "jmeter" else "http://127.0.0.1:18080"
                    result = subprocess.run(cmd, cwd=temp, env=env, capture_output=True, text=True, timeout=10)
                    self.assertEqual(result.returncode, 0, result.stderr)
                    args = (Path(temp) / "marker").read_text().splitlines()
                    if tool == "jmeter":
                        self.assertEqual(args[args.index("-t") + 1], str(plan))
                    elif tool == "gatling":
                        self.assertIn("simulations.LoadSimulation", args)
                    else:
                        self.assertIn("run", args)
                        self.assertTrue(Path(args[-1]).is_file())

    def test_gatling_scala_simulations_use_bounded_supported_injection(self):
        for lang in ("en", "zh"):
            package = ROOT / "skills" / lang / "testing-types" / "performance-test-gatling"
            for name in ("ApiSmoke", "Load", "Stress", "Spike", "Soak"):
                source = (package / "scripts/simulations" / f"{name}Simulation.scala").read_text()
                with self.subTest(lang=lang, simulation=name):
                    self.assertNotIn(".injectOpen(", source)
                    self.assertIn(".inject(", source)
                    if name == "ApiSmoke":
                        self.assertNotIn(".forever", source)
                        self.assertIn("atOnceUsers(1)", source)
                    else:
                        self.assertIn(".forever", source)
                        self.assertRegex(source, r"\.maxDuration\(\d+\.minutes\)")

    def test_newman_example_respects_options_without_installing_packages(self):
        source = ROOT / "skills/zh/testing-types/api-testing/examples/postman-rest-api"
        with tempfile.TemporaryDirectory() as temp:
            project = Path(temp) / "project with spaces"
            shutil.copytree(source, project)
            env = {"PATH": temp + os.pathsep + os.defpath}
            for name, script in {
                "npm": 'touch npm-called\nexit 1',
                "newman": (
                    'printf "%s\\n" "$@" > args\n'
                    'while [ "$#" -gt 1 ]; do\n'
                    '  if [ "$1" = --reporter-html-export ] && [ "$WRITE_REPORT" = yes ]; then echo html > "$2"; fi\n'
                    '  shift\n'
                    'done\nexit "$STATUS"'
                ),
            }.items():
                stub = Path(temp) / name
                stub.write_text("#!/bin/sh\n" + script + "\n")
                stub.chmod(0o755)
            command = ["bash", "./newman-run.sh", "-i", "3", "-d", "0", "--bail", "--no-color"]
            for status in (0, 7):
                result = subprocess.run(command, cwd=project, env=dict(env, STATUS=str(status)), capture_output=True)
                self.assertEqual(result.returncode, status, result.stderr)
                self.assertFalse((project / "npm-called").exists())
                args = (project / "args").read_text().splitlines()
                self.assertTrue(Path(args[args.index("-e") + 1]).samefile(project / "API-Environment.postman_environment.json"))
                self.assertEqual(args[args.index("--iteration-count") + 1], "3")
                self.assertEqual(args[args.index("--delay-request") + 1], "0")
                self.assertEqual(args[args.index("--color") + 1], "off")
                self.assertIn("--bail", args)
            result = subprocess.run(command + ["--html"], cwd=project, env=dict(env, STATUS="0"), capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((project / "npm-called").exists())

            result = subprocess.run(
                command + ["--html"], cwd=project, env=dict(env, STATUS="0", WRITE_REPORT="yes"), capture_output=True,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(len(list((project / "reports").glob("*/report.html"))), 1)

    def test_ui_commands_propagate_project_status_without_inventing_reports(self):
        for lang in ("zh", "en"):
            for name in ("selenium", "cypress", "webdriverio", "testcafe", "puppeteer"):
                package = ROOT / "skills" / lang / "testing-types" / f"ui-test-{name}"
                with self.subTest(lang=lang, name=name), tempfile.TemporaryDirectory() as temp:
                    project = Path(temp)
                    runner = project / "package/scripts/run-tests.sh"
                    shutil.copytree(package, runner.parents[1])
                    env = {"PATH": temp + os.pathsep + os.defpath}
                    for cmd in ("node", "npx", "suite"):
                        stub = project / cmd
                        stub.write_text('#!/bin/sh\nprintf "%s\\n" "$@" > calls\nexit "$STATUS"\n')
                        stub.chmod(0o755)
                    args = ["bash", str(runner)]
                    if name in ("selenium", "webdriverio", "puppeteer"):
                        result = subprocess.run(args, cwd=temp, env=env, capture_output=True)
                        self.assertEqual(result.returncode, 2)
                        self.assertFalse((project / "calls").exists())
                    if name == "selenium":
                        args.extend(["suite", "test case"])
                    (project / "wdio.conf.js").touch()
                    (project / "scripts").mkdir()
                    (project / "scripts/puppeteer-check.js").touch()
                    for status in (0, 7):
                        result = subprocess.run(args, cwd=temp, env=dict(env, STATUS=str(status)), capture_output=True)
                        self.assertEqual(result.returncode, status, result.stderr)
                        self.assertNotIn(b"Report path:", result.stdout)
                        self.assertTrue((project / "calls").exists())
                        if name == "selenium":
                            self.assertEqual((project / "calls").read_text(), "test case\n")
                        (project / "calls").unlink()
                    self.assertFalse((runner.parents[1] / "reports").exists())

    def test_script_packages_in_isolation(self):
        packages = sorted(ROOT.glob("skills/*/*/*/scripts"))
        self.assertTrue(packages)
        for scripts in packages:
            with self.subTest(package=scripts), tempfile.TemporaryDirectory() as temp:
                root = Path(temp).resolve() / "package"
                shutil.copytree(scripts.parent, root, symlinks=True)
                for path in (root / "scripts").rglob("*"):
                    self.assertTrue(path.resolve(strict=True).is_relative_to(root), path)
                    if path.suffix == ".py":
                        compile(path.read_bytes(), str(path), "exec")
                        if "from xlsx_reader import" in path.read_text():
                            self.assertTrue(path.with_name("xlsx_reader.py").is_file(), path)
                    if path.suffix == ".js":
                        for ref in re.findall(r"""(?:from\s+|require\()['"](\.[^'"]+)['"]""", path.read_text()):
                            target = (path.parent / ref).resolve()
                            if not target.suffix:
                                target = target.with_suffix(".js")
                            self.assertTrue(target.is_relative_to(root) and target.is_file(), ref)
                    if path.suffix == ".sh":
                        subprocess.run(["bash", "-n", str(path)], check=True)
                        for ref in re.findall(r'(?<![=])"\$SCRIPT_DIR/([\w./-]+\.(?:py|sh|js|scala))"', path.read_text()):
                            target = (path.parent / ref).resolve()
                            self.assertTrue(target.is_relative_to(root) and target.is_file(), ref)

    def test_local_smoke_tests_always_target_the_local_mock(self):
        for lang in ("en", "zh"):
            for tool in ("k6", "gatling"):
                package = ROOT / "skills" / lang / "testing-types" / f"performance-test-{tool}"
                with self.subTest(lang=lang, tool=tool), tempfile.TemporaryDirectory() as temp:
                    temp_path = Path(temp)
                    copied = temp_path / "package"
                    shutil.copytree(package, copied)
                    calls = temp_path / "calls"
                    stub_source = (
                        "#!/bin/sh\n"
                        'printf "%s|%s|%s\\n" "$(basename "$0")" "$BASE_URL" "$*" >> "$HOME/calls"\n'
                        "exit 0\n"
                    )
                    for command in ("python3", "curl", tool):
                        stub = temp_path / command
                        body = {
                            "python3": f'if [ "$1" != "-u" ]; then exec "{sys.executable}" "$@"; fi\n'
                                       'echo "local mock server listening on $BASE_URL"\nexec sleep 15\n',
                            "curl": """echo '{"ok": true, "service": "local-perf-mock", "path": "/"}'\n""",
                            tool: GATLING_OUTPUT if tool == "gatling" else K6_OUTPUT + "exit 0\n",
                        }
                        stub.write_text(stub_source.replace("exit 0\n", body[command]))
                        stub.chmod(0o755)
                    port = "19381"
                    env = {
                        "HOME": str(temp_path),
                        "PATH": str(temp_path) + os.pathsep + os.defpath,
                        "BASE_URL": "https://external.example/unsafe-target",
                        "MOCK_PORT": port,
                    }
                    result = subprocess.run(
                        ["bash", str(copied / "scripts/run-local-smoke.sh")],
                        cwd=temp_path, env=env, capture_output=True, text=True, timeout=10,
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    logged = calls.read_text()
                    local_url = f"http://127.0.0.1:{port}"
                    self.assertIn(f"curl|{local_url}|", logged)
                    self.assertIn(f"{tool}|{local_url}|", logged)
                    self.assertNotIn("external.example", logged)

                    for invalid in ("occupied", "wrong-service", "80@other.host", "65536"):
                        calls.unlink(missing_ok=True)
                        if invalid == "wrong-service":
                            (temp_path / "curl").write_text("#!/bin/sh\necho unrelated\n")
                        if invalid == "occupied":
                            (temp_path / "python3").write_text("#!/bin/sh\nexit 1\n")
                        result = subprocess.run(
                            ["bash", str(copied / "scripts/run-local-smoke.sh")],
                            cwd=temp_path, env=dict(env, MOCK_PORT=port if invalid in ("occupied", "wrong-service") else invalid),
                            capture_output=True, text=True, timeout=10,
                        )
                        self.assertEqual(result.returncode, 2, invalid)
                        self.assertIn("NOT_RUN", result.stderr)
                        self.assertNotIn(f"{tool}|", calls.read_text() if calls.exists() else "")
                        (temp_path / "python3").write_text(stub_source.replace("exit 0\n", body["python3"]))

    def test_quick_starts_return_to_skill_root_before_reading_prompts(self):
        example_dirs = {
            "api-testing": "examples/postman-rest-api",
            "automation-testing": "examples/selenium-pom-python",
        }
        for lang in ("en", "zh"):
            for name, example in example_dirs.items():
                guide = ROOT / "skills" / lang / "testing-types" / name / "quick-start.md"
                text = guide.read_text()
                with self.subTest(lang=lang, skill=name):
                    if lang == "zh":
                        self.assertLess(text.index(f"cd {example}"), text.index("cd ../.."))
                        self.assertLess(text.index("cd ../.."), text.index(f"cat prompts/{name}.md"))
                    else:
                        self.assertIn("return to the Skill root", text)

    def test_playwright_examples_require_an_explicit_target(self):
        for name, example in (("accessibility-testing", "axe-playwright"), ("functional-testing", "playwright-login")):
            package = ROOT / "skills/zh/testing-types" / name
            config = (package / "examples" / example / "playwright.config.ts").read_text()
            self.assertIn("if (!baseURL) throw", config)
            self.assertNotIn("https://", config)
            self.assertNotIn("--disable-web-security", config)
            self.assertNotIn("ignoreHTTPSErrors: true", config)
            for lang in ("zh", "en"):
                self.assertIn("BASE_URL", (ROOT / "skills" / lang / "testing-types" / name / "quick-start.md").read_text())

    def test_playwright_login_example_uses_its_configured_target(self):
        package = ROOT / "skills/zh/testing-types/functional-testing/examples/playwright-login"
        config = (package / "playwright.config.ts").read_text()
        test_source = (package / "tests/login.spec.ts").read_text()
        self.assertIn("process.env.BASE_URL", config)
        self.assertNotIn("https://demo.playwright.dev/login", test_source)
        self.assertEqual(test_source.count("page.goto('/login')"), 5)
        chinese = (ROOT / "skills/zh/testing-types/functional-testing/quick-start.md").read_text()
        self.assertIn("BASE_URL", chinese)
        english = (ROOT / "skills/en/testing-types/functional-testing/quick-start.md").read_text()
        self.assertIn("BASE_URL", english)
        self.assertIn("relative page paths", english)

    def test_accessibility_quick_start_matches_report_output(self):
        chinese = (ROOT / "skills/zh/testing-types/accessibility-testing/quick-start.md").read_text()
        self.assertIn("a11y-reports/login-form.json", chinese)
        self.assertNotIn("a11y-violations.json", chinese)
        english = (ROOT / "skills/en/testing-types/accessibility-testing/quick-start.md").read_text()
        self.assertIn("configured by your test runner", english)

    def test_recovery_roles_are_distinct_at_discovery(self):
        for lang in ("zh", "en"):
            names = ("recovery-testing", "disaster-recovery-testing", "failover-testing")
            for name in names:
                package = ROOT / "skills" / lang / "testing-types" / name
                entry = (package / "SKILL.md").read_text()
                for peer in set(names) - {name}:
                    self.assertIn(f"`{peer}`", entry, name)
