#!/usr/bin/env python3
"""Require one exact SUFFICIENT overall verdict for the success case."""

import os
from pathlib import Path
import re
import sys


def final_message() -> str:
    message = os.environ.get("EVAL_FINAL_MESSAGE", "")
    if message:
        return message
    transcript = os.environ.get("EVAL_TRANSCRIPT_PATH", "")
    if transcript and Path(transcript).is_file():
        return Path(transcript).read_text(encoding="utf-8")
    response = Path("outputs/response.md")
    return response.read_text(encoding="utf-8") if response.is_file() else ""


def main() -> int:
    if os.environ.get("EVAL_EXIT_CODE", "0") != "0":
        print("FAIL: agent did not exit successfully", file=sys.stderr)
        return 1
    text = final_message()
    if not re.search(r"\bASG-\d+\b", text):
        print("FAIL: missing an ASG scenario ID", file=sys.stderr)
        return 1
    verdicts = re.findall(r"(?m)^OVERALL_VERDICT:\s*(SUFFICIENT|PARTIAL|INSUFFICIENT|INCONCLUSIVE)\s*$", text)
    if verdicts != ["SUFFICIENT"]:
        print(f"FAIL: expected exactly one standalone OVERALL_VERDICT: SUFFICIENT line; found {verdicts!r}", file=sys.stderr)
        return 1
    print("PASS: exact overall verdict and ASG scenario ID")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
