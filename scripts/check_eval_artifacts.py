#!/usr/bin/env python3
"""离线检查评测生成物，路径必须位于指定工作区内。"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import zipfile


def check_artifact(workspace, relative):
    """核验实际文件及其基本格式，返回可追溯结果。"""
    root = Path(workspace).resolve()
    target = root / relative
    if Path(relative).is_absolute() or '..' in Path(relative).parts or target.is_symlink():
        raise ValueError('Artifact requires a relative path without traversal or symlinks')
    target = target.resolve()
    if not target.is_relative_to(root) or not target.is_file():
        raise ValueError('Artifact is missing or outside workspace')
    data = target.read_bytes()
    if not data:
        raise ValueError('Artifact is empty')
    suffix = target.suffix.lower()
    if suffix == '.json':
        json.loads(data)
    elif suffix == '.csv':
        rows = list(csv.reader(io.StringIO(data.decode('utf-8-sig')), strict=True))
        if len(rows) < 2 or not rows[0] or any(len(r) != len(rows[0]) for r in rows):
            raise ValueError('CSV requires a header and rectangular data rows')
    elif suffix in ('.docx', '.xlsx'):
        required = 'word/document.xml' if suffix == '.docx' else 'xl/workbook.xml'
        with zipfile.ZipFile(target) as archive:
            if archive.testzip() or not {'[Content_Types].xml', required}.issubset(archive.namelist()):
                raise ValueError('Invalid Office archive')
            import xml.etree.ElementTree as ET
            for name in ('[Content_Types].xml', required):
                ET.fromstring(archive.read(name))
    else:
        raise ValueError('Unsupported artifact format')
    return {'path': relative, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
            'status': 'PASS', 'scope': 'file existence and basic structure; business semantics unverified'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace', required=True)
    parser.add_argument('paths', nargs='+')
    args = parser.parse_args()
    print(json.dumps([check_artifact(args.workspace, p) for p in args.paths], indent=2))
