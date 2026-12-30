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
OUT_JAVA="$SCRIPT_DIR/templates/restassured/src/test/java/com/example/api/GeneratedApiTest.java"

if [[ "$INPUT_PATH" -ef "$OUT_JAVA" ]]; then
  echo "Output must not overwrite the API input" >&2
  exit 2
fi
python3 "$SCRIPT_DIR/parse_api_sources.py" --input "$INPUT_PATH" --output "$TMP_JSON"
python3 "$SCRIPT_DIR/generate_restassured_tests.py" --input "$TMP_JSON" --output "$OUT_JAVA"

if ! command -v mvn >/dev/null 2>&1; then
  echo "mvn not found. Test class generated at: $OUT_JAVA"
  exit 2
fi

cd "$SCRIPT_DIR/templates/restassured"
mvn -q -Dtest=GeneratedApiTest test
