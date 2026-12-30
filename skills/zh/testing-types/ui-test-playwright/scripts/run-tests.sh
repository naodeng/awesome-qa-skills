#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPORT_DIR="$SCRIPT_DIR/../reports"
mkdir -p "$REPORT_DIR"
RUN_DIR="$(mktemp -d "$REPORT_DIR/run.XXXXXXXX")"
REPORT_JSON="$RUN_DIR/results.json"

PLAYWRIGHT_JSON_OUTPUT_FILE="$REPORT_JSON" npx playwright test --reporter=list,html,json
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
