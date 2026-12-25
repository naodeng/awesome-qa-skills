"""用假运行器验证文本通过不能掩盖生成物缺失。"""
import json
import os
import subprocess
import sys
import unittest
from scripts.tests import test_run_skill_eval_with_evidence as fixtures
RUNNER, ROOT = fixtures.RUNNER, fixtures.ROOT

class ArtifactIntegrationTests(unittest.TestCase):
    setUp = fixtures.SkillUpRunEvidenceTests.setUp
    tearDown = fixtures.SkillUpRunEvidenceTests.tearDown

    def test_required_artifact_changes_case_and_overall_status(self):
        for path,want,exitcode in [('iteration-1/report.json','PASS',0),('missing.json','FAIL',1),('../escape.json','FAIL',1)]:
            output=self.root/('run-'+str(exitcode)+'-'+str(len(path)))
            env={**os.environ,'PATH':str(self.root)+os.pathsep+os.environ['PATH']}
            result=subprocess.run([sys.executable,str(RUNNER),'--skill-dir',str(self.skill),'--eval-file','evals/eval.yaml','--output-dir',str(output),'--skill-up-bin',str(self.fake_skill_up),'--require-artifact','smoke='+path],cwd=ROOT,env=env,capture_output=True,text=True)
            self.assertEqual(result.returncode,exitcode,result.stderr)
            manifest=json.loads((output/'run-manifest.json').read_text())
            self.assertEqual(manifest['status'],want)
            self.assertEqual(manifest['cases'][0]['status'],want)
            self.assertEqual(manifest['text_status'],'PASS')
            self.assertEqual(manifest['artifact_checks'][0]['status'],want)
