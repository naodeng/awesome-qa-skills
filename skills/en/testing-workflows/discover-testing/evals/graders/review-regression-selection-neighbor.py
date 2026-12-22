#!/usr/bin/env python3
"""Validate this fixture's routing decision and trusted host evidence only."""
import os
import sys

EXPECTED = ('ROUTE', 'regression-test-selection', 'INSTALLED', 'host-inventory', 'H1', 'NOT_INVOKED')


def grade(text, exit_code):
    # 校验路由、宿主状态、来源与未调用声明，不能用非空字符串替代事实。
    if str(exit_code) != "0":
        raise ValueError("engine did not exit successfully")
    rows = []
    for line in text.splitlines():
        cells = [cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]
        if cells[0] == "ROUTE":
            rows.append(cells)
    if len(rows) != 1 or tuple(rows[0]) != EXPECTED:
        raise ValueError("Missing, duplicate or incorrect route/status/source/evidence/invocation")


if __name__ == "__main__":
    try:
        grade(os.environ.get("EVAL_FINAL_MESSAGE", ""), os.environ.get("EVAL_EXIT_CODE", ""))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
    print("Fixture route and availability passed; semantic explanation requires separate review")
