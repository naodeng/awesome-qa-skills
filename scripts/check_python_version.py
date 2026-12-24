#!/usr/bin/env python3
"""Reject unsupported interpreters before importing repository validation code."""
import sys


def main():
    # 只用旧版 Python 可解析的标准库语法，先给明确诊断再退出。
    if sys.version_info[:2] < (3, 12):
        print("Python >=3.12 is required / 需要 Python >=3.12; detected " +
              ".".join(str(x) for x in sys.version_info[:3]), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
