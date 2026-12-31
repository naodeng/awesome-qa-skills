# Gatling report evidence

`run-tests.sh` creates a fresh result root for each invocation and prints the exact current-run `index.html` path. It reports `RUN_COMPLETED` only when the Gatling command exits 0 and one non-empty HTML report is present in that new root. Gatling's non-zero exit status is preserved.

This proves command completion and report generation only. It does not establish that a service passed a performance target. Record a pass/fail verdict only against SLOs or assertions supplied or approved for the test; do not use default latency, error-rate, stability, recovery or regression cutoffs.

The optional JSON summary and comparison helpers consume JSON supplied explicitly by the user. The runner does not call them, and they are not part of standard Gatling HTML report generation.

When reviewing a run, record evidence available in the report and run context:

- simulation, environment, authorized base URL, run description, timestamp and build/commit
- user injection profile, ramp and hold duration, and scenario mix
- observed request counts, latency distributions, throughput and assertion outcomes
- each declared gate and whether the available evidence supports it
- infrastructure or application metrics needed before suggesting a bottleneck cause

Compare runs only when their simulation, environment and workload are sufficiently aligned. A metric difference is an observation; it does not establish a regression or root cause by itself.
