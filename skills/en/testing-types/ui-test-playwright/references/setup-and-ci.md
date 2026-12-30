# Playwright UI Testing Setup and CI Notes

## Local Setup

- Confirm the tool version and runtime before proposing commands.
- Keep secrets, tokens, and environment-specific values outside committed test files.
- Store generated reports under a reports or build-artifacts folder ignored by version control.

## Suggested Run Command

Run from a project with Playwright installed. Set `SKILL_DIR` to this Skill’s absolute path. Each invocation creates a new directory under `reports/`. The wrapper prints a path only after verifying completed tests and no unexpected failures or global errors in this run’s JSON. Review flaky counts against project policy.

Scope discovery to project tests with `testDir` or `testMatch` so installed `evals/fixtures/` are not collected as application tests.

```bash
bash "$SKILL_DIR/scripts/run-tests.sh"
```

## CI Guidance

- Run smoke coverage on pull requests.
- Run broader regression on release branches or scheduled jobs.
- Preserve reports, logs, screenshots, traces, or result files as CI artifacts when the tool produces them.
- Fail the pipeline on clear assertion failures, not on missing optional artifacts.
