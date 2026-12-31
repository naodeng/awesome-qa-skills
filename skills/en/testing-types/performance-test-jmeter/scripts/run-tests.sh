#!/usr/bin/env bash
set -euo pipefail

if [[ -z "${TEST_PLAN:-}" || ! -f "$TEST_PLAN" || ! -r "$TEST_PLAN" ]]; then
  echo "Set TEST_PLAN to a readable, authorized JMX file." >&2
  exit 2
fi
if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 is required to validate the generated JTL." >&2
  exit 127
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPORT_ROOT="${JMETER_REPORT_DIR:-$SCRIPT_DIR/../reports}"
CHECK_DIR="$REPORT_ROOT"
[[ -d "$CHECK_DIR" ]] || CHECK_DIR="$SCRIPT_DIR/.."
if [[ -z "${JMETER_REPORT_DIR:-}" && ! -w "$CHECK_DIR" ]]; then
  REPORT_ROOT="${XDG_CACHE_HOME:-$HOME/.cache}/awesome-qa-skills/performance-test-jmeter/reports"
fi
if ! mkdir -p "$REPORT_ROOT" || [[ ! -w "$REPORT_ROOT" ]]; then
  echo "Set JMETER_REPORT_DIR to a writable directory." >&2
  exit 2
fi
REPORT_ROOT="$(cd "$REPORT_ROOT" && pwd)"
REPORT_DIR="$(mktemp -d "$REPORT_ROOT/run.XXXXXXXX")"
echo "Run directory: $REPORT_DIR"
if jmeter -n -t "$TEST_PLAN" -l "$REPORT_DIR/results.jtl" -j "$REPORT_DIR/jmeter.log" -e -o "$REPORT_DIR/html"; then
  python3 "$SCRIPT_DIR/validate_jtl.py" "$REPORT_DIR/results.jtl"
else
  jmeter_status=$?
  exit "$jmeter_status"
fi
