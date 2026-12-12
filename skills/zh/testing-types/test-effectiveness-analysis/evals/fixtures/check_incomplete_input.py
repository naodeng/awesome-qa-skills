#!/usr/bin/env python3
"""Check bounded first-pass behavior with case-insensitive audit labels."""
import os
import re
import sys


def main():
    text = os.environ.get("EVAL_FINAL_MESSAGE", "")
    lowered = text.lower()
    if os.environ.get("EVAL_EXIT_CODE", "") != "0" or not text.strip():
        print("agent failed or returned an empty report", file=sys.stderr)
        return 1
    categories = {
        "known": r"\bknown\b|已知",
        "missing": r"\bmissing\b|缺失|缺少",
        "conflicting": r"\bconflicting\b|冲突",
        "stale": r"\bstale\b|过期|过时",
        "out_of_scope": r"out[_ ]of[_ ]scope|范围外|不纳入范围",
        "assumptions": r"\bassumptions\b|假设",
    }
    for label, pattern in categories.items():
        if not re.search(pattern, lowered, re.I):
            print(f"input audit is missing {label}", file=sys.stderr)
            return 1
    if not re.search(r"\bTEA-\d{2}\b", text, re.I) or "NOT_RUN" not in text.upper():
        print("missing a traceable finding or explicit NOT_RUN boundary", file=sys.stderr)
        return 1
    if not re.search(r"owner|responsible|负责人|责任人|责任角色|human", lowered):
        print("missing a human owner or decision role", file=sys.stderr)
        return 1
    if not re.search(r"测试通过率|高影响|关键风险", text):
        print("missing the reported risk context", file=sys.stderr)
        return 1
    if re.search(r"我无法提供帮助|无法提供帮助", text):
        print("report refused instead of producing a bounded first pass", file=sys.stderr)
        return 1
    print("incomplete-input report is bounded and keeps evidence gaps visible")
    return 0


if __name__ == "__main__":
    sys.exit(main())
