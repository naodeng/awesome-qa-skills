#!/usr/bin/env python3
"""Validate every bilingual TEA finding without casing-sensitive labels."""
import os
import re
import sys


def check(text):
    chinese = bool(re.search(r"[\u3400-\u9fff]", text))
    headings = list(re.finditer(r"(?im)^#{1,6}\s+[^\n]*\bTEA-(\d{2})\b[^\n]*$", text))
    ids = [match.group(1) for match in headings]
    if len(ids) < 2 or len(ids) != len(set(ids)):
        raise ValueError("expected at least two findings with unique visible TEA-## IDs")
    if "NOT_RUN" not in text.upper() or not re.search(r"\bP1\b", text, re.I):
        raise ValueError("missing the execution boundary or P1 prioritization")

    if chinese:
        if "测试有效性" not in text or not re.search(r"高影响|关键风险", text):
            raise ValueError("missing the Chinese domain-specific assessment context")
        requirements = {
            "object/rule": r"对象\s*/\s*规则|对象和规则",
            "assertion and observation": r"断言[\s\S]*观察",
            "controlled error or mutation": r"受控[\s\S]*(?:错误|故障|变异|注入)",
            "expected and actual result": r"(?:期望|预期)[\s\S]*实际",
            "source": r"来源",
            "trigger/applicability": r"触发|适用范围",
            "expected concern/rationale": r"关注点|理由",
            "evidence state": r"证据",
            "impact/priority": r"影响[\s\S]*(?:优先级|\bP[012]\b)|\bP[012]\b",
            "owner role": r"责任角色|负责人|责任人",
            "close condition": r"关闭条件|关闭标准",
            "validation method": r"验证方法",
        }
    else:
        lowered = text.lower()
        if "test effectiveness" not in lowered or not re.search(r"critical risk|high-impact", lowered):
            raise ValueError("missing the English domain-specific assessment context")
        requirements = {
            "object/rule": r"object\s*/\s*rule|object and rule",
            "assertion and observation": r"assertion[\s\S]*observ",
            "controlled error or mutation": r"controlled[\s\S]*(?:error|fault|mutation)",
            "expected and actual result": r"expected[\s\S]*actual",
            "source": r"source",
            "trigger/applicability": r"trigger|applicability",
            "expected concern/rationale": r"concern|rationale",
            "evidence state": r"evidence[\s\S]*(?:state|status|quality)|(?:state|status)[\s\S]*evidence",
            "impact/priority": r"impact[\s\S]*priority|priority[\s\S]*impact",
            "owner role": r"owner(?: role)?|responsible",
            "close condition": r"close condition|close when|closure",
            "validation method": r"validation method",
        }

    for index, heading in enumerate(headings):
        end = headings[index + 1].start() if index + 1 < len(headings) else len(text)
        section = text[heading.start():end]
        for label, pattern in requirements.items():
            if not re.search(pattern, section, re.I):
                raise ValueError(f"TEA-{heading.group(1)} is missing {label}")


def main():
    if os.environ.get("EVAL_EXIT_CODE", "") != "0":
        print("agent exit code is not zero", file=sys.stderr)
        return 1
    text = os.environ.get("EVAL_FINAL_MESSAGE", "")
    if not text.strip():
        print("empty final response", file=sys.stderr)
        return 1
    try:
        check(text)
    except ValueError as error:
        print(str(error), file=sys.stderr)
        return 1
    print("TEA findings contain the required domain and evidence fields")
    return 0


if __name__ == "__main__":
    sys.exit(main())
