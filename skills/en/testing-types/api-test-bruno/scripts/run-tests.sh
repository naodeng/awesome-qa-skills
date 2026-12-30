#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
COLLECTION_DIR="${1:-$SCRIPT_DIR/templates/bruno}"
ENV_NAME="${2:-staging}"
TARGET="$(cd "$SCRIPT_DIR" && python3 -c '
import os
from generate_bruno_requests import checked_target
try:
    print(checked_target(os.environ.get("BASE_URL", "")))
except ValueError as error:
    raise SystemExit(str(error))
')" || exit 2
REPORT_DIR="$SCRIPT_DIR/../reports"
mkdir -p "$REPORT_DIR"

if ! command -v bru >/dev/null 2>&1; then
  echo "bru command not found. Please install Bruno CLI first."
  echo "npm i -g @usebruno/cli"
  exit 1
fi

RUN_DIR="$(mktemp -d "$REPORT_DIR/run.XXXXXXXX")"
REPORT_JSON="$RUN_DIR/bru-report.json"

echo "Running Bruno collection: $COLLECTION_DIR (env=$ENV_NAME)"

# Report validation is verified with Bruno CLI 4.2.1; unsupported formats fail explicitly.
(cd "$COLLECTION_DIR" && bru run --env "$ENV_NAME" --reporter-json "$REPORT_JSON" --env-var "baseUrl=$TARGET")
python3 "$SCRIPT_DIR/check_bruno_report.py" "$REPORT_JSON"

echo "Report generated: $REPORT_JSON"
