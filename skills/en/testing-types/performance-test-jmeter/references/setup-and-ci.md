# JMeter Performance Testing Setup and CI Notes

## Local Setup

- Confirm the JMeter and Java versions and runtime before proposing commands.
- Python 3 is also required by the runner's JTL validator; it uses only the standard library.
- Keep secrets, tokens, and environment-specific values outside committed test files.
- Store generated reports under a reports or build-artifacts folder ignored by version control.

## Suggested Run Command

Set `JMETER_REPORT_DIR` to a writable directory to override the report location. Relative paths start at the caller’s working directory. If the default `reports/` location is read-only, the runner uses the user cache under `awesome-qa-skills/performance-test-jmeter/reports/`.

From the Skill root, first set the path of the reviewed JMX plan. Each run has its own reports/run.* directory for results.jtl, jmeter.log and html/.

~~~bash
export TEST_PLAN
bash scripts/run-tests.sh
~~~

After JMeter exits successfully, the runner requires a readable, nonempty JTL with at least one sample. It supports UTF-8 CSV JTL with the standard timeStamp, elapsed, label, responseCode, and success columns, plus XML JTL rooted at testResults with sample or httpSample records carrying s or success status. The supported default form uses a numeric epoch-millisecond timestamp, a nonnegative integer elapsed time, and a nonempty label for each sample. Missing, malformed, unsupported, failed, or indeterminate sample results make the runner fail. A nonzero JMeter exit code is returned unchanged. This check verifies sample outcomes only; it does not evaluate latency, throughput, error-rate, or other SLO thresholds.

## CI Guidance

- Run smoke coverage on pull requests.
- Run broader regression on release branches or scheduled jobs.
- Preserve reports, logs, screenshots, traces, or result files as CI artifacts when the tool produces them.
- Fail the pipeline on clear assertion failures, not on missing optional artifacts.
