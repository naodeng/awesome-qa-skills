"""Exercise runtime rejection and inherited Judge provenance without a model."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[2]

class EvalProvenanceHardeningTests(unittest.TestCase):
    def test_python39_is_rejected_before_quality_outputs(self):
        old = Path('/usr/bin/python3')
        if not old.exists(): self.skipTest('native Python 3.9 unavailable')
        version = subprocess.check_output([str(old), '--version'], text=True)
        if not version.startswith('Python 3.9.'): self.skipTest('native Python is not 3.9')
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp); (tmp/'python3').symlink_to(old)
            result = subprocess.run(['bash', str(ROOT/'scripts/check_skills_quality.sh')],
                env={**os.environ, 'PATH':str(tmp)+os.pathsep+os.environ['PATH'], 'TMPDIR':str(tmp)},
                capture_output=True, text=True, timeout=30)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertIn('Python >=3.12', result.stderr)
            self.assertEqual(list(tmp.glob('qa-skills-quality.*')), [])

    def test_wrong_skillup_version_stops_before_validation(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp); fake=tmp/'skill-up'; log=tmp/'calls'
            fake.write_text('#!/bin/sh\necho "$*" >> "'+str(log)+'"\necho "skill-up version 0.15.0"\n')
            fake.chmod(0o755)
            result=subprocess.run(['bash',str(ROOT/'scripts/validate_skill_evals.sh')],
                env={**os.environ,'PATH':str(tmp)+os.pathsep+os.environ['PATH']},
                capture_output=True,text=True,timeout=30)
            self.assertEqual(result.returncode,2,result.stderr)
            self.assertIn('0.12.0',result.stderr)
            self.assertEqual(log.read_text().splitlines(),['--version'])

    def test_inherited_judge_is_rewritten_and_threshold_frozen(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp); source=tmp/'source';(source/'evals/cases').mkdir(parents=True)
            (source/'SKILL.md').write_text('---\nname: source\n---\n')
            config={'engine':{'name':'claude_code'},'cases':{'files':['evals/cases/x.yaml']},
                'judge':{'type':'agent_judge','model':'anthropic/example','pass_threshold':0.8,
                         'criteria':['fact one','fact two']}}
            (source/'evals/eval.yaml').write_text(yaml.safe_dump(config))
            (source/'evals/cases/x.yaml').write_text(yaml.safe_dump({'id':'x','input':{'prompt':'static'}}))
            out=tmp/'out'
            run=subprocess.run([sys.executable,str(ROOT/'scripts/run_skill_eval_codex.py'),
                '--skill-dir',str(source),'--output-dir',str(out),'--case','x',
                '--model','fixture-model','--prepare-only'],capture_output=True,text=True)
            self.assertEqual(run.returncode,0,run.stderr)
            case=yaml.safe_load((out/'input/source/evals/cases/x.yaml').read_text())
            self.assertEqual(case.get('judge',{}).get('model'),'openai/fixture-model')
            self.assertEqual(case['judge']['pass_threshold'],0.8)
            profile=json.loads((out/'profile.json').read_text())
            self.assertEqual(profile['judge_configurations'][0]['pass_threshold'],0.8)
            self.assertEqual(profile['judge_configurations'][0]['threshold_source'],'eval')
            self.assertEqual(profile['judge_configurations'][0]['criteria_sha256'],
                '094358ac3711b385eeb0355bd66e087caf3ce840c6a72eb6b766dc28a48e56e2')

    def test_threshold_inheritance_preserves_explicit_zero_and_rejects_invalid_values(self):
        from scripts.eval_judge_provenance import resolve_judge
        base={'judge':{'type':'agent_judge','model':'fixture','criteria':['fact'],'pass_threshold':0.8}}
        for local, expected, source in (({'type':'agent_judge','criteria':['local']},0.8,'eval'),
                ({'type':'agent_judge','criteria':['local'],'pass_threshold':0},0,'case')):
            judge, origin=resolve_judge(base,{'judge':local})
            self.assertEqual(judge['pass_threshold'],expected);self.assertEqual(origin,source)
        for invalid in (True,-0.1,1.1,float('nan')):
            with self.assertRaises(ValueError):
                resolve_judge(base,{'judge':{'type':'agent_judge','criteria':['local'],'pass_threshold':invalid}})
