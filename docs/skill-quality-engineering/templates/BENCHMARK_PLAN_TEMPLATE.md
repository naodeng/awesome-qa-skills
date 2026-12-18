<div align="right"><a href="./BENCHMARK_PLAN_TEMPLATE_ZH.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Benchmark Plan

- Skill / package hash / claim scope
- Comparison type and independent oracle
- Case ID / task source / critical behaviors
- Host / model / tools / environment / rubric version
- Variants / order / repetitions / budget / stopping rules

| Case | Variant | Run ID | Quality result | Cost | Interruptions and limits |
|---|---|---|---|---|---|

- Conclusion and unsupported claims

## Uplift claim record

For each `controlled_uplift` observation, record `metadata.task_id`, `with_run_id`, `without_run_id` and hashed native artifacts. A Q5 or uplift PASS also needs `comparison`, for example:

```json
{
  "metric": "critical_behavior_coverage",
  "rubric": "rubric-v1",
  "direction": "higher",
  "without_skill": 0.5,
  "with_skill": 0.8
}
```

These numbers are illustrative. Record costs, variation, incomplete runs and regressions in other metrics. Explain how the primary metric and minimum meaningful change were set in advance.
