#!/usr/bin/env bash
set -euo pipefail

if [ "$#" -eq 0 ]; then
  echo "NOT_RUN: supply the project suite command, e.g. bash run-tests.sh pytest" >&2
  exit 2
fi
exec -- "$@"
