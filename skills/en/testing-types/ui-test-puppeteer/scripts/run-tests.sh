#!/usr/bin/env bash
set -euo pipefail

TEST_FILE="${TEST_FILE:-scripts/puppeteer-check.js}"
if [ ! -f "$TEST_FILE" ] || [ ! -r "$TEST_FILE" ]; then
  echo "NOT_RUN: missing project file $TEST_FILE" >&2
  exit 2
fi
exec -- node "$TEST_FILE"
