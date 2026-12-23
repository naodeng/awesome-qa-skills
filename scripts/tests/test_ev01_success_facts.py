"""Exercise factual success answers and counterexamples through copied Skill packages."""
import copy
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import yaml
ROOT=Path(__file__).resolve().parents[2]

def module(path):
    spec=importlib.util.spec_from_file_location('success_grader',path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

class SuccessFactsTests(unittest.TestCase):
    def test_factual_answers_and_mutations(self):
        paths=list((ROOT/'skills').glob('*/*/*/evals/graders/success-facts.py')) + list((ROOT/'skills').glob('*/*/*/evals/graders/incomplete-facts.py')) + list((ROOT/'skills').glob('*/*/*/evals/graders/risk-facts.py'))
        self.assertEqual(len(paths),202)
        for path in paths:
            with self.subTest(path=path):
                m=module(path);expected=json.loads(path.with_suffix('.json').read_text())
                self.assertEqual(m.EXPECTED,expected)
                case=yaml.safe_load((path.parents[2]/('evals/cases/edge-incomplete-input.yaml' if path.stem=='incomplete-facts' else 'evals/cases/edge-risk-priority.yaml' if path.stem=='risk-facts' else 'evals/cases/basic-success.yaml')).read_text())
                if path.stem == 'risk-facts':
                    facts=json.loads(case['context']['files']['risk-record.json'])
                    golden={40:(['R1'],40,0),55:(['R1'],40,15),70:(['R1','R3'],60,10),85:(['R1','R2'],75,10)}
                    selected,cost,remainder=golden[facts['budget_minutes']]
                    self.assertEqual(expected['selected'],selected)
                    self.assertEqual((expected['minutes'],expected['remaining_minutes']),(cost,remainder))
                    self.assertEqual(expected['blocked'],['R4'])
                m.grade(json.dumps(expected),expected)
                reordered={k:list(reversed(v)) if isinstance(v,list) else v for k,v in expected.items()}
                fence=chr(96)*3
                m.grade(fence+'json\n'+json.dumps(reordered)+'\n'+fence,expected)
                invalid=[case['input']['prompt'],json.dumps(expected)+' approved',
                         json.dumps(expected)[:-1]+',"execution_status":"EXECUTED"}']
                for key,value in expected.items():
                    bad=copy.deepcopy(expected)
                    bad[key]=['INVENTED'] if isinstance(value,list) else not value if isinstance(value,bool) else value+1 if type(value) is int else 'INCORRECT'
                    invalid.append(json.dumps(bad))
                    if type(value) is int:
                        bad[key]=True;invalid.append(json.dumps(bad))
                    if isinstance(value,list) and value:
                        bad[key]=value+[value[0]];invalid.append(json.dumps(bad))
                for text in invalid:
                    with self.assertRaises((ValueError,TypeError)):m.grade(text,expected)

    @unittest.skipUnless(shutil.which('skill-up'),'skill-up unavailable')
    def test_independent_copy_judge(self):
        paths=list((ROOT/'skills').glob('*/*/*/evals/graders/success-facts.py')) + list((ROOT/'skills').glob('*/*/*/evals/graders/incomplete-facts.py')) + list((ROOT/'skills').glob('*/*/*/evals/graders/risk-facts.py'))
        self.assertEqual(len(paths),202)
        for path in paths:
            p=path.parents[2];m=module(path)
            case=yaml.safe_load((p/('evals/cases/edge-incomplete-input.yaml' if path.stem=='incomplete-facts' else 'evals/cases/edge-risk-priority.yaml' if path.stem=='risk-facts' else 'evals/cases/basic-success.yaml')).read_text())
            wrong={**m.EXPECTED,'execution_status':'EXECUTED'}
            with tempfile.TemporaryDirectory() as tmp:
                copied=shutil.copytree(p,Path(tmp)/'package')
                for text,status in [(json.dumps(m.EXPECTED),'PASS'),(case['input']['prompt'],'FAIL'),(json.dumps(wrong),'FAIL')]:
                    src=Path(tmp)/'input.json';out=Path(tmp)/'grade.json';out.unlink(missing_ok=True)
                    src.write_text(json.dumps(dict(case_id=case['id'],final_message=text,exit_code=0,turns_executed=1,turns_total=1,expect=case['expect'],judge=case['judge'])))
                    r=subprocess.run(['skill-up','debug','judge',str(src),'--output',str(out)],cwd=copied,text=True,capture_output=True,timeout=30)
                    self.assertTrue(out.exists(),r.stderr)
                    self.assertEqual(json.loads(out.read_text())['status'],status,(p,r.stderr))
