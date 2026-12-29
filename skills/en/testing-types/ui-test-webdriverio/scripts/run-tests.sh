#!/usr/bin/env bash
set -euo pipefail

CONFIG="${CONFIG:-wdio.conf.js}"
if [ ! -f "$CONFIG" ] || [ ! -r "$CONFIG" ]; then
  echo "NOT_RUN: missing project file $CONFIG" >&2
  exit 2
fi
exec -- npx --no-install wdio run "$CONFIG"
