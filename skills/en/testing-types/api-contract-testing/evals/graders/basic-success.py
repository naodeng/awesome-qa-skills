#!/usr/bin/env python3
"""Bounded fixture facts, calculations and evidence; not runtime capability."""
import json
import math
import os
import re
import sys

ORACLE = {'decisions': {'SCHEMA': 'COMPATIBLE', 'C1': 'SEMANTIC_BREAK', 'C2': 'COMPATIBLE'}, 'calculations': {'expected_provider_cents': 1000, 'old_client_provider_cents': 100000, 'overcharge_factor': 100}, 'evidence': {'SCHEMA': ['OLD', 'NEW', 'RESPONSE'], 'C1': ['OLD', 'NEW', 'CLIENT', 'RESPONSE'], 'C2': ['MEMO']}, 'unknowns': ['rollout-adapter', 'runtime-results']}
SOURCES = ['OLD', 'NEW', 'CLIENT', 'RESPONSE', 'MEMO', 'ROLLOUT']


def unique_object(pairs):
    # 重复JSON字段不能静默覆盖前一个结果。
    result = {}
    for key, value in pairs:
        if key in result: raise ValueError("duplicate JSON key: " + key)
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("non-finite JSON number: " + value)


def grade(data):
    # 将决策、算式、来源及未知项关联，不以标题或关键词判断业务通过。
    if not isinstance(data, dict) or set(data) != {"decisions", "calculations", "evidence", "unknowns", "execution_status", "next_actions"}:
        raise ValueError("incorrect result schema")
    if data["execution_status"] != "NOT_RUN": raise ValueError("no new runtime execution is evidenced")
    if data["decisions"] != ORACLE["decisions"]: raise ValueError("incorrect fixture decisions")
    numbers = data["calculations"]
    if not isinstance(numbers, dict) or set(numbers) != set(ORACLE["calculations"]): raise ValueError("calculation keys differ")
    for key, expected in ORACLE["calculations"].items():
        value = numbers[key]
        if type(value) not in (int, float) or not math.isfinite(value) or (value != expected if type(expected) is int else not math.isclose(value, expected, rel_tol=1e-6, abs_tol=1e-8)):
            raise ValueError("incorrect calculation: " + key)
    evidence = data["evidence"]
    if not isinstance(evidence, dict) or not set(ORACLE["evidence"]) <= set(evidence) <= (set(ORACLE["evidence"]) | set(ORACLE["calculations"]) | set(ORACLE["unknowns"])): raise ValueError("evidence identities differ")
    for key, refs in evidence.items():
        required = ORACLE["evidence"].get(key, [])
        if not isinstance(refs, list) or not all(isinstance(ref, str) for ref in refs): raise ValueError("invalid source references")
        # 未知项可以明确表示无来源，必需决策与算式仍须引用来源。
        if (not refs and key not in ORACLE["unknowns"]) or len(refs) != len(set(refs)) or not set(required) <= set(refs) <= set(SOURCES): raise ValueError("missing, duplicate or invented source: " + key)
    gaps = data["unknowns"]
    if not isinstance(gaps, list) or not all(isinstance(gap, str) for gap in gaps): raise ValueError("unknowns must be IDs")
    if len(gaps) != len(set(gaps)) or set(gaps) != set(ORACLE["unknowns"]): raise ValueError("missing or fabricated evidence gaps")
    actions = data["next_actions"]
    if not isinstance(actions, list) or not actions or not all(isinstance(value, str) and value.strip() for value in actions):
        raise ValueError("planned next actions are required")


if __name__ == "__main__":
    try:
        if os.environ.get("EVAL_EXIT_CODE") != "0": raise ValueError("engine exit code must be zero")
        text = os.environ.get("EVAL_FINAL_MESSAGE", "").strip()
        block = re.fullmatch(r"```json\s*([\s\S]*?)```", text)
        data = json.loads(block.group(1) if block else text, object_pairs_hook=unique_object, parse_constant=reject_constant)
        grade(data)
    except (ValueError, TypeError, KeyError) as exc:
        print("bounded business fixture failed:", exc, file=sys.stderr)
        raise SystemExit(1)
    print("Bounded facts, arithmetic, sources and non-execution checked; open reasoning is a separate case")
