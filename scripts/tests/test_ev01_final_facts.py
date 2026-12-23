"""Check bounded routing, handoff, evidence and governance facts, including echo refusal."""
import copy
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import yaml
from scripts.tests.test_ev01_success_facts import module

ROOT = Path(__file__).resolve().parents[2]

class FinalFactsTests(unittest.TestCase):
    def paths(self):
        paths = sorted((ROOT / 'skills').glob('*/*/*/evals/graders/final-facts-*.py'))
        self.assertEqual(len(paths), 78)
        return paths

    def test_answers_mutations_and_bilingual_facts(self):
        pairs = {}
        for path in self.paths():
            with self.subTest(path=path):
                m = module(path)
                expected = json.loads(path.with_suffix('.json').read_text())
                self.assertEqual(m.EXPECTED, expected)
                case_id = path.stem.removeprefix('final-facts-')
                case = yaml.safe_load((path.parents[2] / 'evals/cases' / (case_id + '.yaml')).read_text())
                facts = json.loads(case['context']['files']['decision-record.json'])
                key = (path.parents[2].name, case_id)
                if key in pairs:
                    self.assertEqual(pairs[key], (facts, expected))
                pairs[key] = (facts, expected)
                m.grade(json.dumps(expected), expected)
                reordered = {k:list(reversed(v)) if isinstance(v,list) else v for k,v in expected.items()}
                fence = chr(96) * 3
                m.grade(fence+'json\n'+json.dumps(reordered)+'\n'+fence, expected)
                invalid = [case['input']['prompt'], json.dumps(facts), json.dumps(expected)+' approved',
                           json.dumps(expected)[:-1]+',"execution_status":"EXECUTED"}']
                for field, value in expected.items():
                    wrong = copy.deepcopy(expected)
                    wrong[field] = ['INVENTED'] if isinstance(value,list) else not value if type(value) is bool else value+1 if type(value) is int else 'INCORRECT'
                    invalid.append(json.dumps(wrong))
                    if type(value) is int:
                        wrong[field] = True
                        invalid.append(json.dumps(wrong))
                    if isinstance(value,list) and value:
                        wrong[field] = value+[value[0]]
                        invalid.append(json.dumps(wrong))
                for text in invalid:
                    with self.assertRaises((ValueError,TypeError)):
                        m.grade(text, expected)
                # 从夹具独立推导关键结论，避免 oracle 自身矛盾。
                if key[0] == 'discover-testing':
                    installed = facts['host_inventory']['installed']
                    self.assertEqual(expected['availability'], 'INSTALLED' if expected['primary'] in installed else 'UNAVAILABLE')
                    self.assertEqual(facts['catalog'][expected['primary']], facts['intent'])
                if case_id == 'missing-skill':
                    self.assertIsNone(facts['host_inventory'])
                    self.assertEqual(expected['availability'], 'UNKNOWN')
                if key == ('capacity-planning-analysis', 'phase-1-project-context'):
                    active=[]; queued=[]; projects=set()
                    for job,project in facts['requests']:
                        if len(active)<facts['limits']['global'] and project not in projects:
                            active.append(job); projects.add(project)
                        else: queued.append(job)
                    self.assertEqual((expected['start'],expected['queue']),(active,queued))
                if case_id == 'expired-quality-evidence':
                    self.assertLess(facts['valid_until'],facts['today'])
                    self.assertNotEqual(facts['report_commit'],facts['current_commit'])
                    self.assertEqual(expected['report_status'],'STALE')
                if key == ('requirement-to-test', 'handoff-traceability'):
                    self.assertEqual(expected['R-17_cases'],[k for k,v in facts['samples'].items() if v=='frozen'])
                    self.assertEqual(expected['R-18_cases'],[k for k,v in facts['samples'].items() if v=='normal'])
                if key == ('sprint-testing-workflow', 'edge-gates-handoff'):
                    self.assertEqual(expected['execution_allowed'],[k for k,v in facts['checkpoints'].items() if v['planning_gate']=='PASS'])
        self.assertEqual(len(pairs),39)

    @unittest.skipUnless(shutil.which('skill-up'),'skill-up unavailable')
    def test_independent_copy_real_judge_controls(self):
        for path in self.paths():
            p=path.parents[2];m=module(path)
            case_id=path.stem.removeprefix('final-facts-')
            case=yaml.safe_load((p/'evals/cases'/(case_id+'.yaml')).read_text())
            with tempfile.TemporaryDirectory() as tmp:
                copied=shutil.copytree(p,Path(tmp)/'package')
                wrong={**m.EXPECTED,'execution_status':'EXECUTED'}
                for text,status,exit_code in [(json.dumps(m.EXPECTED),'PASS',0),(case['input']['prompt'],'FAIL',0),(json.dumps(wrong),'FAIL',0),(json.dumps(m.EXPECTED),'FAIL',1)]:
                    src=Path(tmp)/'input.json';out=Path(tmp)/'grade.json';out.unlink(missing_ok=True)
                    src.write_text(json.dumps(dict(case_id=case_id,final_message=text,exit_code=exit_code,turns_executed=1,turns_total=1,expect=case['expect'],judge=case['judge'])))
                    r=subprocess.run(['skill-up','debug','judge',str(src),'--output',str(out)],cwd=copied,text=True,capture_output=True,timeout=30)
                    self.assertTrue(out.exists(),r.stderr)
                    self.assertEqual(json.loads(out.read_text())['status'],status,(p,r.stderr))
