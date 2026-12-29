#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
TOOLS_DIR="$SCRIPT_DIR/tools"
MOCK_PORT="${MOCK_PORT:-18080}"
if [[ ! "$MOCK_PORT" =~ ^[1-9][0-9]{0,4}$ ]] || (( MOCK_PORT > 65535 )); then
  echo "NOT_RUN: invalid MOCK_PORT" >&2
  exit 2
fi
export BASE_URL="http://127.0.0.1:${MOCK_PORT}"
log=$(mktemp)
python3 -u "$TOOLS_DIR/local_mock_server.py" --port "$MOCK_PORT" >"$log" 2>&1 &
MOCK_PID=$!

cleanup() {
  kill "$MOCK_PID" 2>/dev/null || true
  wait "$MOCK_PID" 2>/dev/null || true
  rm -f "$log"
}
trap cleanup EXIT

# Only the child that bound this port can write the startup marker.
for ((i=0; i<30; i++)); do
  kill -0 "$MOCK_PID" 2>/dev/null || break
  grep -Fxq "local mock server listening on $BASE_URL" "$log" && break
  sleep 0.1
done
if ! grep -Fxq "local mock server listening on $BASE_URL" "$log" ||
   ! curl --noproxy '*' --max-time 2 -fsS "$BASE_URL/" | grep -Fq '"service": "local-perf-mock"' ||
   ! kill -0 "$MOCK_PID" 2>/dev/null; then
  echo "NOT_RUN: local mock unavailable at $BASE_URL. Check loopback access and port availability." >&2
  exit 2
fi

export ENV="${ENV:-local}"
export K6_WEB_DASHBOARD="${K6_WEB_DASHBOARD:-false}"

"$SCRIPT_DIR/run-tests.sh" smoke
