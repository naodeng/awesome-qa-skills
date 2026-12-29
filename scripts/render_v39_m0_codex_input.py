#!/usr/bin/env python3
"""Render the recorded M0 Codex spike input without calling an external service."""

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INPUTS = ROOT / "scripts/tests/fixtures/v39-m0/codex-inputs.json"


def render(case):
    skill = case["skill"]
    package = ROOT / "skills/en/testing-types" / skill
    entry = (package / "SKILL.md").read_text(encoding="utf-8")
    prompt = (package / "prompts" / f"{skill}.md").read_text(encoding="utf-8")
    return (
        "Apply the following Skill to the supplied synthetic material only. "
        "Do not use tools or access other files. Report the verdict with evidence and limits.\n\n"
        f"Skill:\n{entry}\n\nMain prompt:\n{prompt}\n\nInput:\n{case['input']}\n"
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case_id")
    args = parser.parse_args()
    cases = json.loads(INPUTS.read_text(encoding="utf-8"))
    case = next((item for item in cases if item["id"] == args.case_id), None)
    if case is None:
        parser.error("Unknown case ID")
    print(render(case), end="")


if __name__ == "__main__":
    main()
