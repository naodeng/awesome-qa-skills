# daily-testing-workflow · Scenarios and checks

Select only relevant examples. Follow the main prompt and user authorization for scope, format and decisions. Example values are illustrative and provide no execution evidence.

## Daily report and health

Record build and scope, completed and planned counts, key defects, blockers with owners and next-day retests. Combine updates for small teams and deduplicate module reports for larger teams. Optional weights are execution coverage 25%, detection effectiveness 20%, automation stability 20%, responsiveness 15%, record completeness 10% and collaboration 10%. Agree denominators and direction for each 0–100 scale. Report missing metrics explicitly. Raw defect counts and weighted scores cannot establish release readiness.

## Workflow record

1. Check build, prior failures, priorities and environment in the morning.
2. Run high-risk smoke first and assign blockers at midday.
3. Retest fixes and adjacent paths and update automation incidents.
4. Close with denominators, blocker age and next-day handoff.

Example entry · Build B2 / 12 planned / 9 passed / 1 failed / 2 blocked / retest tomorrow
