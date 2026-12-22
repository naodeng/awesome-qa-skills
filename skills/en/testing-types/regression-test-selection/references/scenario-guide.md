# regression-test-selection · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## Regression workflow

Trace changes through shared interfaces, existing data and downstream consumers. Keep impacted critical paths first and deduplicate within remaining budget. Log reason, risk and reselection condition for each omission. Compare failures against an unchanged build to distinguish new regressions from existing failures.

## Workflow record

1. List changes, dependencies, mandatory cases and time budget.
2. Check build, environment, flags, seed data and control version.
3. Smoke first, then batch by risk and isolate failures.
4. Report covered and omitted scope, failure ownership, residual risk and retest triggers.

Example entry · Payment API / order consumer / 20 minutes / justify deferring styling checks
