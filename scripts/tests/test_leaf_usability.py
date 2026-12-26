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

    def test_recovery_roles_are_distinct_at_discovery(self):
        for lang in ("zh", "en"):
            names = ("recovery-testing", "disaster-recovery-testing", "failover-testing")
            for name in names:
                package = ROOT / "skills" / lang / "testing-types" / name
                entry = (package / "SKILL.md").read_text()
                for peer in set(names) - {name}:
                    self.assertIn(f"`{peer}`", entry, name)
