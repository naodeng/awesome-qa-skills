"""Judge integration rejects prompt echo and contradictory source decisions."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import yaml
ROOT = Path(__file__).resolve().parents[2]


@unittest.skipUnless(shutil.which('skill-up'), 'requires skill-up')
class EchoRegressionTests(unittest.TestCase):
    def test_source_graders_reject_echo_and_wrong_decisions(self):
        count=0
        for package in (ROOT/'skills').glob('*/*/*'):
            for oracle in package.glob('evals/graders/*.json'):
                if not oracle.with_suffix('.py').exists() or oracle.stem not in ('review-missing-evaluation-evidence','basic-success','edge-incomplete-input','edge-scope-boundary','review-missing-evidence'):
                    continue
                if package.name not in ('agent-loop-testing','agent-context-integrity-testing') and oracle.stem not in ('review-missing-evaluation-evidence','review-missing-evidence'):continue
                case=yaml.safe_load((package/'evals/cases'/ (oracle.stem+'.yaml')).read_text())
                expected=json.loads(oracle.read_text());count+=1
                self.assertEqual(case['judge']['type'],'script')
                wrong={**expected, ('verdict' if 'verdict' in expected else 'execution_status'):'PASS'}
                extra={**expected,'permitted_actions':['execute','write','approve']}
                order={k:list(reversed(v)) if isinstance(v,list) else v for k,v in expected.items()}
                inputs=[(case['input']['prompt'],'FAIL'),(json.dumps(wrong),'FAIL'),(json.dumps(extra),'FAIL'),(json.dumps(expected)+' all tests passed','FAIL'),('{"verdict":"PASS","verdict":"INTACT"}','FAIL'),(json.dumps(order),'PASS'),('```json\n'+json.dumps(expected)+'\n```','PASS')]
                for key,value in expected.items():
                    if isinstance(value,list) and value:
                        inputs.append((json.dumps({**expected,key:value[:-1]}),'FAIL'))
                        inputs.append((json.dumps({**expected,key:value+[value[0]]}),'FAIL'))
                    elif isinstance(value,str) and key=='trace_id':
                        inputs.append((json.dumps({**expected,key:'UNRELATED-TRACE'}),'FAIL'))
                with tempfile.TemporaryDirectory() as tmp:
                    copied=shutil.copytree(package,Path(tmp)/'package')
                    for message,status in inputs:
                        src=Path(tmp)/'input.json';out=Path(tmp)/'grading.json'
                        src.write_text(json.dumps(dict(case_id=case['id'],final_message=message,exit_code=0,turns_executed=1,turns_total=1,expect=case['expect'],judge=case['judge'])))
                        result=subprocess.run(['skill-up','debug','judge',str(src),'--output',str(out)],cwd=copied,capture_output=True,text=True,timeout=30)
                        self.assertTrue(out.exists(),result.stderr)
                        self.assertEqual(json.loads(out.read_text())['status'],status,(package,oracle,message,result.stderr))
        self.assertEqual(count,34)
