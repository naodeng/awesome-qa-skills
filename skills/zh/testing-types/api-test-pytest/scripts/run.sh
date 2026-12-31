#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
INPUT_PATH="${1:-$ROOT_DIR/examples/quick-start.json}"
# Legacy guides passed the bundled examples directory, which also contains CI YAML.
if [[ "$INPUT_PATH" -ef "$ROOT_DIR/examples" ]]; then
  INPUT_PATH="$ROOT_DIR/examples/quick-start.json"
fi
OUT_TEST="$SCRIPT_DIR/templates/pytest/tests/test_generated_api.py"

if [[ "$INPUT_PATH" -ef "$OUT_TEST" ]]; then
  echo "Output must not overwrite the API input" >&2
  exit 2
fi
if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 not found. Install Python 3, pytest, and requests before running API tests." >&2
  exit 2
fi
if ! python3 -c 'import pytest, requests' >/dev/null 2>&1; then
  echo "pytest and requests must be installed. Run: python3 -m pip install -r \"$SCRIPT_DIR/templates/pytest/requirements.txt\"" >&2
  exit 2
fi

TMP_JSON="$(mktemp)"
trap 'rm -f "$TMP_JSON"' EXIT
python3 "$SCRIPT_DIR/parse_api_sources.py" --input "$INPUT_PATH" --output "$TMP_JSON"
python3 "$SCRIPT_DIR/generate_pytest_tests.py" --input "$TMP_JSON" --output "$OUT_TEST"

cd "$SCRIPT_DIR/templates/pytest"
python3 -m pytest -q tests/test_generated_api.py
