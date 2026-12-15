#!/usr/bin/env python3
"""Require one exact standalone tool-selection verdict for the success case."""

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
    verdicts = re.findall(
        r"(?m)^TSE-01[ \t]+(APPROPRIATE|PARTIAL|INAPPROPRIATE|INCONCLUSIVE)[ \t]*$",
        final_message(),
    )
    if verdicts != ["APPROPRIATE"]:
        print(
            "FAIL: expected exactly one standalone 'TSE-01 APPROPRIATE' line; "
            f"found {verdicts!r}",
            file=sys.stderr,
        )
        return 1
    print("PASS: exact standalone TSE-01 verdict")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
