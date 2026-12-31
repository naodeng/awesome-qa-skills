#!/usr/bin/env bash
set -euo pipefail

PROJECT_PLAYWRIGHT="$PWD/node_modules/.bin/playwright"
if [[ ! -x "$PROJECT_PLAYWRIGHT" ]]; then
  echo "Playwright is not installed in this project (expected executable: $PROJECT_PLAYWRIGHT)." >&2
  echo "Install Playwright with the project's package manager, then rerun this wrapper." >&2
  exit 127
fi

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPORT_ROOT="${PLAYWRIGHT_REPORT_DIR:-$SCRIPT_DIR/../reports}"
CHECK_DIR="$REPORT_ROOT"
[[ -d "$CHECK_DIR" ]] || CHECK_DIR="$SCRIPT_DIR/.."
if [[ -z "${PLAYWRIGHT_REPORT_DIR:-}" && ! -w "$CHECK_DIR" ]]; then
  REPORT_ROOT="${XDG_CACHE_HOME:-$HOME/.cache}/awesome-qa-skills/ui-test-playwright/reports"
fi
if ! mkdir -p "$REPORT_ROOT" || [[ ! -w "$REPORT_ROOT" ]]; then
  echo "Set PLAYWRIGHT_REPORT_DIR to a writable directory." >&2
  exit 2
fi
REPORT_ROOT="$(cd "$REPORT_ROOT" && pwd)"
RUN_DIR="$(mktemp -d "$REPORT_ROOT/run.XXXXXXXX")"
REPORT_JSON="$RUN_DIR/results.json"

PLAYWRIGHT_HTML_OPEN=never PLAYWRIGHT_HTML_OUTPUT_DIR="$RUN_DIR/html" PLAYWRIGHT_JSON_OUTPUT_FILE="$REPORT_JSON" "$PROJECT_PLAYWRIGHT" test --reporter=list,html,json "$@"
node - "$REPORT_JSON" <<'JS'
const report = JSON.parse(require('node:fs').readFileSync(process.argv[2], 'utf8'));
const { stats, suites, errors } = report;
function collectTests(groups) {
  return groups.flatMap(group => [
    ...(group.specs ?? []).flatMap(spec => spec.tests),
    ...collectTests(group.suites ?? []),
  ]);
}
if (!Array.isArray(suites) || !suites.length || !Array.isArray(errors) || errors.length ||
    !stats || !Number.isInteger(stats.expected) || stats.expected < 0 ||
    !Number.isInteger(stats.flaky) || stats.flaky < 0 ||
    stats.expected + stats.flaky === 0 || stats.unexpected !== 0) {
  console.error('Invalid Playwright report, no completed tests or unexpected failures');
  process.exit(1);
}
const executed = collectTests(suites).filter(test => test.status !== 'skipped');
if (executed.filter(test => test.status === 'expected').length !== stats.expected ||
    executed.filter(test => test.status === 'flaky').length !== stats.flaky ||
    executed.some(test => !['expected', 'flaky'].includes(test.status) ||
      !['passed', 'failed'].includes(test.expectedStatus) ||
      test.results?.at(-1)?.status !== test.expectedStatus)) {
  console.error('Playwright totals do not match the executed test results');
  process.exit(1);
}
JS
echo "Report path: $REPORT_JSON"
