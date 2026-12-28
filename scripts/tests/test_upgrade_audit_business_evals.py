"""Maintenance generation must preserve prior evidence and bilingual indexes."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import yaml

ROOT = Path(__file__).resolve().parents[2]


class AuditGenerationSafetyTests(unittest.TestCase):
    def setUp(self):
        self.temporary=tempfile.TemporaryDirectory();self.addCleanup(self.temporary.cleanup)
        self.root=Path(self.temporary.name)
        for folder in ("scripts/tests/fixtures","docs/governance","evidence/skill-quality/2026-12-20-v22-business-batches"):
            (self.root/folder).mkdir(parents=True)
        for script in ("upgrade_audit_business_evals.py","run_skill_eval_with_evidence.py"):
            shutil.copy2(ROOT/"scripts"/script,self.root/"scripts"/script)
        data=json.loads((ROOT/"scripts/tests/fixtures/audit-business-fixtures-v22.json").read_text())
        data["fixtures"]=[row for row in data["fixtures"] if row["skill"]=="production-verification"]
        (self.root/"scripts/tests/fixtures/audit-business-fixtures-v22.json").write_text(json.dumps(data))
        for language in ("zh","en"):
            source=ROOT/"skills"/language/"testing-types/production-verification"
            target=self.root/"skills"/language/"testing-types/production-verification"
            shutil.copytree(source,target,ignore=shutil.ignore_patterns("__pycache__","*.pyc"))
        for filename in ("SKILL_VERSION_HISTORY.md","SKILL_VERSION_HISTORY_EN.md"):
            (self.root/"docs/governance"/filename).write_text("# History\n\n## Earlier\n")
        self.evidence=self.root/"evidence/skill-quality/2026-12-20-v22-business-batches/batch-1.json"
        self.evidence.write_text('{"status":"OFFLINE_PASS","marker":"preserve"}\n')

    def run_generator(self):
        return subprocess.run([sys.executable,str(self.root/"scripts/upgrade_audit_business_evals.py"),"--batch","1"],capture_output=True,text=True)

    def test_unchanged_rerun_preserves_existing_evidence(self):
        before=self.evidence.read_bytes();result=self.run_generator()
        self.assertEqual(result.returncode,0,result.stderr)
        self.assertEqual(self.evidence.read_bytes(),before)
        self.assertEqual(len(list(self.evidence.parent.glob("batch-1*.json"))),1)

    def test_missing_case_index_is_repaired_with_bilingual_version_alignment(self):
        base=self.root/"skills/zh/testing-types/production-verification"
        p=base/"evals/eval.yaml";d=yaml.safe_load(p.read_text());d["cases"]["files"].remove("evals/cases/basic-success-semantic.yaml");p.write_text(yaml.safe_dump(d))
        before=self.evidence.read_bytes();result=self.run_generator()
        self.assertEqual(result.returncode,0,result.stderr)
        config=yaml.safe_load(p.read_text());self.assertIn("evals/cases/basic-success-semantic.yaml",config["cases"]["files"])
        versions=[yaml.safe_load((self.root/"skills"/language/"testing-types/production-verification/SKILL.md").read_text().split("---",2)[1])["metadata"]["version"] for language in ("zh","en")]
        self.assertEqual(versions[0],versions[1]);self.assertEqual(self.evidence.read_bytes(),before)
        self.assertEqual(len(list(self.evidence.parent.glob("batch-1*.json"))),2)
