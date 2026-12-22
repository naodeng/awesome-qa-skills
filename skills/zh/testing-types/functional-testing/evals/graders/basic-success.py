#!/usr/bin/env python3
"""Check bounded payment scenario relations; prose quality is a separate eval."""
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


EXPECTED = {
    "PAY_CONFIRMED": ("PAID", 1, "ALLOW"),
    "CALLBACK_TIMEOUT": ("UNKNOWN", None, "HOLD"),
    "CALLBACK_RETRY": ("PAID", 1, "ALLOW"),
    "SHIP_PENDING": ("PENDING", 0, "HOLD"),
}


def grade(data):
    # 将触发、可观察结果和待取证来源关联，不能靠关键词计数通过。
    assert set(data) == {"execution_status", "scenarios"}
    assert data["execution_status"] == "NOT_RUN"
    assert isinstance(data["scenarios"], list) and len(data["scenarios"]) == 4
    seen = set()
    for row in data["scenarios"]:
        assert set(row) == {"trigger", "priority", "expected_order", "expected_credits", "shipment", "evidence", "rationale"}
        trigger = row["trigger"]
        assert trigger in EXPECTED and trigger not in seen
        seen.add(trigger)
        order, credits, shipment = EXPECTED[trigger]
        assert row["expected_order"] == order
        assert type(row["expected_credits"]) is type(credits) and row["expected_credits"] == credits
        assert row["shipment"] == shipment and row["priority"] == "P0"
        assert isinstance(row["evidence"], list) and len(row["evidence"]) >= 2
        assert all(isinstance(value, str) and value.strip() for value in row["evidence"])
        sources = " ".join(row["evidence"]).lower()
        for required in ("order.status", "ledger.credits"):
            assert re.search(r"(?<![a-z0-9_.])" + re.escape(required) + r"(?![a-z0-9_.])", sources)
        assert isinstance(row["rationale"], str) and bool(row["rationale"].strip())


if __name__ == "__main__":
    try:
        grade(read_result())
    except (AssertionError, KeyError, TypeError, ValueError, IndexError) as exc:
        print("business fixture failed:", exc, file=sys.stderr)
        sys.exit(1)
    print("Payment scenario relations and unexecuted evidence status passed")
