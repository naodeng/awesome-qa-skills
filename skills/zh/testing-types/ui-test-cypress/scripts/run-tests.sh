#!/usr/bin/env bash
set -euo pipefail

exec -- npx --no-install cypress run --browser "${BROWSER:-chrome}"
