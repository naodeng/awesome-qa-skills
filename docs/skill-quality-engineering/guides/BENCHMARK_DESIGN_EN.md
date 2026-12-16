<div align="right"><a href="./BENCHMARK_DESIGN.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Benchmark Design

Freeze the task set, independent oracle, rubric, metric direction, budget, run order and stopping conditions first. Cover sparse information, conflicting inputs, implicit constraints and historical failures according to risk.

| Comparison goal | Controls | Report |
|---|---|---|
| With vs. without Skill | Same task, host, model, tools and rubric. Change only Skill availability. | Per-task quality and cost differences |
| Version regression | Fixed tasks and oracle. Change only package version. | Changes, failure classes and package hashes |
| Adjacent Skill selection | Fixed request and candidate set | Selection accuracy and boundary errors |
| Efficiency | Same quality target | Latency, tokens, tool calls and human rework |

Report task success, critical behavior coverage, recall on an independently labeled defect set, unsupported claims, constraint violations, latency, cost and interruptions. The recall denominator comes from that independent set. Report paired results per task. Retain failures. Do not count interruptions as success or missing usage as zero.

For repeated evaluation, report valid-run pass rate and separately list BLOCKED runs, interruptions and sample size. `pass@k` means at least one success in k runs. `pass^k` means all k runs succeed. Small samples do not establish stability. State the method and sample size when reporting confidence intervals.

Complete the [Benchmark Plan template](../templates/BENCHMARK_PLAN_TEMPLATE.md) before running. Q5 claims also need the [uplift comparison fields](./SKILL_UP_MAPPING_EN.md#uplift-review).
