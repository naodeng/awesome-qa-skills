#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${TEST_PLAN:-}" || ! -f "$TEST_PLAN" || ! -r "$TEST_PLAN" ]]; then
  echo "Set TEST_PLAN to a readable, authorized JMX file." >&2
  exit 2
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
mkdir -p "$SCRIPT_DIR/../reports"
REPORT_DIR="$(mktemp -d "$SCRIPT_DIR/../reports/run.XXXXXXXX")"
echo "Run directory: $REPORT_DIR"
jmeter -n -t "$TEST_PLAN" -l "$REPORT_DIR/results.jtl" -j "$REPORT_DIR/jmeter.log" -e -o "$REPORT_DIR/html"
