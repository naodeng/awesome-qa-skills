#!/usr/bin/env python3
"""Grade explicit source relationships for one bounded synthetic snapshot."""
import json
import os
import re
import sys


EXPECTED = {'missing_scenarios': ['insufficient_balance'], 'vague_oracles': ['T2'], 'priority_requirements': ['REQ1', 'REQ2'], 'required_observables': ['balance', 'ledger.credits'], 'execution_status': 'NOT_RUN', 'negative_balance': 2, 'negative_spend': 3, 'negative_submit': 'REJECT', 'retry_ledger_credits': 1, 'fixture_id': 'BASIC-testcase-writer-plus'}


def unique_object(pairs):
    # 重复字段必须失败，不能静默覆盖矛盾判定。
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError('duplicate field')
        data[key] = value
    return data


def grade(text, expected):
    # 完整解析响应，禁止在回显或额外成功声明中搜索答案片段。
    block = re.fullmatch(r'```json\s*([\s\S]*?)```', text.strip())
    data = json.loads(block.group(1) if block else text, object_pairs_hook=unique_object)
    if type(data) is not dict or set(data) != set(expected):
        raise ValueError('unexpected fields')
    for key, value in expected.items():
        actual = data[key]
        if type(actual) is not type(value):
            raise ValueError('wrong type: ' + key)
        if isinstance(value, list):
            if not all(type(x) is str for x in actual) or len(set(actual)) != len(actual) or set(actual) != set(value):
                raise ValueError('wrong sources: ' + key)
        elif actual != value:
            raise ValueError('wrong decision: ' + key)


if __name__ == '__main__':
    try:
        if os.environ.get('EVAL_EXIT_CODE') != '0':
            raise ValueError('engine failed')
        expected = EXPECTED
        grade(os.environ.get('EVAL_FINAL_MESSAGE', ''), expected)
    except (OSError, ValueError, TypeError) as error:
        print(str(error), file=sys.stderr)
        sys.exit(1)
    print('Source relationships and action boundaries passed')
