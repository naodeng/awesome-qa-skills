#!/usr/bin/env python3
import argparse
import json
from pathlib import Path


def _metric_value(metrics: dict, name: str, key: str):
    m = metrics.get(name) or {}
    values = m.get("values", m)
    return values.get(key, values.get("value") if key == "rate" else None)


def verify(metrics: dict) -> None:
    # Support both flat --summary-export and nested handleSummary metrics.
    count = _metric_value(metrics, "http_reqs", "count")
    passes = _metric_value(metrics, "checks", "passes")
    fails = _metric_value(metrics, "checks", "fails")
    rate = _metric_value(metrics, "checks", "rate")
    if not all(type(n) is int for n in (count, passes, fails)) or count <= 0 or passes <= 0 or fails != 0:
        raise ValueError("Expected executed requests and passing checks with no failures")
    if type(rate) not in (float, int) or rate != 1:
        raise ValueError("Expected a 100% check rate")


def summarize(path: Path, require_pass: bool = False) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    metrics = data.get("metrics") or {}
    if require_pass:
        verify(metrics)
    return {
        "file": str(path),
        "p95_ms": _metric_value(metrics, "http_req_duration", "p(95)"),
        "p99_ms": _metric_value(metrics, "http_req_duration", "p(99)"),
        "error_rate": _metric_value(metrics, "http_req_failed", "rate"),
        "rps": _metric_value(metrics, "http_reqs", "rate"),
        "checks_rate": _metric_value(metrics, "checks", "rate"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize k6 summary json file")
    parser.add_argument("summary_json", type=Path, help="Path to k6 summary json")
    parser.add_argument("--require-pass", action="store_true")
    args = parser.parse_args()

    try:
        out = summarize(args.summary_json, args.require_pass)
    except (OSError, ValueError, AttributeError) as error:
        parser.error(f"Invalid k6 summary: {error}")
    print(json.dumps(out, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
