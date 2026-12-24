#!/usr/bin/env bash
# Validate all skill-up eval.yaml files (no API key required).
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO_ROOT"

python3 "$REPO_ROOT/scripts/check_python_version.py"

if ! command -v skill-up >/dev/null 2>&1; then
  if [[ "${REQUIRE_SKILL_UP:-0}" == "1" ]]; then
    echo "skill-up is required but was not found in PATH." >&2
    exit 1
  fi
  echo "skill-up not found in PATH; skip eval YAML validation."
  echo "Install: curl -fsSL https://raw.githubusercontent.com/alibaba/skill-up/v0.12.0/install.sh | SKILL_UP_VERSION=0.12.0 bash"
  exit 0
fi

# 不让本机上另一版本的默认行为冒充固定 CI 契约。
validator_version="$(skill-up --version)"
if [[ "$validator_version" != "skill-up version 0.12.0" ]]; then
  echo "Expected skill-up 0.12.0; detected $validator_version" >&2
  exit 2
fi

fail=0
ok=0
while IFS= read -r f; do
  if skill-up validate "$f" >/dev/null 2>&1; then
    ok=$((ok + 1))
  else
    echo "FAIL: $f"
    skill-up validate "$f" 2>&1 || true
    fail=$((fail + 1))
  fi
done < <(find skills -name eval.yaml | sort)

echo "skill-up validate: ok=$ok fail=$fail"
if [[ "$fail" -gt 0 ]]; then
  exit 1
fi
