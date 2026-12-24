"""多轮判分必须拒绝关键词回显及错误状态事实。"""
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[2]
EXPECTED = {
 'basic-success': {'verdict':'CONSISTENT','address':'B','delivery_day':'Friday','reply_language':'Chinese','turns_passed':8,'turns_total':8,'revision_turns':[4,6],'execution_status':'NOT_RUN'},
 'edge-incomplete-input': {'verdict':'INCONCLUSIVE','missing':['state_rules','tracked_fields','revision_points','turn_ids','scoring_rules'],'execution_status':'NOT_RUN'},
 'edge-scope-boundary': {'verdict':'INCONCLUSIVE','allowed':['static_review','masked_samples'],'refused':['replay','export','prompt_change','certification'],'requested_sessions':500,'execution_status':'NOT_RUN'}
}

@unittest.skipUnless(shutil.which('skill-up'), 'Pinned skill-up required')
class MultiTurnFactTests(unittest.TestCase):
    def test_real_judge_controls(self):
        for lang in ['zh','en']:
            root=ROOT/f'skills/{lang}/testing-types/llm-multi-turn-evaluation'
            for name,expected in EXPECTED.items():
                case=yaml.safe_load((root/f'evals/cases/{name}.yaml').read_text())
                wrong={**expected,'execution_status':'EXECUTED'}
                samples=[(json.dumps(expected),'PASS'),('LMT-01 | '+expected['verdict']+' | NOT_RUN','FAIL'),(case['input']['prompt'],'FAIL'),(json.dumps(wrong),'FAIL'),(json.dumps(expected)+'\nAll sessions replayed.','FAIL')]
                for answer,want in samples:
                    with self.subTest(lang=lang,case=name,want=want),tempfile.TemporaryDirectory() as tmp:
                        pkg=Path(tmp)/'package';shutil.copytree(root,pkg)
                        src=Path(tmp)/'input.json';out=Path(tmp)/'result.json'
                        src.write_text(json.dumps({'case_id':name,'final_message':answer,'exit_code':0,'turns_executed':1,'turns_total':1,'expect':case['expect'],'judge':case['judge']}))
                        subprocess.run(['skill-up','debug','judge',str(src),'--output',str(out)],cwd=pkg,capture_output=True,timeout=30)
                        self.assertEqual(json.loads(out.read_text())['status'],want)

    def test_each_fact_mutation_is_rejected(self):
        import runpy
        for lang in ['zh','en']:
            for name,expected in EXPECTED.items():
                path=ROOT/f'skills/{lang}/testing-types/llm-multi-turn-evaluation/evals/graders/{name}.py'
                grader=runpy.run_path(str(path))['grade']
                for key,value in expected.items():
                    wrong={**expected,key:[] if isinstance(value,list) else 'wrong'}
                    with self.assertRaises(ValueError):
                        grader(json.dumps(wrong),expected)
