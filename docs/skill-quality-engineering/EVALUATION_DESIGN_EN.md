<div align="right"><a href="./EVALUATION_DESIGN.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Evaluation Design and Calibration

## Risk selection

| Risk | Selected checks |
|---|---|
| Complex reasoning or conflicting input | Multi-step, incomplete and conflicting input behavior |
| High trigger ambiguity | Natural positive and negative requests, neighboring Skills and selection trace |
| High impact or side effects | Permissions, before/after state and critical regression |
| High tool dependency | Missing dependency, tool failure and actual artifacts |
| High model sensitivity | Repeat critical behavior and sample models within scope |
| Hard-to-detect failure | Independent domain oracle or human review |

Record reasons and exclusions. Review unknown risks first. High impact with side effects requires permission and recovery checks.

## Invocation and selection

| Claim | Required evidence |
|---|---|
| Explicit behavior | Named Skill task, actual output and behavior assertions |
| Natural trigger | Task without a named Skill and supported natural selection event |
| Neighbor selection | Same candidate set, expected route/primary/optional and structured observed selection |
| No trigger | Negative control and observable non-selection event; missing trace is BLOCKED |

## Benchmark

| Comparison | Controls | Result |
|---|---|---|
| With/without Skill | Same task, host, model, tools and rubric; vary Skill availability | Paired quality and cost per task |
| Version regression | Previous/current with fixed tasks and oracle | Changes and failure classification |
| Neighbor Skills | Same task and candidate set with defined capabilities | Selection correctness and behavior differences |
| Efficiency | Compare configurations against the same quality requirement | Latency, tokens, tool calls and human correction |

Record task success, critical behavior coverage, recall of independently labeled findings, unsupported claims and constraint violations. Preserve interruptions and unknown usage. Difficult tasks include sparse or conflicting information, implicit constraints and historical failures. Predefine tasks, order, budget, stopping rules and rubric. Report paired results and limitations per task.

## Repetition and stability

Pass rate is passes divided by valid runs. Report interruptions and blocks separately. pass@k means at least one success in k attempts. pass^k means all k attempts succeed. State sampling and independence assumptions. Start with one smoke round, three for critical behavior and five for high-risk exploration, subject to budget. Small samples cannot establish stability. State the method and sample size for confidence intervals.

## Judge calibration

Freeze the initial rubric and independently label positive, negative, near-miss and paraphrase samples. Run the Judge and record false positives, false negatives, human disagreement and repeated-judgment consistency. Resolve critical disagreements with a domain reviewer. Freeze revised rubric and calibration versions, check a holdout set and retain old labels. Prefer deterministic checks where reliable.
