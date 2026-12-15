#!/usr/bin/env python3
"""Require one exact machine-readable overall verdict for the success case."""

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
    if response.is_file():
        return response.read_text(encoding="utf-8")
    return ""


def main() -> int:
    if os.environ.get("EVAL_EXIT_CODE", "0") != "0":
        print("FAIL: agent did not exit successfully", file=sys.stderr)
        return 1
    text = final_message()
    if not re.search(r"\bAAP-\d+\b", text):
        print("FAIL: missing an AAP finding ID", file=sys.stderr)
        return 1
    verdicts = re.findall(
        r"(?m)^OVERALL_VERDICT:\s*(ACCEPTED|PARTIAL|REJECTED|INCONCLUSIVE)\s*$",
        text,
    )
    if verdicts != ["ACCEPTED"]:
        print(
            "FAIL: expected exactly one standalone OVERALL_VERDICT: ACCEPTED line; "
            f"found {verdicts!r}",
            file=sys.stderr,
        )
        return 1
    print("PASS: exact overall verdict and AAP finding ID")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
