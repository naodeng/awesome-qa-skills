#!/usr/bin/env bash
set -euo pipefail

exec -- npx --no-install testcafe "${BROWSERS:-chrome}" "${TEST_PATH:-tests/**/*.test.js}"
