# Playwright UI Testing Setup and CI Notes

## Local Setup

- Confirm the tool version and runtime before proposing commands.
- Keep secrets, tokens, and environment-specific values outside committed test files.
- Store generated reports under a reports or build-artifacts folder ignored by version control.

## Suggested Run Command

Set `PLAYWRIGHT_REPORT_DIR` to a writable directory to override the report location. Relative paths start at the caller’s working directory. If the default `reports/` location is read-only, the runner uses the user cache under `awesome-qa-skills/ui-test-playwright/reports/`.

Run from the project root with Playwright installed locally, and set `SKILL_DIR` to this Skill’s absolute path. The wrapper directly invokes `./node_modules/.bin/playwright`; it does not use `npx` or install dependencies. If that executable is missing, it exits 127 with a setup hint. Optional arguments are forwarded to `playwright test` after the wrapper's reporter option. Each invocation writes JSON and HTML to a fresh directory under `reports/` without opening a browser. The wrapper prints a path only after verifying completed tests and no unexpected failures or global errors in this run’s JSON. Review flaky counts against project policy.

Scope discovery to project tests with `testDir` or `testMatch` so installed `evals/fixtures/` are not collected as application tests.

```bash
bash "$SKILL_DIR/scripts/run-tests.sh"
```

## CI Guidance

- Run smoke coverage on pull requests.
- Run broader regression on release branches or scheduled jobs.
- Preserve reports, logs, screenshots, traces, or result files as CI artifacts when the tool produces them.
- Fail the pipeline on clear assertion failures, not on missing optional artifacts.
