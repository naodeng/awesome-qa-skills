"""核验历史流程入口、阶段合同及有界判分的正反例。"""
import copy
import json
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[2]


class WorkflowTemplateCoverageTests(unittest.TestCase):
    def test_bilingual_packages_and_stage_handoffs(self):
        mapping = json.loads((ROOT / 'scripts/tests/fixtures/workflows/workflow-template-coverage.json').read_text())
        self.assertEqual(len(mapping['mapping']), 10)
        for row in mapping['mapping']:
            for lang in ['zh', 'en']:
                root = ROOT / f'skills/{lang}/testing-workflows' / row['workflow']
                workflow = json.loads((root / 'workflow.yaml').read_text())
                self.assertEqual(workflow['id'], row['workflow'])
                self.assertEqual(len(workflow['steps']), 5)
                for i, stage in enumerate(workflow['steps']):
                    self.assertEqual(stage['depends_on'], [] if i == 0 else [f'stage-{i}'])
                    self.assertTrue((root / stage['prompt']).is_file())
                    self.assertEqual(stage['on_failure'], 'stop')

    def test_each_grader_accepts_facts_and_rejects_echo_mutations(self):
        mapping = json.loads((ROOT / 'scripts/tests/fixtures/workflows/workflow-template-coverage.json').read_text())
        for row in mapping['mapping']:
            for lang in ['zh', 'en']:
                root = ROOT / f'skills/{lang}/testing-workflows' / row['workflow']
                for path in (root / 'evals/graders').glob('*.py'):
                    grader = runpy.run_path(str(path))
                    expected = grader['EXPECTED']
                    grader['grade'](json.dumps(expected), expected)
                    for key in expected:
                        bad = copy.deepcopy(expected)
                        bad[key] = 'wrong' if not isinstance(bad[key], list) else ['fabricated']
                        with self.assertRaises((ValueError, TypeError)):
                            grader['grade'](json.dumps(bad), expected)
                    case = json.loads((root / 'evals/cases' / (path.stem + '.yaml')).read_text())
                    with self.assertRaises(ValueError):
                        grader['grade'](case['input']['prompt'], expected)
                    with self.assertRaises(ValueError):
                        grader['grade'](json.dumps(expected) + '\nAll tests passed.', expected)
