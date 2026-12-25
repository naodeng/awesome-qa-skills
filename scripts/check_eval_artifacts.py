#!/usr/bin/env python3
"""离线检查评测生成物，路径必须位于指定工作区内。"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import zipfile


def unique_json_object(pairs):
    """拒绝生成物中的重复字段，避免矛盾状态被静默覆盖。"""
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('Duplicate JSON field: ' + key)
        result[key] = value
    return result


def check_artifact(workspace, relative, expected_json=None):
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
        decoded_json = json.loads(data, object_pairs_hook=unique_json_object)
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
    if expected_json is not None:
        if suffix != '.json':
            raise ValueError('Expected JSON contract requires a JSON artifact')
        # 序列化比较同时保留类型、数组顺序和完整字段，禁止 True 冒充 1。
        actual = decoded_json
        if json.dumps(actual, sort_keys=True, ensure_ascii=False) != json.dumps(expected_json, sort_keys=True, ensure_ascii=False):
            raise ValueError('Artifact content differs from the declared JSON contract')
    return {'contract': 'exact_json' if expected_json is not None else 'basic_structure', 'path': relative, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
            'status': 'PASS', 'scope': 'declared JSON content only; overall business acceptance unverified' if expected_json is not None else 'file existence and basic structure; business semantics unverified'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workspace', required=True)
    parser.add_argument('paths', nargs='+')
    args = parser.parse_args()
    print(json.dumps([check_artifact(args.workspace, p) for p in args.paths], indent=2))
