#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd -- "${SCRIPT_DIR}/.." && pwd)"
python3 "$REPO_ROOT/scripts/check_python_version.py"
CLI_VERSION="1.11.0"
CLI_PACKAGE="${SKILLS_CLI_PACKAGE:-naodeng/awesome-qa-skills}"
SOURCE_SKILL=""
if [[ -d "${CLI_PACKAGE}" ]]; then
  CLI_PACKAGE_ROOT="$(cd -- "${CLI_PACKAGE}" && pwd)"
  CANDIDATE_SKILL="${CLI_PACKAGE_ROOT}/skills/en/testing-types/functional-testing/SKILL.md"
  if [[ -f "${CANDIDATE_SKILL}" ]]; then
    SOURCE_SKILL="${CANDIDATE_SKILL}"
  fi
fi
REPRESENTATIVE_SKILLS=(
  requirements-analysis
  functional-testing
  api-testing
  performance-testing
  ai-agent-testing
  release-testing-workflow
  skill-change-verification
)

python3 "${SCRIPT_DIR}/check_skills_cli_compatibility.py" \
  --skills-root "${REPO_ROOT}/skills" \
  --fail-on-findings \
  "$@"

CLI_OUTPUT="$(mktemp "${TMPDIR:-/tmp}/awesome-qa-skills-cli-discovery.XXXXXX")"
SMOKE_HOME="$(mktemp -d "${TMPDIR:-/tmp}/awesome-qa-skills-cli-home.XXXXXX")"
cleanup() {
  rm -f "${CLI_OUTPUT}"
  rm -rf "${SMOKE_HOME}"
}
trap cleanup EXIT

run_cli() {
  npx --yes "skills@${CLI_VERSION}" "$@"
}

echo "[skills-cli] Discovering representative Skills with skills@${CLI_VERSION} from ${CLI_PACKAGE}"
(
  export HOME="${SMOKE_HOME}"
  export XDG_CONFIG_HOME="${SMOKE_HOME}/.config"
  run_cli add "${CLI_PACKAGE}" --list
) >"${CLI_OUTPUT}" 2>&1
cat "${CLI_OUTPUT}"
for skill in "${REPRESENTATIVE_SKILLS[@]}"; do
  if ! grep -Fq "${skill}" "${CLI_OUTPUT}"; then
    echo "[skills-cli] missing representative Skill in CLI discovery: ${skill}" >&2
    exit 1
  fi
done

echo "[skills-cli] Installing English functional-testing into an isolated global Codex target"
(
  export HOME="${SMOKE_HOME}"
  export XDG_CONFIG_HOME="${SMOKE_HOME}/.config"
  run_cli add "${CLI_PACKAGE}" --skill functional-testing -g -a codex -y
)

INSTALLED_SKILL="${SMOKE_HOME}/.agents/skills/functional-testing/SKILL.md"
test -f "${INSTALLED_SKILL}"
grep -Fxq "name: functional-testing" "${INSTALLED_SKILL}"
grep -Fxq "# Functional Testing (English)" "${INSTALLED_SKILL}"
if [[ -n "${SOURCE_SKILL}" ]]; then
PYTHONPATH="${REPO_ROOT}${PYTHONPATH:+:${PYTHONPATH}}" python3 - "${SOURCE_SKILL}" "${INSTALLED_SKILL}" <<'PY'
from pathlib import Path
import sys
from scripts.check_skills_cli_compatibility import parse_frontmatter

source, source_error = parse_frontmatter(Path(sys.argv[1]))
installed, installed_error = parse_frontmatter(Path(sys.argv[2]))
if source_error or installed_error:
    raise SystemExit(f"Could not read Skill metadata: {source_error or installed_error}")
for key in ("license", "metadata.version", "metadata.compatibility", "metadata.author", "metadata.language", "metadata.category", "metadata.source", "metadata.license-url"):
    if key not in source or source.get(key) != installed.get(key):
        raise SystemExit(f"Installed Skill did not preserve {key}")
PY
else
  echo "[skills-cli] Installed metadata comparison skipped for remote package source"
fi
# 在独立项目中核对全局与项目作用域，移除操作仅针对临时 HOME。
(
  export HOME="${SMOKE_HOME}" XDG_CONFIG_HOME="${SMOKE_HOME}/.config"
  mkdir "${SMOKE_HOME}/project"
  cd "${SMOKE_HOME}/project"
  run_cli list --json > project.json
  run_cli list -g --json > global.json
  run_cli remove functional-testing -g -y
  run_cli list -g --json > after.json
  python3 - <<'PY_SCOPE'
import json
from pathlib import Path

for name, expected in (("project", []), ("global", ["functional-testing"]), ("after", [])):
    actual = [item["name"] for item in json.loads(Path(name + ".json").read_text())]
    if actual != expected:
        raise SystemExit(f"{name} scope mismatch, expected {expected}, got {actual}")
PY_SCOPE
  test ! -e "${INSTALLED_SKILL}"
)
echo "[skills-cli] English functional-testing smoke passed"

# 本地源额外验证中文同名安装、工作流和脚本资源，逐包卸载避免相互补齐。
if [[ -n "$SOURCE_SKILL" ]]; then
  (
    export HOME="$SMOKE_HOME" XDG_CONFIG_HOME="$SMOKE_HOME/.config"
    for leaf in zh/testing-types/functional-testing en/testing-workflows/regression-testing-workflow \
                zh/testing-types/api-test-pytest en/testing-workflows/discover-testing; do
      name="${leaf##*/}"
      lang="${leaf%%/*}"
      source_dir="$CLI_PACKAGE_ROOT/skills/$leaf"
      installed="$HOME/.agents/skills/$name"
      test -f "$source_dir/SKILL.md"
      test ! -e "$installed"
      run_cli add "$CLI_PACKAGE_ROOT/skills/$lang" --skill "$name" -g -a codex -y
      python3 - "$source_dir" "$installed" <<'PY_PACKAGE'
from pathlib import Path
import sys

source, installed = map(Path, sys.argv[1:])
if installed.is_symlink() or not (installed / "SKILL.md").is_file():
    raise SystemExit(f"Expected a standalone copy: {source.name}")
for path in source.rglob("*"):
    relative = path.relative_to(source)
    if not path.is_file() or {"node_modules", "__pycache__", ".git"} & set(relative.parts):
        continue
    copy = installed / relative
    if not copy.is_file() or not copy.resolve().is_relative_to(installed.resolve()) or copy.read_bytes() != path.read_bytes():
        raise SystemExit(f"Missing, external or changed installed resource: {source.name}/{relative}")
PY_PACKAGE
      run_cli remove "$name" -g -y
      test ! -e "$installed"
      echo "[skills-cli] $leaf installation and removal passed"
    done
  )
fi
