#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SIM_DIR="$SCRIPT_DIR/simulations"
REPORT_DIR="${GATLING_REPORT_DIR:-$SCRIPT_DIR/../reports}"
if [[ ! "${BASE_URL:-}" =~ ^https?://[^/[:space:]]+(/[^[:space:]]*)?$ ]]; then
  echo "Set BASE_URL to an explicitly authorized HTTP(S) test target." >&2
  exit 2
fi

TEST_TYPE="${1:-load}"

case "$TEST_TYPE" in
  load)
    SIM_CLASS="simulations.LoadSimulation"
    ;;
  stress)
    SIM_CLASS="simulations.StressSimulation"
    ;;
  spike)
    SIM_CLASS="simulations.SpikeSimulation"
    ;;
  soak)
    SIM_CLASS="simulations.SoakSimulation"
    ;;
  smoke|api)
    SIM_CLASS="simulations.ApiSmokeSimulation"
    ;;
  *)
    echo "Unknown test type: $TEST_TYPE"
    echo "Usage: $0 [load|stress|spike|soak|smoke]"
    exit 1
    ;;
esac

GATLING_BIN="${GATLING_BIN:-gatling}"
if ! command -v "$GATLING_BIN" >/dev/null 2>&1; then
  echo "Gatling CLI not found."
  echo "Install Gatling and ensure 'gatling' is in PATH, or set GATLING_BIN=/path/to/gatling."
  echo "Reference: ../references/setup-and-ci.md"
  exit 1
fi

if ! mkdir -p "$REPORT_DIR" || [[ ! -d "$REPORT_DIR" || ! -w "$REPORT_DIR" ]]; then
  echo "NOT_RUN: report directory is not writable: $REPORT_DIR. Set GATLING_REPORT_DIR to a writable artifact directory." >&2
  exit 2
fi
REPORT_DIR="$(cd "$REPORT_DIR" && pwd)"

echo "Running $TEST_TYPE using $SIM_CLASS"
echo "Simulation sources directory: $SIM_DIR"

TS="$(date +%Y%m%d-%H%M%S)"
RUN_DESC="perf-${TEST_TYPE}-${TS}-$$"
RUN_REPORT_ROOT="$(mktemp -d "$REPORT_DIR/${RUN_DESC}.XXXXXX")"

# This entry point targets a JVM Gatling CLI that supports these four options.
if "$GATLING_BIN" \
  --simulation "$SIM_CLASS" \
  --sources-folder "$SIM_DIR" \
  --results-folder "$RUN_REPORT_ROOT" \
  --run-description "$RUN_DESC"; then
  GATLING_EXIT=0
else
  GATLING_EXIT=$?
fi

REPORT_FILE=""
REPORT_COUNT=0
while IFS= read -r candidate; do
  [[ -f "$candidate" ]] || continue
  REPORT_FILE="$candidate"
  REPORT_COUNT=$((REPORT_COUNT + 1))
done < <(find "$RUN_REPORT_ROOT" -type f -name index.html -print)

if [[ "$REPORT_COUNT" -ne 1 || ! -s "$REPORT_FILE" ]] || ! grep -Eiq '<!doctype[[:space:]]+html|<html([[:space:]>])' "$REPORT_FILE"; then
  echo "INVALID_REPORT: this run did not produce exactly one non-empty Gatling HTML index under $RUN_REPORT_ROOT" >&2
  if [[ "$GATLING_EXIT" -ne 0 ]]; then
    echo "RUN_FAILED: Gatling exited with status $GATLING_EXIT" >&2
    exit "$GATLING_EXIT"
  fi
  exit 3
fi

if [[ "$GATLING_EXIT" -ne 0 ]]; then
  echo "RUN_FAILED: Gatling exited with status $GATLING_EXIT; current-run report: $REPORT_FILE" >&2
  exit "$GATLING_EXIT"
fi

echo "RUN_COMPLETED: Gatling exited with status 0 and generated a fresh HTML report: $REPORT_FILE"
echo "Execution and report generation do not establish SLO acceptance."
