from __future__ import annotations

import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
LANGUAGES = ("en", "zh")


def copy_skill(language: str, name: str, destination: Path) -> Path:
    source = ROOT / "skills" / language / "testing-types" / name
    target = destination / name
    shutil.copytree(source, target)
    return target


def write_executable(path: Path, content: str) -> None:
    path.write_text(content, encoding="utf-8")
    path.chmod(0o755)


def command_env(bin_dir: Path, **extra: str) -> dict[str, str]:
    return {
        **os.environ,
        "PATH": f"{bin_dir}{os.pathsep}{os.environ.get('PATH', '')}",
        **extra,
    }


class Run05DependencyTests(unittest.TestCase):
    def test_supertest_missing_dependencies_fail_before_generation_or_npm(self) -> None:
        for language in LANGUAGES:
            with self.subTest(language=language), tempfile.TemporaryDirectory() as tmp:
                temp_root = Path(tmp)
                skill = copy_skill(language, "api-test-supertest", temp_root)
                generated = skill / "scripts/templates/supertest/tests/generated.api.test.js"
                sentinel = "preserve this pre-existing generated file\n"
                generated.write_text(sentinel, encoding="utf-8")
                bin_dir = temp_root / "bin"
                bin_dir.mkdir()
                npm_log = temp_root / "npm.log"
                write_executable(
                    bin_dir / "npm",
                    "#!/bin/sh\n"
                    'printf "%s\\n" "$@" > "$NPM_LOG"\n'
                    "exit 71\n",
                )

                result = subprocess.run(
                    ["bash", str(skill / "scripts/run.sh")],
                    cwd=temp_root,
                    env=command_env(bin_dir, NPM_LOG=str(npm_log)),
                    capture_output=True,
                    text=True,
                    check=False,
                )

                self.assertEqual(result.returncode, 2, result.stderr or result.stdout)
                self.assertIn("Supertest dependencies are missing", result.stderr)
                self.assertEqual(generated.read_text(encoding="utf-8"), sentinel)
                self.assertFalse(npm_log.exists(), "missing dependencies must not invoke npm")

    def test_supertest_installed_dependencies_keep_npm_test_exit_code(self) -> None:
        for language in LANGUAGES:
            for status in (0, 9):
                with self.subTest(language=language, status=status), tempfile.TemporaryDirectory() as tmp:
                    temp_root = Path(tmp)
                    skill = copy_skill(language, "api-test-supertest", temp_root)
                    template = skill / "scripts/templates/supertest"
                    generated = template / "tests/generated.api.test.js"
                    jest = template / "node_modules/.bin/jest"
                    jest.parent.mkdir(parents=True)
                    write_executable(jest, "#!/bin/sh\nexit 0\n")
                    (template / "node_modules/supertest").mkdir()
                    (template / "node_modules/express").mkdir()
                    bin_dir = temp_root / "bin"
                    bin_dir.mkdir()
                    npm_log = temp_root / "npm.log"
                    npm_cwd = temp_root / "npm.cwd"
                    write_executable(
                        bin_dir / "npm",
                        "#!/bin/sh\n"
                        'printf "%s\\n" "$@" > "$NPM_LOG"\n'
                        'printf "%s\\n" "$PWD" > "$NPM_CWD"\n'
                        'if [ "$1" = test ]; then exit "$NPM_STATUS"; fi\n'
                        "exit 71\n",
                    )

                    result = subprocess.run(
                        ["bash", str(skill / "scripts/run.sh")],
                        cwd=temp_root,
                        env=command_env(
                            bin_dir,
                            NPM_LOG=str(npm_log),
                            NPM_CWD=str(npm_cwd),
                            NPM_STATUS=str(status),
                        ),
                        capture_output=True,
                        text=True,
                        check=False,
                    )

                    self.assertEqual(result.returncode, status, result.stderr or result.stdout)
                    self.assertEqual(
                        npm_log.read_text(encoding="utf-8").splitlines(),
                        ["test", "--", "--runTestsByPath", "tests/generated.api.test.js"],
                    )
                    self.assertEqual(npm_cwd.read_text(encoding="utf-8").strip(), str(template))
                    self.assertTrue(generated.is_file(), "installed dependencies should retain the generation path")

    def test_pytest_missing_dependencies_fail_before_generating_tests(self) -> None:
        for language in LANGUAGES:
            with self.subTest(language=language), tempfile.TemporaryDirectory() as tmp:
                temp_root = Path(tmp)
                skill = copy_skill(language, "api-test-pytest", temp_root)
                generated = skill / "scripts/templates/pytest/tests/test_generated_api.py"
                sentinel = "preserve this pre-existing generated file\n"
                generated.write_text(sentinel, encoding="utf-8")
                bin_dir = temp_root / "bin"
                bin_dir.mkdir()
                python_log = temp_root / "python.log"
                write_executable(
                    bin_dir / "python3",
                    "#!/bin/sh\n"
                    'printf "%s\\n" "$1" >> "$PYTHON_LOG"\n'
                    'if [ "$1" = -c ]; then exit 1; fi\n'
                    'if [ "$1" = -m ] && [ "$2" = pytest ]; then exit 17; fi\n'
                    f"exec {shlex.quote(sys.executable)} \"$@\"\n",
                )

                result = subprocess.run(
                    ["bash", str(skill / "scripts/run.sh")],
                    cwd=temp_root,
                    env=command_env(bin_dir, PYTHON_LOG=str(python_log)),
                    capture_output=True,
                    text=True,
                    check=False,
                )

                self.assertEqual(result.returncode, 2, result.stderr or result.stdout)
                self.assertIn("pytest and requests must be installed", result.stderr)
                self.assertEqual(generated.read_text(encoding="utf-8"), sentinel)
                self.assertEqual(python_log.read_text(encoding="utf-8").splitlines(), ["-c"])

    def test_pytest_installed_dependencies_keep_pytest_exit_code(self) -> None:
        for language in LANGUAGES:
            for status in (0, 7):
                with self.subTest(language=language, status=status), tempfile.TemporaryDirectory() as tmp:
                    temp_root = Path(tmp)
                    skill = copy_skill(language, "api-test-pytest", temp_root)
                    generated = skill / "scripts/templates/pytest/tests/test_generated_api.py"
                    bin_dir = temp_root / "bin"
                    bin_dir.mkdir()
                    python_log = temp_root / "python.log"
                    pytest_log = temp_root / "pytest.log"
                    write_executable(
                        bin_dir / "python3",
                        "#!/bin/sh\n"
                        'printf "%s\\n" "$1" >> "$PYTHON_LOG"\n'
                        'if [ "$1" = -c ]; then exit 0; fi\n'
                        'if [ "$1" = -m ] && [ "$2" = pytest ]; then\n'
                        '  printf "%s\\n" "$@" > "$PYTEST_LOG"\n'
                        '  exit "$PYTEST_STATUS"\n'
                        "fi\n"
                        f"exec {shlex.quote(sys.executable)} \"$@\"\n",
                    )

                    result = subprocess.run(
                        ["bash", str(skill / "scripts/run.sh")],
                        cwd=temp_root,
                        env=command_env(
                            bin_dir,
                            PYTHON_LOG=str(python_log),
                            PYTEST_LOG=str(pytest_log),
                            PYTEST_STATUS=str(status),
                        ),
                        capture_output=True,
                        text=True,
                        check=False,
                    )

                    self.assertEqual(result.returncode, status, result.stderr or result.stdout)
                    self.assertTrue(generated.is_file(), "installed dependencies should retain the generation path")
                    self.assertEqual(
                        pytest_log.read_text(encoding="utf-8").splitlines(),
                        ["-m", "pytest", "-q", "tests/test_generated_api.py"],
                    )


    def test_ci_examples_install_dependencies_explicitly_for_both_languages(self) -> None:
        for language in LANGUAGES:
            with self.subTest(language=language):
                supertest_actions = (
                    ROOT
                    / "skills"
                    / language
                    / "testing-types/api-test-supertest/examples/ci/github-actions-supertest.yml"
                ).read_text(encoding="utf-8")
                supertest_jenkins = (
                    ROOT
                    / "skills"
                    / language
                    / "testing-types/api-test-supertest/examples/ci/Jenkinsfile.supertest"
                ).read_text(encoding="utf-8")
                self.assertIn(
                    "working-directory: ${{ env.SKILL_DIR }}/scripts/templates/supertest",
                    supertest_actions,
                )
                self.assertIn("run: npm install", supertest_actions)
                self.assertIn('dir("${env.SKILL_DIR}/scripts/templates/supertest")', supertest_jenkins)
                self.assertIn("sh 'npm install'", supertest_jenkins)

                pytest_actions = (
                    ROOT
                    / "skills"
                    / language
                    / "testing-types/api-test-pytest/examples/ci/github-actions-pytest.yml"
                ).read_text(encoding="utf-8")
                pytest_jenkins = (
                    ROOT
                    / "skills"
                    / language
                    / "testing-types/api-test-pytest/examples/ci/Jenkinsfile.pytest"
                ).read_text(encoding="utf-8")
                requirements = 'python3 -m pip install -r "$SKILL_DIR/scripts/templates/pytest/requirements.txt"'
                self.assertIn(requirements, pytest_actions)
                self.assertIn(f"sh '{requirements}'", pytest_jenkins)


if __name__ == "__main__":
    unittest.main()
