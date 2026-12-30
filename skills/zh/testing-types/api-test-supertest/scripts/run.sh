#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
INPUT_PATH="${1:-$ROOT_DIR/examples/quick-start.json}"
# Legacy guides passed the bundled examples directory, which also contains CI YAML.
if [[ "$INPUT_PATH" -ef "$ROOT_DIR/examples" ]]; then
  INPUT_PATH="$ROOT_DIR/examples/quick-start.json"
fi
TMP_JSON="$(mktemp)"
trap 'rm -f "$TMP_JSON"' EXIT
OUT_TEST="$SCRIPT_DIR/templates/supertest/tests/generated.api.test.js"

if [[ "$INPUT_PATH" -ef "$OUT_TEST" ]]; then
  echo "Output must not overwrite the API input" >&2
  exit 2
fi
python3 "$SCRIPT_DIR/parse_api_sources.py" --input "$INPUT_PATH" --output "$TMP_JSON"
python3 "$SCRIPT_DIR/generate_supertest_tests.py" --input "$TMP_JSON" --output-dir "$SCRIPT_DIR/templates/supertest/tests"

if ! command -v npm >/dev/null 2>&1; then
  echo "npm not found. Tests were generated at: $OUT_TEST"
  exit 2
fi

cd "$SCRIPT_DIR/templates/supertest"
if [ ! -d node_modules ]; then
  npm install
fi
npm test -- --runTestsByPath tests/generated.api.test.js
