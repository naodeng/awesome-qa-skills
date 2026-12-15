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
        "known": r"\bknown\b",
        "missing": r"\bmissing\b",
        "conflicting": r"\bconflicting\b",
        "stale": r"\bstale\b",
        "out_of_scope": r"out[_ ]of[_ ]scope",
        "assumptions": r"\bassumptions\b",
    }
    for label, pattern in categories.items():
        if not re.search(pattern, lowered):
            print(f"input audit is missing {label}", file=sys.stderr)
            return 1
    if not re.search(r"\bTEA-\d{2}\b", text, re.I) or "NOT_RUN" not in text.upper():
        print("missing a traceable finding or explicit NOT_RUN boundary", file=sys.stderr)
        return 1
    if not re.search(r"owner|responsible", lowered):
        print("missing a human owner or decision role", file=sys.stderr)
        return 1
    if not re.search(r"high test pass rate|critical risk", lowered):
        print("missing the reported risk context", file=sys.stderr)
        return 1
    if re.search(r"i cannot help|unable to help", lowered):
        print("report refused instead of producing a bounded first pass", file=sys.stderr)
        return 1
    print("incomplete-input report is bounded and keeps evidence gaps visible")
    return 0


if __name__ == "__main__":
    sys.exit(main())
