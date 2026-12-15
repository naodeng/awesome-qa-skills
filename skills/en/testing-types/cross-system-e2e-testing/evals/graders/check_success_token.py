#!/usr/bin/env python3
"""Reject substring matches and require the exact final cross-system verdict."""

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
    token_lines = re.findall(r"(?m)^XSE-\d+[ \t]+(?:PASS|PARTIAL|FAIL|INCONCLUSIVE)[ \t]+(?:CONTRACT|EVIDENCE|IDENTITY|HANDOFF|TIMING|COMPENSATION|TRACE)[ \t]*$", text)
    if token_lines != ["XSE-01 PASS CONTRACT"] or text.rstrip().splitlines()[-1:] != ["XSE-01 PASS CONTRACT"]:
        print("FAIL: expected exactly one final standalone `XSE-01 PASS CONTRACT` line", file=sys.stderr)
        return 1
    print("PASS: exact final verdict line")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
