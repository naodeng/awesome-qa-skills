# JMeter Performance Testing Setup and CI Notes

## Local Setup

- Confirm the tool version and runtime before proposing commands.
- Keep secrets, tokens, and environment-specific values outside committed test files.
- Store generated reports under a reports or build-artifacts folder ignored by version control.

## Suggested Run Command

From the Skill root, first set the path of the reviewed JMX plan. Each run has its own `reports/run.*/` directory for `results.jtl`, `jmeter.log` and `html/`. Tool success alone does not establish that business thresholds passed.

```bash
export TEST_PLAN
bash scripts/run-tests.sh
```

## CI Guidance

- Run smoke coverage on pull requests.
- Run broader regression on release branches or scheduled jobs.
- Preserve reports, logs, screenshots, traces, or result files as CI artifacts when the tool produces them.
- Fail the pipeline on clear assertion failures, not on missing optional artifacts.
