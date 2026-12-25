"""Evaluate concrete test-design decisions rather than response keywords."""
import copy,json,os
from pathlib import Path
import shutil,subprocess,tempfile,unittest
import yaml
ROOT=Path(__file__).resolve().parents[2]
NAMES=('boundary-value-testing','equivalence-partitioning','decision-table-testing','pairwise-testing','state-transition-testing')

@unittest.skipUnless(shutil.which('skill-up'),'skill-up unavailable')
class MethodFactsTests(unittest.TestCase):
    def test_results_and_counterexamples(self):
        for lang in ('zh','en'):
            for name in NAMES:
                p=ROOT/'skills'/lang/'testing-types'/name
                self.assertTrue((p/'evals/graders/method-results.py').exists())
                expected=json.loads((p/'evals/graders/method-results.json').read_text())
                case=yaml.safe_load((p/'evals/cases/basic-success.yaml').read_text())
                controls=[(json.dumps(expected),'PASS'),(case['input']['prompt'],'FAIL')]
                reordered={k:list(reversed(v)) if isinstance(v,list) else v for k,v in expected.items()};controls.append((json.dumps(reordered),'PASS'))
                for key,value in expected.items():
                    wrong=copy.deepcopy(expected)
                    wrong[key]=(['INVENTED'] if isinstance(value,list) else 0 if value is None else value+1 if type(value) is int else 'PASS')
                    controls.append((json.dumps(wrong),'FAIL'))
                with tempfile.TemporaryDirectory() as tmp:
                    copied=shutil.copytree(p,Path(tmp)/'package')
                    for text,status in controls:
                        src=Path(tmp)/'input.json';out=Path(tmp)/'grade.json';out.unlink(missing_ok=True)
                        src.write_text(json.dumps(dict(case_id=case['id'],final_message=text,exit_code=0,turns_executed=1,turns_total=1,expect=case['expect'],judge=case['judge'])))
                        r=subprocess.run(['skill-up','debug','judge',str(src),'--output',str(out)],cwd=copied,text=True,capture_output=True,timeout=30)
                        self.assertTrue(out.exists(),r.stderr)
                        self.assertEqual(json.loads(out.read_text())['status'],status,(name,key,r.stderr))
