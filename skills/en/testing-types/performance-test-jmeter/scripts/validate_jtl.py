#!/usr/bin/env python3
"""Validate JMeter CSV or XML JTL sample outcomes without external packages."""
import csv
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET


class JTLValidationError(ValueError):
    """Raised when a JTL is missing, malformed, or cannot establish sample status."""


def _tag_name(tag):
    return tag.rsplit("}", 1)[-1]


def _parse_boolean(value, where):
    normalized = (value or "").strip().lower()
    if normalized == "true":
        return True
    if normalized == "false":
        return False
    raise JTLValidationError(f"{where} must be true or false; got {value!r}")


def _validate_csv(path):
    required = ("timestamp", "elapsed", "label", "responsecode", "success")
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            rows = csv.reader(stream, strict=True)
            try:
                header = next(rows)
            except StopIteration as exc:
                raise JTLValidationError("CSV JTL has no header or sample rows") from exc

            normalized = [field.strip().casefold() for field in header]
            for name in required:
                if normalized.count(name) != 1:
                    raise JTLValidationError(
                        f"CSV JTL must contain exactly one {name!r} column"
                    )
            indexes = {name: normalized.index(name) for name in required}
            sample_count = 0
            failure_count = 0

            for line_number, row in enumerate(rows, start=2):
                if not row or all(not field.strip() for field in row):
                    continue
                if len(row) != len(header):
                    raise JTLValidationError(
                        f"CSV row {line_number} has {len(row)} fields; expected {len(header)}"
                    )
                timestamp = row[indexes["timestamp"]].strip()
                elapsed = row[indexes["elapsed"]].strip()
                label = row[indexes["label"]].strip()
                if (
                    not re.fullmatch(r"[0-9]+", timestamp)
                    or not re.fullmatch(r"[0-9]+", elapsed)
                    or not label
                ):
                    raise JTLValidationError(
                        f"CSV row {line_number} is missing a valid timestamp, elapsed time, or label"
                    )
                succeeded = _parse_boolean(
                    row[indexes["success"]], f"CSV row {line_number} success"
                )
                sample_count += 1
                if not succeeded:
                    failure_count += 1
    except (OSError, UnicodeError, csv.Error) as exc:
        raise JTLValidationError(f"cannot read CSV JTL: {exc}") from exc

    if sample_count == 0:
        raise JTLValidationError("CSV JTL contains no sample rows")
    if failure_count:
        raise JTLValidationError(
            f"detected {failure_count} failed JMeter sample(s) out of {sample_count}"
        )
    return sample_count


def _inspect_xml_sample(sample, index):
    values = [
        sample.attrib[key]
        for key in ("s", "success")
        if key in sample.attrib
    ]
    if not values:
        raise JTLValidationError(
            f"XML sample {index} has no s or success status attribute"
        )
    timestamp = sample.attrib.get("ts", sample.attrib.get("timeStamp", "")).strip()
    elapsed = sample.attrib.get("t", sample.attrib.get("elapsed", "")).strip()
    label = sample.attrib.get("lb", sample.attrib.get("label", "")).strip()
    if (
        not re.fullmatch(r"[0-9]+", timestamp)
        or not re.fullmatch(r"[0-9]+", elapsed)
        or not label
    ):
        raise JTLValidationError(
            f"XML sample {index} is missing a numeric timestamp, elapsed time, or label"
        )
    statuses = {
        _parse_boolean(value, f"XML sample {index} status")
        for value in values
    }
    if len(statuses) != 1:
        raise JTLValidationError(
            f"XML sample {index} has conflicting status attributes"
        )
    failed = not next(iter(statuses))

    for assertion in sample.iter():
        if _tag_name(assertion.tag) != "assertionResult":
            continue
        assertion_flags = {}
        for child in assertion:
            name = _tag_name(child.tag)
            if name in ("failure", "error"):
                assertion_flags[name] = _parse_boolean(
                    child.text, f"XML sample {index} assertion {name}"
                )
        if not assertion_flags:
            raise JTLValidationError(
                f"XML sample {index} has an assertionResult without a failure or error status"
            )
        if any(assertion_flags.values()):
            failed = True
            break
    return failed


def _validate_xml(path):
    sample_count = 0
    failure_count = 0
    stack = []
    try:
        with path.open("rb") as stream:
            for event, node in ET.iterparse(stream, events=("start", "end")):
                if event == "start":
                    if not stack and _tag_name(node.tag) != "testResults":
                        raise JTLValidationError("XML JTL root must be testResults")
                    stack.append(node)
                    continue

                if _tag_name(node.tag) in ("sample", "httpSample"):
                    sample_count += 1
                    if _inspect_xml_sample(node, sample_count):
                        failure_count += 1
                    if len(stack) > 1:
                        parent = stack[-2]
                        if _tag_name(parent.tag) == "testResults":
                            parent.clear()
                        else:
                            parent.remove(node)
                    node.clear()
                stack.pop()
    except (OSError, ET.ParseError) as exc:
        raise JTLValidationError(f"cannot parse XML JTL: {exc}") from exc

    if not sample_count:
        raise JTLValidationError("XML JTL contains no sample or httpSample records")
    if failure_count:
        raise JTLValidationError(
            f"detected failed or errored XML sample/assertion status among {sample_count} sample(s)"
        )
    return sample_count


def validate(path):
    path = Path(path)
    if not path.is_file():
        raise JTLValidationError(f"JTL does not exist or is not a regular file: {path}")
    try:
        with path.open("rb") as stream:
            prefix = stream.read(512)
    except OSError as exc:
        raise JTLValidationError(f"cannot read JTL: {exc}") from exc

    prefix = prefix.lstrip()
    if prefix.startswith(b"\xef\xbb\xbf"):
        prefix = prefix[3:].lstrip()
    if not prefix:
        raise JTLValidationError("JTL is empty")
    if prefix.startswith(b"<"):
        return _validate_xml(path)
    return _validate_csv(path)


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1:
        print("Usage: validate_jtl.py <results.jtl>", file=sys.stderr)
        return 2
    try:
        count = validate(args[0])
    except JTLValidationError as exc:
        print(f"JTL validation failed: {exc}", file=sys.stderr)
        return 1
    print(
        f"Validated {count} JMeter sample(s); no sample failure was recorded. "
        "SLO thresholds are not evaluated."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
