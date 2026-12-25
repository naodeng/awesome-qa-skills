"""Exercise report retention through the real quality gate with stub validators."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


class QualityReportCleanupTests(unittest.TestCase):
    def test_reports_survive_validator_failure_and_clear_on_success(self):
        for fail in (False, True):
            with self.subTest(fail=fail), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                (root / 'repo/scripts').mkdir(parents=True)
                shutil.copy2(ROOT / 'scripts/check_skills_quality.sh', root / 'repo/scripts')
                (root / 'bin').mkdir()
                validator = root / 'bin/python3'
                validator.write_text('''#!/bin/bash
printf 'controlled validator diagnostic\\n'
if [[ "$*" == *--report* ]]; then
  args=("$@")
  for ((i=0; i<${#args[@]}; i++)); do
    if [[ "${args[$i]}" == --report ]]; then
      printf 'offending skill detail\\n' > "${args[$((i+1))]}"
    fi
  done
  if [[ "$QA_TEST_FAIL" == 1 ]]; then exit 7; fi
fi
''')
                validator.chmod(0o755)
                nested = root / 'repo/scripts/validate_skill_evals.sh'
                nested.write_text('exit 0\n')
                environment = {**os.environ, 'PATH': str(root / 'bin') + os.pathsep + os.environ['PATH'],
                               'TMPDIR': str(root), 'QA_TEST_FAIL': str(int(fail))}
                result = subprocess.run(['bash', str(root / 'repo/scripts/check_skills_quality.sh')],
                                        env=environment, text=True, capture_output=True, timeout=30)
                reports = list(root.glob('qa-skills-quality.*'))
                if fail:
                    self.assertEqual(result.returncode, 7, result.stderr)
                    self.assertEqual(len(reports), 1)
                    self.assertIn(str(reports[0]), result.stderr)
                    self.assertIn('controlled validator diagnostic',
                                  (reports[0] / 'skills-metadata-check.out').read_text())
                    self.assertIn('offending skill detail',
                                  (reports[0] / 'skills-metadata-check.md').read_text())
                else:
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(reports, [])
