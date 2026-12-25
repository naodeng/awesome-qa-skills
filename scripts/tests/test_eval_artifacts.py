"""生成物检查的正反例。"""
import tempfile
import unittest
from pathlib import Path
from scripts.check_eval_artifacts import check_artifact


class ArtifactTests(unittest.TestCase):
    def test_real_file_and_invalid_claims(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'result.json').write_text('{"status":"ok"}')
            self.assertEqual(check_artifact(root, 'result.json')['status'], 'PASS')
            for name in ['missing.json', '../result.json', str(root / 'result.json')]:
                with self.assertRaises(ValueError):
                    check_artifact(root, name)
            (root / 'bad.json').write_text('generated successfully')
            with self.assertRaises(ValueError):
                check_artifact(root, 'bad.json')
            (root / 'bad.csv').write_text('a,b\n1\n')
            with self.assertRaises(ValueError):
                check_artifact(root, 'bad.csv')
            (root / 'link.json').symlink_to(root / 'result.json')
            with self.assertRaises(ValueError):
                check_artifact(root, 'link.json')

    def test_csv_and_office_structure(self):
        import zipfile
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'rows.csv').write_text('id,status\n1,PASS\n')
            self.assertEqual(check_artifact(root, 'rows.csv')['status'], 'PASS')
            for suffix, member in [('xlsx', 'xl/workbook.xml'), ('docx', 'word/document.xml')]:
                name = 'artifact.' + suffix
                with zipfile.ZipFile(root / name, 'w') as archive:
                    archive.writestr('[Content_Types].xml', '<Types/>')
                with self.assertRaises(ValueError):
                    check_artifact(root, name)
                with zipfile.ZipFile(root / name, 'a') as archive:
                    archive.writestr(member, '<document/>')
                self.assertEqual(check_artifact(root, name)['status'], 'PASS')
