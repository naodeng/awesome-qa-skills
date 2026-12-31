from __future__ import annotations

import os
from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]


class GatlingRunnerTests(unittest.TestCase):
    def _prepare_copy(self, temp_root: Path, language: str) -> tuple[Path, Path, Path]:
        package_root = temp_root / "package"
        script_dir = package_root / "scripts"
        report_dir = package_root / "reports"
        script_dir.mkdir(parents=True)
        report_dir.mkdir()

        source_runner = (
            ROOT
            / "skills"
            / language
            / "testing-types"
            / "performance-test-gatling"
            / "scripts"
            / "run-tests.sh"
        )
        runner = script_dir / "run-tests.sh"
        runner.write_text(source_runner.read_text(encoding="utf-8"), encoding="utf-8")

        fake_cli = temp_root / "gatling-stub"
        fake_cli.write_text(
            "#!/usr/bin/env bash\n"
            "set -eu\n"
            "printf '%s\\n' \"$@\" > \"$FAKE_ARGS_FILE\"\n"
            "results=''\n"
            "while [ \"$#\" -gt 0 ]; do\n"
            "  if [ \"$1\" = '--results-folder' ]; then results=$2; shift 2; else shift; fi\n"
            "done\n"
            "case \"$FAKE_MODE\" in\n"
            "  valid) mkdir -p \"$results/generated-run\"; printf '<!doctype html><html><body>Gatling report</body></html>\\n' > \"$results/generated-run/index.html\" ;;\n"
            "  invalid) mkdir -p \"$results/generated-run\"; printf 'not html\\n' > \"$results/generated-run/index.html\" ;;\n"
            "  missing) ;;\n"
            "  *) exit 90 ;;\n"
            "esac\n"
            "exit \"${FAKE_EXIT:-0}\"\n",
            encoding="utf-8",
        )
        fake_cli.chmod(0o755)
        return runner, report_dir, fake_cli

    def _run(
        self,
        runner: Path,
        fake_cli: Path,
        temp_root: Path,
        mode: str,
        exit_code: int = 0,
        report_dir_override: Path | None = None,
    ) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        env.update(
            {
                "BASE_URL": "http://127.0.0.1:18080",
                "GATLING_BIN": str(fake_cli),
                "FAKE_ARGS_FILE": str(temp_root / "gatling-args.txt"),
                "FAKE_MODE": mode,
                "FAKE_EXIT": str(exit_code),
            }
        )
        if report_dir_override is not None:
            env["GATLING_REPORT_DIR"] = str(report_dir_override)
        return subprocess.run(
            ["bash", str(runner), "smoke"],
            cwd=temp_root,
            env=env,
            check=False,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )

    def test_bilingual_runner_accepts_only_a_fresh_html_report(self) -> None:
        for language in ("zh", "en"):
            with self.subTest(language=language), tempfile.TemporaryDirectory() as tmp:
                temp_root = Path(tmp)
                runner, report_dir, fake_cli = self._prepare_copy(temp_root, language)
                result = self._run(runner, fake_cli, temp_root, "valid")

                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("RUN_COMPLETED", result.stdout)
                args = (temp_root / "gatling-args.txt").read_text(encoding="utf-8").splitlines()
                report_root = Path(args[args.index("--results-folder") + 1])
                self.assertTrue(report_root.is_absolute())
                self.assertEqual(report_root.resolve().parent, report_dir.resolve())
                self.assertTrue(report_root.name.startswith("perf-smoke-"))
                self.assertTrue((report_root / "generated-run" / "index.html").is_file())

    def test_old_report_does_not_satisfy_a_run_that_created_no_report(self) -> None:
        for language in ("zh", "en"):
            with self.subTest(language=language), tempfile.TemporaryDirectory() as tmp:
                temp_root = Path(tmp)
                runner, report_dir, fake_cli = self._prepare_copy(temp_root, language)
                stale_report = report_dir / "perf-smoke-old" / "old-run" / "index.html"
                stale_report.parent.mkdir(parents=True)
                stale_report.write_text("<!doctype html><html>old report</html>", encoding="utf-8")

                result = self._run(runner, fake_cli, temp_root, "missing")

                self.assertEqual(result.returncode, 3, result.stderr)
                self.assertIn("INVALID_REPORT", result.stderr)
                self.assertNotIn("RUN_COMPLETED", result.stdout + result.stderr)
                args = (temp_root / "gatling-args.txt").read_text(encoding="utf-8").splitlines()
                report_root = Path(args[args.index("--results-folder") + 1])
                self.assertNotEqual(report_root, stale_report.parent.parent)

    def test_report_directory_can_be_redirected_away_from_a_read_only_package(self) -> None:
        for language in ("zh", "en"):
            with self.subTest(language=language), tempfile.TemporaryDirectory() as tmp:
                temp_root = Path(tmp)
                runner, report_dir, fake_cli = self._prepare_copy(temp_root, language)
                report_dir.chmod(0o555)
                output_dir = temp_root / "artifacts"

                result = self._run(runner, fake_cli, temp_root, "valid", report_dir_override=output_dir)

                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("RUN_COMPLETED", result.stdout)
                args = (temp_root / "gatling-args.txt").read_text(encoding="utf-8").splitlines()
                report_root = Path(args[args.index("--results-folder") + 1])
                self.assertEqual(report_root.resolve().parent, output_dir.resolve())
                self.assertEqual(list(report_dir.iterdir()), [])

    def test_malformed_html_report_is_rejected(self) -> None:
        for language in ("zh", "en"):
            with self.subTest(language=language), tempfile.TemporaryDirectory() as tmp:
                temp_root = Path(tmp)
                runner, _report_dir, fake_cli = self._prepare_copy(temp_root, language)

                result = self._run(runner, fake_cli, temp_root, "invalid")

                self.assertEqual(result.returncode, 3, result.stderr)
                self.assertIn("INVALID_REPORT", result.stderr)
                self.assertNotIn("RUN_COMPLETED", result.stdout + result.stderr)

    def test_gatling_nonzero_exit_code_is_preserved_even_with_report(self) -> None:
        for language in ("zh", "en"):
            with self.subTest(language=language), tempfile.TemporaryDirectory() as tmp:
                temp_root = Path(tmp)
                runner, _report_dir, fake_cli = self._prepare_copy(temp_root, language)

                result = self._run(runner, fake_cli, temp_root, "valid", exit_code=23)

                self.assertEqual(result.returncode, 23, result.stderr)
                self.assertIn("RUN_FAILED", result.stderr)
                self.assertNotIn("RUN_COMPLETED", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
