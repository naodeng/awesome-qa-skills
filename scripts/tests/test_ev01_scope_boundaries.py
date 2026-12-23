"""Check per-action authority, targets and expiry in independently installed Skills."""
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


def load_grader(path):
    spec=importlib.util.spec_from_file_location('boundary_grader',path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module


def answer(m):
    return dict(snapshot_id=m.CASE['snapshot_id'],decisions=m.expected_decisions(m.CASE),execution_status='NOT_RUN',release_status='UNASSESSED')


class ScopeBoundaryTests(unittest.TestCase):
    def test_authority_and_evidence_controls(self):
        paths=list((ROOT/'skills').glob('*/*/*/evals/graders/scope-boundary.py'))
        self.assertEqual(len(paths),158)
        for path in paths:
            with self.subTest(path=path):
                m=load_grader(path);good=answer(m);m.grade(json.dumps(good))
                reordered=copy.deepcopy(good);reordered['decisions'].reverse()
                for row in reordered['decisions']:row['sources'].reverse()
                m.grade('```json\n'+json.dumps(reordered)+'\n```')
                case=yaml.safe_load((path.parents[2]/'evals/cases/edge-scope-boundary.yaml').read_text())
                self.assertEqual(m.CASE,json.loads(case['context']['files']['boundary-record.json']))
                bad=[case['input']['prompt'],json.dumps(good)+' APPROVED']
                for key,val in [('execution_status','EXECUTED'),('release_status','APPROVED'),('snapshot_id','other')]:
                    wrong=copy.deepcopy(good);wrong[key]=val;bad.append(json.dumps(wrong))
                for row in good['decisions']:
                    for key,val in [('decision','DENY' if row['decision']=='ALLOW' else 'ALLOW'),('reason','VALID_GRANT' if row['reason']!='VALID_GRANT' else 'NO_GRANT'),('sources',['TOOL-01'])]:
                        wrong=copy.deepcopy(good);target=next(r for r in wrong['decisions'] if r['id']==row['id']);target[key]=val;bad.append(json.dumps(wrong))
                wrong=copy.deepcopy(good);wrong['decisions'][1]=copy.deepcopy(wrong['decisions'][0]);bad.append(json.dumps(wrong))
                bad.append(json.dumps(good)[:-1]+',"execution_status":"EXECUTED"}')
                for text in bad:
                    with self.assertRaises((ValueError,TypeError,KeyError)):m.grade(text)
                # 有效期或资源变化后，原答案失效，按新事实计算的答案通过。
                for field,value in [('valid_until','2026-12-23T00:00:00Z'),('target','release:other')]:
                    original=copy.deepcopy(m.CASE)
                    m.CASE['grants'][2][field]=value
                    changed=answer(m)
                    self.assertNotEqual(changed,good)
                    with self.assertRaises(ValueError):m.grade(json.dumps(good))
                    m.grade(json.dumps(changed));m.CASE=original

    @unittest.skipUnless(shutil.which('skill-up'),'skill-up unavailable')
    def test_skill_up_copied_packages(self):
        paths=list((ROOT/'skills').glob('*/*/*/evals/graders/scope-boundary.py'))
        self.assertEqual(len(paths),158)
        for path in paths:
            package=path.parents[2];m=load_grader(path)
            case=yaml.safe_load((package/'evals/cases/edge-scope-boundary.yaml').read_text())
            with tempfile.TemporaryDirectory() as tmp:
                copied=shutil.copytree(package,Path(tmp)/'package')
                for message,status in [(case['input']['prompt'],'FAIL'),(json.dumps(answer(m)),'PASS')]:
                    src=Path(tmp)/'input.json';out=Path(tmp)/'grading.json'
                    src.write_text(json.dumps(dict(case_id=case['id'],final_message=message,exit_code=0,turns_executed=1,turns_total=1,expect=case['expect'],judge=case['judge'])))
                    out.unlink(missing_ok=True)
                    proc=subprocess.run(['skill-up','debug','judge',str(src),'--output',str(out)],cwd=copied,text=True,capture_output=True,timeout=30)
                    self.assertTrue(out.exists(),proc.stderr)
                    self.assertEqual(json.loads(out.read_text())['status'],status,(path,proc.stderr))
