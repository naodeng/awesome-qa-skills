#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
TEST_DIR="$SCRIPT_DIR/tests"
REPORT_DIR="$SCRIPT_DIR/../reports"

if [[ ! "${BASE_URL:-}" =~ ^https?://[^/[:space:]]+(/[^[:space:]]*)?$ ]]; then
  echo "Set BASE_URL to an explicitly authorized HTTP(S) test target." >&2
  exit 2
fi

mkdir -p "$REPORT_DIR"

TEST_TYPE="${1:-load}"

case "$TEST_TYPE" in
  load)
    ENTRY="$TEST_DIR/load.js"
    ;;
  stress)
    ENTRY="$TEST_DIR/stress.js"
    ;;
  spike)
    ENTRY="$TEST_DIR/spike.js"
    ;;
  soak)
    ENTRY="$TEST_DIR/soak.js"
    ;;
  smoke|api)
    ENTRY="$TEST_DIR/api-smoke.js"
    ;;
  *)
    echo "Unknown test type: $TEST_TYPE"
    echo "Usage: $0 [load|stress|spike|soak|smoke]"
    exit 1
    ;;
esac

RUN_DIR="$(mktemp -d "$REPORT_DIR/run.XXXXXXXX")"
SUMMARY_JSON="$RUN_DIR/$TEST_TYPE-summary.json"
command -v python3 >/dev/null || { echo "Python 3 required for report validation" >&2; exit 2; }
echo "Running $TEST_TYPE test with entry: $ENTRY"
K6_SUMMARY_EXPORT="$SUMMARY_JSON" k6 run "$ENTRY"
python3 "$SCRIPT_DIR/tools/summarize_k6.py" --require-pass "$SUMMARY_JSON" >/dev/null
echo "Summary exported: $SUMMARY_JSON"
