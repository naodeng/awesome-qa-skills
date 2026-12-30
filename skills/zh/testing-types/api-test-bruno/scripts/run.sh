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
if [[ -z "${BASE_URL:-}" ]]; then
  echo "Set BASE_URL to an explicitly authorized HTTP(S) target" >&2
  exit 2
fi
mkdir -p "$ROOT_DIR/generated-bruno"
OUT_DIR="$(mktemp -d "$ROOT_DIR/generated-bruno/run.XXXXXXXX")"

python3 "$SCRIPT_DIR/parse_api_sources.py" --input "$INPUT_PATH" --output "$TMP_JSON"
python3 "$SCRIPT_DIR/generate_bruno_requests.py" --input "$TMP_JSON" --output-dir "$OUT_DIR" --base-url "$BASE_URL"

if ! command -v bru >/dev/null 2>&1; then
  echo "bru not found. Collection generated at: $OUT_DIR"
  exit 2
fi

"$SCRIPT_DIR/run-tests.sh" "$OUT_DIR" "staging"
