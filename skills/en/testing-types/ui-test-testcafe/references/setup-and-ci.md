# TestCafe UI Testing Setup and CI Notes

## Local Setup

- Confirm the tool version and runtime before proposing commands.
- Keep secrets, tokens, and environment-specific values outside committed test files.
- Store generated reports under a reports or build-artifacts folder ignored by version control.

## Suggested Run Command

Run from the project root with dependencies installed. Set `SKILL_DIR` to the absolute path of this Skill. The script returns the project command’s exit code. Project settings control report generation.

```bash
bash "$SKILL_DIR/scripts/run-tests.sh"
# Equivalent command
# npx --no-install testcafe "${BROWSERS:-chrome}" "${TEST_PATH:-tests/**/*.test.js}"
```

## CI Guidance

- Run smoke coverage on pull requests.
- Run broader regression on release branches or scheduled jobs.
- Preserve reports, logs, screenshots, traces, or result files as CI artifacts when the tool produces them.
- Fail the pipeline on clear assertion failures, not on missing optional artifacts.
