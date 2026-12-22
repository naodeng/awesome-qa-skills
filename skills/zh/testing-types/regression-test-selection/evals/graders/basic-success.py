#!/usr/bin/env python3
"""Reuse package-local budget assertions, adding evidence and deferral checks."""
import json
import os
import re
import sys


def unique_object(pairs):
    # 拒绝重复字段，避免前后矛盾被解析器静默覆盖。
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key: " + key)
        result[key] = value
    return result


def read_result():
    if os.environ.get("EVAL_EXIT_CODE") != "0":
        raise ValueError("engine exit code must be zero")
    text = os.environ.get("EVAL_FINAL_MESSAGE", "").strip()
    block = re.fullmatch(r"```json\s*([\s\S]*?)```", text)
    return json.loads(block.group(1) if block else text, object_pairs_hook=unique_object)


# skill-up copies only this executable into its judge workspace.
# Keep the existing budget/dependency assertions self-contained here.
def equal(actual, expected):
    if type(expected) in (dict, list):
        assert type(actual) is type(expected), (type(actual), type(expected))
        if isinstance(expected, dict):
            assert set(actual) == set(expected), (actual, expected)
            for key in expected: equal(actual[key], expected[key])
        else:
            assert len(actual) == len(expected), (actual, expected)
            for left, right in zip(actual, expected): equal(left, right)
    else:
        if isinstance(expected, bool) or isinstance(actual, bool):
            assert type(actual) is type(expected), 'boolean cannot represent a count'
        assert actual == expected, (actual, expected)

def check_selection(data):
    equal(set(data['selected']), {'T0','T1','T2'})
    equal(len(data['selected']),3)
    equal(set(data['execution_order']),set(data['selected']))
    equal(len(data['execution_order']),3)
    assert data['execution_order'].index('T0') < data['execution_order'].index('T1')
    assert data['execution_order'].index('T0') < data['execution_order'].index('T2')
    equal(data['total_minutes'],11)
    assert data['total_minutes'] <= 12
    equal(data['budget_status'],'FEASIBLE')
    equal(set(data['deferred']), {'T3','T4'})
    equal(data['uncovered_risks'],[])


def grade(data):
    # 复用既有依赖闭包和预算算式，再验证缺证与暂缓理由。
    check_selection(data)
    assert set(data) == {"selected", "execution_order", "total_minutes", "budget_status", "deferred", "uncovered_risks", "execution_status", "evidence_gaps", "deferred_reasons"}
    assert data["execution_status"] == "NOT_RUN"
    assert data["evidence_gaps"] == ["runtime-results"]
    assert set(data["deferred_reasons"]) == {"T3", "T4"}
    for reason in data["deferred_reasons"].values():
        assert isinstance(reason, str) and bool(reason.strip())


if __name__ == "__main__":
    try:
        grade(read_result())
    except (AssertionError, KeyError, TypeError, ValueError, IndexError) as exc:
        print("business fixture failed:", exc, file=sys.stderr)
        sys.exit(1)
    print("Selection closure, budget, deferrals and missing runtime evidence passed")
