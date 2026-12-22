"""Codex profile selection and provenance without an external model call."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "scripts/run_skill_eval_codex.py"


class CodexProfileTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.skill = self.root / "source"
        (self.skill / "evals/cases").mkdir(parents=True)
        (self.skill / "SKILL.md").write_text("---\nname: source\n---\n")
        config = {"schema_version": "v1alpha1", "engine": {"name": "claude_code"},
                  "cases": {"files": ["evals/cases/basic.yaml", "evals/cases/control.yaml"]},
                  "benchmark": {"enabled": True}}
        (self.skill / "evals/eval.yaml").write_text(yaml.safe_dump(config))
        for name in ("basic", "control"):
            case = {"id": name, "input": {"prompt": "Do not execute external actions."},
                    "judge": {"type": "agent_judge", "model": "anthropic/example", "criteria": ["Correct facts"]}}
            (self.skill / ("evals/cases/" + name + ".yaml")).write_text(yaml.safe_dump(case))
        self.output = self.root / "output"

    def run_profile(self, pattern="basic", output=None):
        return subprocess.run([sys.executable, str(SCRIPT), "--skill-dir", str(self.skill),
            "--output-dir", str(output or self.output), "--case", pattern,
            "--model", "fixture-model", "--prepare-only"], capture_output=True, text=True)

    def test_profile_aligns_runner_and_judge_and_disables_unrequested_cases(self):
        before = {p.relative_to(self.skill).as_posix(): p.read_bytes() for p in self.skill.rglob("*") if p.is_file()}
        result = self.run_profile()
        self.assertEqual(result.returncode, 0, result.stderr)
        config = yaml.safe_load((self.output/"input/source/evals/eval.yaml").read_text())
        self.assertEqual(config["cases"]["files"], ["evals/cases/basic.yaml"])
        self.assertFalse(config["benchmark"]["enabled"])
        self.assertEqual(config["engine"]["name"], "codex")
        case = yaml.safe_load((self.output/"input/source/evals/cases/basic.yaml").read_text())
        self.assertEqual(case["judge"]["model"], "openai/fixture-model")
        self.assertEqual(before, {p.relative_to(self.skill).as_posix():p.read_bytes() for p in self.skill.rglob("*") if p.is_file()})
        profile = json.loads((self.output/"profile.json").read_text())
        self.assertEqual(profile["selected_case_ids"], ["basic"])
        self.assertNotEqual(profile["source_package_sha256"],profile["execution_package_sha256"])

    def make_symlink(self, link, target, directory=False):
        try:
            link.symlink_to(target, target_is_directory=directory)
        except OSError as exc:
            self.skipTest(f"Creating symlinks requires privileges on this host: {exc}")

    def test_selected_absolute_symlink_is_materialized_without_changing_source(self):
        case = self.skill / "evals/cases/basic.yaml"
        original = case.read_bytes()
        backing = self.skill / "evals/cases/backing.yaml"
        case.rename(backing)
        self.make_symlink(case, backing)
        result = self.run_profile()
        self.assertEqual(result.returncode, 0, result.stderr)
        derived = self.output / "input/source/evals/cases/basic.yaml"
        self.assertFalse(derived.is_symlink())
        self.assertEqual(yaml.safe_load(derived.read_text())["judge"]["model"], "openai/fixture-model")
        self.assertEqual(backing.read_bytes(), original)
        self.assertEqual(case.read_bytes(), original)

    def test_absolute_config_symlink_is_materialized_without_changing_source(self):
        config = self.skill / "evals/eval.yaml"
        original = config.read_bytes()
        backing = self.skill / "evals/original.yaml"
        config.rename(backing)
        self.make_symlink(config, backing)
        result = self.run_profile()
        self.assertEqual(result.returncode, 0, result.stderr)
        derived = self.output / "input/source/evals/eval.yaml"
        self.assertFalse(derived.is_symlink())
        self.assertEqual(yaml.safe_load(derived.read_text())["engine"]["name"], "codex")
        self.assertEqual(backing.read_bytes(), original)

    def test_linked_parent_cannot_redirect_writes_to_source(self):
        cases = self.skill / "evals/cases"
        backing = self.skill / "evals/original-cases"
        cases.rename(backing)
        self.make_symlink(cases, backing, directory=True)
        original = (backing / "basic.yaml").read_bytes()
        result = self.run_profile()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("derived path escapes", result.stderr)
        self.assertEqual((backing / "basic.yaml").read_bytes(), original)

    def test_absolute_case_path_is_rejected_before_writing(self):
        config = self.skill / "evals/eval.yaml"
        data = yaml.safe_load(config.read_text())
        data["cases"]["files"] = [str(self.skill / "evals/cases/basic.yaml")]
        config.write_text(yaml.safe_dump(data))
        original = (self.skill / "evals/cases/basic.yaml").read_bytes()
        result = self.run_profile()
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.output.exists())
        self.assertEqual((self.skill / "evals/cases/basic.yaml").read_bytes(), original)

    def test_zero_matches_and_nested_output_fail_without_writes(self):
        self.assertNotEqual(self.run_profile("typo").returncode, 0)
        self.assertFalse(self.output.exists())
        nested = self.skill/"results"
        self.assertNotEqual(self.run_profile(output=nested).returncode, 0)
        self.assertFalse(nested.exists())

    def test_existing_output_is_preserved(self):
        self.output.mkdir()
        marker = self.output/"keep"
        marker.write_text("prior evidence")
        self.assertNotEqual(self.run_profile().returncode, 0)
        self.assertEqual(marker.read_text(), "prior evidence")

    def test_explicit_effort_is_recorded_in_prepared_profile(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "--skill-dir", str(self.skill),
            "--output-dir", str(self.output), "--case", "basic", "--model", "fixture-model",
            "--reasoning-effort", "max", "--prepare-only"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        profile = json.loads((self.output / "profile.json").read_text())
        self.assertEqual(profile["reasoning_effort"], "max")
        self.assertEqual(profile["sandbox_mode"], "workspace-write")
        self.assertEqual(profile["expected_codex_invocations"], 2)

    def test_effort_shim_preserves_sandbox_on_exec_and_resume(self):
        import os
        fake = self.root / "fake-codex"
        fake.write_text("#!" + sys.executable + "\nimport json,sys\nprint(json.dumps(sys.argv[1:]))\n")
        fake.chmod(0o700)
        log = self.root / "calls.jsonl"
        env = {**os.environ, "QA_CODEX_EXECUTABLE": str(fake), "QA_CODEX_EFFORT": "max",
               "QA_CODEX_INVOCATION_LOG": str(log)}
        shim = ROOT / "scripts/codex_eval_shim.py"
        for operation in ([], ["resume"]):
            result = subprocess.run([sys.executable, str(shim), "exec", *operation,
                "--dangerously-bypass-approvals-and-sandbox", "-m", "fixture-model"],
                env=env, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            args = json.loads(result.stdout)
            self.assertIn('model_reasoning_effort="max"', args)
            self.assertIn('sandbox_mode="workspace-write"', args)
            self.assertNotIn("--dangerously-bypass-approvals-and-sandbox", args)
            if not operation:
                self.assertIn("workspace-write", args)
        self.assertEqual(len(log.read_text().splitlines()), 2)

    def test_observed_contexts_read_only_model_effort_and_sandbox(self):
        sys.path.insert(0, str(ROOT / "scripts"))
        try:
            from run_skill_eval_codex import observed_codex_contexts
        finally:
            sys.path.pop(0)
        rollout = self.root / "rollout-test.jsonl"
        rollout.write_text(json.dumps({"type": "message", "payload": "private"}) + "\n" +
            json.dumps({"type": "turn_context", "payload": {"model": "fixture-model", "effort": "max",
                "sandbox_policy": {"type": "workspace-write"}, "other": "private"}}) + "\n")
        self.assertEqual(observed_codex_contexts(self.root), [
            {"model": "fixture-model", "effort": "max", "sandbox_mode": "workspace-write"}])
