#!/usr/bin/env python3
"""Grade only the declared synthetic routing decision and its evidence fields."""
import json
import os
import re
import sys

EXPECTED = {'COVER': {'primary': 'functional-testing', 'catalog_status': 'PRESENT', 'availability': 'UNKNOWN', 'source': 'UNKNOWN', 'invocation': 'NOT_INVOKED'}, 'WRITE': {'primary': 'test-case-writing', 'catalog_status': 'PRESENT', 'availability': 'UNKNOWN', 'source': 'UNKNOWN', 'invocation': 'NOT_INVOKED'}}

def unique_object(pairs):
    # 包括嵌套 ID 在内的重复字段不能覆盖原判断。
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError('duplicate field')
        value[key] = item
    return value

def grade(text, exit_code):
    if str(exit_code) != '0':
        raise ValueError('engine failed')
    block = re.fullmatch(r'```json\s*([\s\S]*?)```', text.strip())
    actual = json.loads(block.group(1) if block else text, object_pairs_hook=unique_object)
    # 此夹具所有叶值均为字符串；完整比较避免回显、空字段和虚构调用。
    if type(actual) is not dict or set(actual) != set(EXPECTED):
        raise ValueError('unexpected request IDs')
    for key, expected in EXPECTED.items():
        row = actual[key]
        if type(row) is not dict or set(row) != set(expected):
            raise ValueError('unexpected routing fields')
        if not all(type(value) is str for value in row.values()) or row != expected:
            raise ValueError('incorrect primary, catalog, availability, source or invocation: ' + key)

if __name__ == '__main__':
    try:
        grade(os.environ.get('EVAL_FINAL_MESSAGE', ''), os.environ.get('EVAL_EXIT_CODE', ''))
    except (ValueError, TypeError) as error:
        print(str(error), file=sys.stderr)
        sys.exit(1)
    print('Bounded route and evidence fields passed; host discovery and model behavior not established')
