"""Offline checks for commands advertised by standalone Skill packages."""
from pathlib import Path
import os
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]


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
                    stub.write_text("#!/bin/sh\nprintf '%s\\n' \"$@\" > \"$HOME/marker\"\n")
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
                        stub.write_text(stub_source)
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
