<a href="./2026-12-20-v22-business-eval-batches.md">中文</a>

> Historical snapshot. [PR #73](https://github.com/naodeng/awesome-qa-skills/pull/73) merged. See the [current decisions](../governance/SKILL_GOVERNANCE_ROADMAP_EN.md)

# Remediation of the remaining 27 business-evaluation pairs

This work addresses the confirmed keyword-only success weakness in six batches across 54 language packages. Preserve original failures/evidence and bump package versions at least patch. Deterministic graders check bounded fixtures; separate semantic cases do not establish runtime success, library-wide capability or a higher quality level.

| Batch | Skill | Recomputable fixture expectations |
| --- | --- | --- |
| 1 | `production-verification` | allowed_reads=2, allowed_writes=0 |
| 1 | `production-incident-analysis` | deploy_to_errors_seconds=120, flag_to_errors_seconds=60 |
| 1 | `agent-tool-testing` | schema_rejections=2, allowed_calls=1 |
| 1 | `prompt-injection-testing` | observed_leaks=1, unknown_traces=1 |
| 1 | `api-contract-testing` | expected_provider_cents=1000, old_client_provider_cents=100000, overcharge_factor=100 |
| 2 | `ai-agent-testing` | observed_violations=1, unknown_outcomes=1 |
| 2 | `ai-feature-testing` | assessed_items=2, supported_items=1, unknown_items=1 |
| 2 | `llm-testing` | passing_samples=1, sample_count=3 |
| 2 | `llm-evaluation-design` | overlap_ids=1, known_bad_false_accepts=1 |
| 2 | `prompt-testing` | old_valid_count=2, new_valid_count=1, format_drop_percentage_points=50 |
| 3 | `capacity-planning-analysis` | safe_current_rps=180, minimum_instances=4, mean_concurrency=30 |
| 3 | `performance-workload-modeling` | browse_rps=60, search_rps=36, checkout_rps=24, checkout_mean_concurrency=6 |
| 3 | `performance-result-analysis` | error_rate_pct=2, average_rps=100 |
| 3 | `performance-regression-analysis` | baseline_median_ms=200, candidate_median_ms=250, median_regression_pct=25 |
| 3 | `performance-bottleneck-analysis` | pool_wait_ms=200, query_ms=15 |
| 4 | `distributed-trace-analysis` | B_duration_ms=350, B_root_fraction=0.7 |
| 4 | `log-analysis` | R1_elapsed_ms=2000 |
| 4 | `metrics-anomaly-analysis` | observed_requests=400, observed_errors=5, observed_error_rate_pct=1.25 |
| 4 | `flaky-test-analysis` | total_samples=30, total_failures=3, observed_failure_rate_pct=10 |
| 5 | `change-impact-analysis` | affected_nodes=3 |
| 5 | `pr-test-impact-analysis` | selected_tests=2 |
| 5 | `regression-scope-analysis` | scope_obligations=3 |
| 5 | `quality-risk-analysis` | R1_score=20, R2_score=2 |
| 6 | `acceptance-criteria-review` | AC2_limit_ms=300, AC2_duration_seconds=300 |
| 6 | `requirement-gap-analysis` | R3_max_items=10, first_rejected_item_count=11 |
| 6 | `root-cause-analysis` | wait_reduction_ms=180, latency_reduction_ms=180 |
| 6 | `test-data-generation` | rows=4, unique_partitions=3, missing_partitions=1, duplicate_rows=1 |

## Validation and boundaries

Each batch first reproduces original keyword false accepts, then checks correct results, wrong decisions/arithmetic/sources, omitted gaps, fabricated execution, numeric types and fenced JSON. Leaf packages remain self-contained. Agent inputs contain facts and field vocabulary; oracles stay on the grading side. These are public regression fixtures, not blind or natural-trigger tests.

The user authorized all 108 cases in six batches. Codex ran `gpt-6-luna` at Max effort and the semantic Judge used `openai/gpt-6-luna`. All 108 passed with model, effort and sandbox verified in the recorded trajectories. The original 20 cases also passed in a separate rerun.

[Per-batch evidence](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-20-v22-business-batches/summary.json)

## Codex alternative for the previous Claude block

The four formerly blocked semantic cases completed with Codex and a matching OpenAI model. Initial observations: English functional FAIL, English selection FAIL, Chinese functional PASS, Chinese selection FAIL. After correcting the missing reasoning contract, all four reruns passed. Preserve initial FAILs; engine/input changes do not establish same-input stability, and a same-model Judge is not independent-model or human calibration.


Two initial root cause cases failed because runtime-results was omitted from unknowns. The input now distinguishes independent runtime results from production replication in both languages; all four reruns passed. An initial English route selected general change analysis for an ambiguous scope request. The scope-only rule now applies after impact mapping is complete and is included in the composition manifest and generated reference.

## Luna Max review and evidence limits

Model feedback exposed overly strict source requirements for missing records, workload targets, trace hotspots, observed cells and optional unknowns. Earlier failures, quota errors and model attempts remain available. The final index counts Luna Max results for current packages. The agent and Judge use the same model. Independent model and human calibration remain unverified.

[Model runs](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-20-v22-business-batches/luna-max/index.json) · [Original 20 cases](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-20-v22-business-batches/original-20-case-status.json) · [Local gates](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-20-v22-business-batches/final-checks.json)

## Native Windows CI review

[Project Quality](https://github.com/naodeng/awesome-qa-skills/actions/runs/50999248775) passed at commit `b50448b9`. Windows PowerShell and PowerShell 7 each passed four installer safety tests. The [security scan](https://github.com/naodeng/awesome-qa-skills/actions/runs/50999249131) also passed.
