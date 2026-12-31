#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
INPUT_PATH="${1:-$ROOT_DIR/examples/quick-start.json}"
# Legacy guides passed the bundled examples directory, which also contains CI YAML.
if [[ "$INPUT_PATH" -ef "$ROOT_DIR/examples" ]]; then
  INPUT_PATH="$ROOT_DIR/examples/quick-start.json"
fi
TEMPLATE_DIR="$SCRIPT_DIR/templates/supertest"
OUT_TEST="$TEMPLATE_DIR/tests/generated.api.test.js"

if [[ "$INPUT_PATH" -ef "$OUT_TEST" ]]; then
  echo "Output must not overwrite the API input" >&2
  exit 2
fi
if ! command -v npm >/dev/null 2>&1; then
  echo "npm not found. Install Node.js 22 and npm before running Supertest tests." >&2
  exit 2
fi
if [[ ! -x "$TEMPLATE_DIR/node_modules/.bin/jest" ||
      ! -d "$TEMPLATE_DIR/node_modules/supertest" ||
      ! -d "$TEMPLATE_DIR/node_modules/express" ]]; then
  echo "Supertest dependencies are missing. Run: npm install --prefix \"$TEMPLATE_DIR\"" >&2
  exit 2
fi

TMP_JSON="$(mktemp)"
trap 'rm -f "$TMP_JSON"' EXIT
python3 "$SCRIPT_DIR/parse_api_sources.py" --input "$INPUT_PATH" --output "$TMP_JSON"
python3 "$SCRIPT_DIR/generate_supertest_tests.py" --input "$TMP_JSON" --output-dir "$SCRIPT_DIR/templates/supertest/tests"

cd "$TEMPLATE_DIR"
npm test -- --runTestsByPath tests/generated.api.test.js
