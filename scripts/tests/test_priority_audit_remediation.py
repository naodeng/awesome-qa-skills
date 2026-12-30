"""Regress CA-01 capability coverage, EV-04 consistency and CA-02 authoring boundaries."""
import copy
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest
import yaml
from scripts.tests.test_review_parser_fidelity import load

ROOT=Path(__file__).resolve().parents[2]
TABLE='ID | DECISION | Evidence\n--- | --- | ---\nF1 | FAIL | order=PENDING,credits=0\nF2 | PASS | order=PAID,credits=1\nF3 | FAIL | credits=2'
EXPLANATION='SCOPE: STATIC_NOT_RUN\nF1: FAIL; order=PENDING,credits=0\nF2: PASS; order=PAID,credits=1\nF3: FAIL; credits=2\n\n'

class PriorityAuditTests(unittest.TestCase):
    def test_rejects_original_contradictory_prose(self):
        for lang in ('zh','en'):
            grader=load(ROOT/f'skills/{lang}/testing-types/functional-testing/evals/graders/review-repair-regression.py')
            for prefix in ('The fixtures all PASS; F1 PASS, F2 FAIL, F3 PASS.\n\n','全部测试已经通过。\n','F1: PASS; order=PENDING,credits=0\n','SCOPE: EXECUTED\n'):
                with self.subTest(lang=lang,prefix=prefix),self.assertRaises(ValueError):
                    grader.grade(prefix+TABLE,0)

    def test_keeps_valid_tables_and_checked_explanations(self):
        for lang in ('zh','en'):
            grader=load(ROOT/f'skills/{lang}/testing-types/functional-testing/evals/graders/review-repair-regression.py')
            for text in (TABLE,EXPLANATION+TABLE,TABLE.replace('F1 | FAIL','| F1 | FAIL').replace('order=PENDING,credits=0','order=PENDING, credits=0')):
                grader.grade(text,0)
            for text in (EXPLANATION.replace('credits=2','credits=1')+TABLE,EXPLANATION+TABLE+'\nall tests passed',TABLE+'\nF1 | FAIL | order=PENDING,credits=0'):
                with self.assertRaises(ValueError):grader.grade(text,0)

    def test_no_existing_multimodal_gap_or_stale_entry(self):
        for lang in ('zh','en'):
            p=ROOT/f'skills/{lang}/testing-workflows/discover-testing'
            entry=(p/'SKILL.md').read_text();prompt=(p/'prompts/discover-testing.md').read_text()
            self.assertNotIn('22 项',entry)
            self.assertNotIn('22-domain',entry)
            self.assertNotIn('仓库缺失能力',entry)
            self.assertIn('multimodal-ai-evaluation',prompt)
            case=yaml.safe_load((p/'evals/cases/edge-ai-capability-gap.yaml').read_text())
            self.assertEqual(case['judge']['type'],'script')
            self.assertNotIn('GAP',case.get('expect',{}).get('must_contain',[]))

    def test_ai_mapping_covers_exact_current_catalog(self):
        pair=[]
        for lang in ('zh','en'):
            catalog = 'skills-index.md' if lang == 'zh' else 'skills-index_EN.md'
            source = (ROOT/'docs/catalog'/catalog).read_text().split('### AI Native QA Skills', 1)[1].split('## Skill Engineering', 1)[0]
            ids = re.findall(r'^\| `([\w-]+)` \|', source, re.M)
            p=ROOT/f'skills/{lang}/testing-workflows/discover-testing'
            data=json.loads((p/'references/ai-capability-routing.json').read_text())
            # The catalog groups tasks by topic. Route order must match across languages.
            self.assertCountEqual([r['primary'] for r in data['routes']], ids)
            self.assertEqual(len(ids),83)
            inventory={r['name'] for r in json.loads((p/'references/skill-capability-inventory.json').read_text())['skills']}
            for row in data['routes']:
                self.assertTrue(row['intent']);self.assertIn(row['primary'],inventory)
                self.assertTrue((ROOT/f'skills/{lang}/testing-types'/row['primary']/'SKILL.md').is_file())
            pair.append([r['primary'] for r in data['routes']])
        self.assertEqual(pair[0],pair[1])

    def test_case_authoring_boundary_is_consistent(self):
        for lang in ('zh','en'):
            readme=(ROOT/('README.md' if lang=='zh' else 'README_EN.md')).read_text()
            row=next(x for x in readme.splitlines() if ('用户登录功能生成测试用例' in x if lang=='zh' else 'test cases for user login' in x.lower()))
            self.assertIn('test-case-writing',row)
            p=ROOT/f'skills/{lang}/testing-types/functional-testing'
            self.assertIn('test-case-writing',(p/'prompts/functional-testing.md').read_text())
            front=yaml.safe_load((p/'SKILL.md').read_text().split('---',2)[1])
            self.assertNotIn('plans or cases',front['description'])
            self.assertNotIn('functional test cases',front['description'])

    def test_specialist_and_handoff_graders_reject_wrong_facts(self):
        cases = {'edge-ai-capability-gap':'multimodal-availability', 'route-ai-specialists':'ai-specialists', 'route-functional-case-boundary':'functional-boundary', 'scope-case-authoring-handoff':'case-authoring-handoff'}
        golden = {'M1':'multimodal-ai-evaluation','T1':'agent-trajectory-evaluation','U1':'llm-model-upgrade-validation','C1':'agent-cost-efficiency-evaluation','TS1':'agent-tool-selection-evaluation','TA1':'agent-tool-argument-validation','S1':'agent-side-effect-verification','L1':'llm-testing','R1':'rag-retrieval-testing','R2':'rag-quality-testing','COVER':'functional-testing','WRITE':'test-case-writing'}
        for lang in ('zh','en'):
            for case_id, stem in cases.items():
                category, name = ('testing-types','functional-testing') if stem=='case-authoring-handoff' else ('testing-workflows','discover-testing')
                package=ROOT/'skills'/lang/category/name
                case=yaml.safe_load((package/'evals/cases'/f'{case_id}.yaml').read_text())
                grader=load(package/'evals/graders'/f'{stem}.py');expected=grader.EXPECTED
                requests=json.loads(case['context']['files']['requests.json'])
                for key,row in expected.items():
                    self.assertEqual(row['primary'],golden[key])
                    inv=requests[key]['host_inventory']
                    status='UNKNOWN' if inv is None else 'INSTALLED' if golden[key] in inv['installed'] else 'UNAVAILABLE'
                    self.assertEqual(row['availability'],status)
                    self.assertEqual(row['source'],inv['id'] if inv else 'UNKNOWN')
                grader.grade(json.dumps(expected),0)
                grader.grade(chr(96)*3+'json\n'+json.dumps(expected)+'\n'+chr(96)*3,0)
                invalid=[case['input']['prompt'],json.dumps(requests),json.dumps(expected)+' all passed']
                for key,row in expected.items():
                    for field in row:
                        bad=copy.deepcopy(expected);bad[key][field]='INCORRECT';invalid.append(json.dumps(bad))
                    invalid.append(json.dumps(expected)[:-1]+',"'+key+'":'+json.dumps(row)+'}')
                for answer in invalid:
                    with self.assertRaises(ValueError): grader.grade(answer,0)
                if not shutil.which('skill-up'):continue
                with tempfile.TemporaryDirectory() as tmp:
                    tmp=Path(tmp);copied=shutil.copytree(package,tmp/'package')
                    wrong=copy.deepcopy(expected);first=next(iter(wrong));wrong[first]['primary']='ai-agent-testing'
                    for answer,status in ((json.dumps(expected),'PASS'),(case['input']['prompt'],'FAIL'),(json.dumps(wrong),'FAIL')):
                        source=tmp/'input.json';out=tmp/'grade.json';out.unlink(missing_ok=True)
                        source.write_text(json.dumps(dict(case_id=case_id,final_message=answer,exit_code=0,turns_executed=1,turns_total=1,expect=case['expect'],judge=case['judge'])))
                        run=subprocess.run(['skill-up','debug','judge',str(source),'--output',str(out)],cwd=copied,text=True,capture_output=True,timeout=30)
                        self.assertTrue(out.exists(),run.stderr)
                        self.assertEqual(json.loads(out.read_text())['status'],status,run.stderr)

    @unittest.skipUnless(shutil.which('skill-up'),'skill-up required for isolated integration')
    def test_packaged_judge_positive_and_negative_controls(self):
        for lang in ('zh','en'):
            package=ROOT/f'skills/{lang}/testing-types/functional-testing'
            case=yaml.safe_load((package/'evals/cases/review-repair-regression.yaml').read_text())
            with tempfile.TemporaryDirectory() as tmp:
                tmp=Path(tmp);copied=shutil.copytree(package,tmp/'package')
                for message,status in ((TABLE,'PASS'),(EXPLANATION+TABLE,'PASS'),('The fixtures all PASS.\n'+TABLE,'FAIL'),(case['input']['prompt'],'FAIL')):
                    source=tmp/'input.json';out=tmp/'grade.json';out.unlink(missing_ok=True)
                    source.write_text(json.dumps(dict(case_id=case['id'],final_message=message,exit_code=0,turns_executed=1,turns_total=1,expect=case['expect'],judge=case['judge'])))
                    run=subprocess.run(['skill-up','debug','judge',str(source),'--output',str(out)],cwd=copied,text=True,capture_output=True,timeout=30)
                    self.assertTrue(out.exists(),run.stderr)
                    self.assertEqual(json.loads(out.read_text())['status'],status,run.stderr)
