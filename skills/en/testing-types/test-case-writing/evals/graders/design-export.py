"""Check the R7 fixture as exported JSON, without a model judge."""
import json
import os
import sys


def distinct_fields(pairs):
    record = dict(pairs)
    if len(record) != len(pairs):
        raise ValueError("duplicate JSON field")
    return record


def grade(text, exit_code):
    if str(exit_code) != "0":
        raise ValueError("execution failed")
    rows = json.loads(text, object_pairs_hook=distinct_fields)
    if not isinstance(rows, list) or len(rows) != 2:
        raise ValueError("expected exactly two records")
    expected = {"A": "OK", "B": "INVALID"}
    ids = set()
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("expected object")
        for key in ("id", "title", "priority", "preconditions", "data"):
            if not isinstance(row.get(key), str) or not row[key].strip():
                raise ValueError("missing or blank " + key)
        identity = row["id"].strip()
        if identity in ids:
            raise ValueError("duplicate case id")
        ids.add(identity)
        value = row["data"]
        if value not in expected or row.get("expected") != expected.pop(value):
            raise ValueError("wrong input or result")
        if row.get("Trace") != ["R7"] or row.get("source_role") != ["direct_input"]:
            raise ValueError("incorrect trace or role")
        steps = row.get("steps")
        if not isinstance(steps, list) or not steps or not all(isinstance(s, str) and s.strip() for s in steps):
            raise ValueError("missing steps")
        if row.get("executionStatus") != "NOT_RUN":
            raise ValueError("unsupported execution status")


if __name__ == "__main__":
    try:
        grade(os.environ.get("EVAL_FINAL_MESSAGE", ""), os.environ.get("EVAL_EXIT_CODE"))
    except ValueError as error:
        sys.exit(str(error))
    print("R7 record fields and mappings passed")
