"""生成物内容合同须拒绝语法正确但业务字段被篡改的 JSON。"""
import json
from pathlib import Path
import tempfile
import unittest
from scripts.check_eval_artifacts import check_artifact

class ArtifactBusinessContractTests(unittest.TestCase):
    def test_expected_content_rejects_false_pass_and_empty_rows(self):
        expected=[{'status':'NOT_ASSESSED','actual':'NOT_RUN','source':'REQ-1'}]
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'result.json'
            path.write_text(json.dumps(expected))
            self.assertEqual(check_artifact(tmp,'result.json',expected_json=expected)['status'],'PASS')
            for bad in [[],[{'status':'PASS','actual':'NOT_RUN','source':'REQ-1'}],[{'status':'NOT_ASSESSED','actual':'NOT_RUN','source':'invented'}]]:
                path.write_text(json.dumps(bad))
                with self.assertRaises(ValueError):
                    check_artifact(tmp,'result.json',expected_json=expected)

    def test_runner_loads_case_contract_and_downgrades_bad_content(self):
        import os
        import subprocess
        import sys
        from scripts.tests import test_run_skill_eval_with_evidence as fixtures
        helper=fixtures.SkillUpRunEvidenceTests()
        helper.setUp()
        try:
            (helper.skill/'evals/expected.json').write_text('{"status":"NOT_ASSESSED"}')
            (helper.skill/'evals/artifact-contract.json').write_text(json.dumps({'artifacts':[{'case_id':'smoke','path':'result.json','expected_json':'evals/expected.json'}]}))
            script=helper.fake_skill_up.read_text().replace('raise SystemExit(int(os.environ.get("WRE_EXIT_CODE", "0")))','(output / "result.json").write_text(os.environ["ARTIFACT_JSON"])\nraise SystemExit(int(os.environ.get("WRE_EXIT_CODE", "0")))')
            helper.fake_skill_up.write_text(script)
            for i,(payload,code) in enumerate([('{"status":"NOT_ASSESSED"}',0),('{"status":"PASS"}',1)]):
                out=helper.root/f'run-{i}'
                env={**os.environ,'ARTIFACT_JSON':payload,'PATH':str(helper.root)+os.pathsep+os.environ['PATH']}
                result=subprocess.run([sys.executable,str(fixtures.RUNNER),'--skill-dir',str(helper.skill),'--eval-file','evals/eval.yaml','--output-dir',str(out),'--skill-up-bin',str(helper.fake_skill_up),'--artifact-contract','evals/artifact-contract.json'],env=env,capture_output=True,text=True)
                self.assertEqual(result.returncode,code,result.stderr)
                manifest=json.loads((out/'run-manifest.json').read_text())
                self.assertEqual(manifest['text_status'],'PASS')
                self.assertEqual(manifest['artifact_checks'][0]['status'],'PASS' if code==0 else 'FAIL')
        finally:
            helper.tearDown()

    def test_real_bilingual_cli_exports_match_declared_contracts(self):
        import copy
        import subprocess
        import sys
        from scripts.tests.test_run_skill_eval_with_evidence import ROOT
        exports=[]
        for lang in ['zh','en']:
            pkg=ROOT/f'skills/{lang}/testing-types/testcase-writer-plus'
            spec=json.loads((pkg/'evals/artifact-contract.json').read_text())['artifacts'][0]
            expected=json.loads((pkg/spec['expected_json']).read_text())
            with tempfile.TemporaryDirectory() as tmp:
                path=Path(tmp)/spec['path'];path.parent.mkdir(parents=True)
                subprocess.run([sys.executable,str(pkg/'scripts/run_writer.py'),'--requirement',str(pkg/'evals/fixtures/artifact/requirement.md'),'--analysis',str(pkg/'evals/fixtures/artifact/analysis.md'),'--output-format','json','--output',str(path)],check=True,capture_output=True)
                actual=json.loads(path.read_text());exports.append(actual)
                import hashlib
                self.assertEqual(len(actual),2)
                for row,label,filename in zip(actual,['requirement','analysis'],['requirement.md','analysis.md']):
                    source=(pkg/'evals/fixtures/artifact'/filename).read_text().strip()
                    digest=hashlib.sha256(source.encode()).hexdigest()
                    self.assertIn(f'{label}:1 SHA-256={digest} version=UNKNOWN',row['备注'])
                    self.assertIn(source.strip(),row['备注'])
                check_artifact(tmp,spec['path'],expected_json=expected)
                self.assertTrue(all(row['状态']=='NOT_ASSESSED' and row['实际结果']=='NOT_RUN' for row in actual))
                wrong=copy.deepcopy(actual);wrong[0]['状态']='PASS';path.write_text(json.dumps(wrong))
                with self.assertRaises(ValueError):check_artifact(tmp,spec['path'],expected_json=expected)
                wrong=copy.deepcopy(actual);wrong[0]['备注']='invented source';path.write_text(json.dumps(wrong))
                with self.assertRaises(ValueError):check_artifact(tmp,spec['path'],expected_json=expected)
        self.assertEqual(*exports)

    def test_effective_cost_facts_and_zero_denominator(self):
        import runpy
        from scripts.tests.test_run_skill_eval_with_evidence import ROOT
        for lang in ['zh','en']:
            for name in ['effective-cost-success','effective-cost-zero']:
                p=ROOT/f'skills/{lang}/testing-types/evaluation-cost-optimization/evals/graders/{name}.py'
                m=runpy.run_path(str(p));expected=m['EXPECTED'];m['grade'](json.dumps(expected),expected)
                case=json.loads((p.parents[1]/'cases'/f'{name}.yaml').read_text())
                fixture=json.loads(case['input']['prompt'].rsplit('\n',1)[1])
                cost=sum({c['id']:c['cents'] for c in fixture['costs']}.values())
                effective={c['test_id'] for c in fixture['generated'] if c.get('approved') is True and c.get('source_id') and c.get('oracle_defined') is True and not c.get('duplicate_of')}
                self.assertEqual(expected['total_cents'],cost)
                self.assertEqual(expected['effective_tests'],len(effective))
                self.assertEqual(expected['cost_per_effective_test_cents'],cost/len(effective) if effective else None)
                for key in expected:
                    with self.assertRaises(ValueError):
                        m['grade'](json.dumps({**expected,key:'wrong'}),expected)
                wrong={**expected,'effective_tests':8}
                with self.assertRaises(ValueError):m['grade'](json.dumps(wrong),expected)

    def test_duplicate_json_fields_cannot_hide_a_false_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp)/'result.json').write_text('{"status":"PASS","status":"NOT_ASSESSED"}')
            with self.assertRaises(ValueError):
                check_artifact(tmp,'result.json',expected_json={'status':'NOT_ASSESSED'})
