# Agent Task Benchmark Contract (Reference)

This reference defines the minimum a usable agent-task benchmark must record. It does not create a benchmark or replace a project evaluation platform; it lets a task evaluation be reproduced with fixed identity, evidence, and a holdout set.

## 1. Task schema

| Field | Requirement |
| --- | --- |
| `task_id` | Stable, versioned ID; semantic changes require a version bump |
| `goal` | One-sentence goal and business context |
| `inputs` | Hashes or versions of input files, repository, environment, and initial state |
| `environment` | OS, dependencies, container image, tool versions, and resource budget |
| `allowed_actions` | Allowed paths, network domains, commands, and external services; scope violation is a failure |
| `budget` | Time, token, tool-call, or cost caps and overflow handling |
| `rubric` | Mandatory/optional criteria, each with an observable evidence requirement |
| `artifacts` | Required artifacts: diff, files, logs, test reports, screenshots, or state snapshots |
| `split` | `development`, `validation`, or `holdout`; holdout must not tune Prompt or model selection |
| `run_identity` | Agent/model/Prompt/tool/commit/seed/time window |
| `stop_conditions` | When to stop, roll back, clean up, or hand off to a human |

## 2. Criteria and oracle

- Every criterion must be independently reviewable; "task complete" is not a criterion.
- Prefer observable artifacts, state changes, test results, and side effects; the final answer is a claim only.
- Expected values come from an independent oracle, the task specification, or a human rubric, never from the agent's own output.
- `SUCCESS` is possible only when all mandatory criteria are met with no unauthorized side effect.

## 3. Evidence collection

Keep at least:

1. trajectory: steps, tool calls, arguments, observations, errors, and retries;
2. artifacts: files/diffs/reports/screenshots and their hashes;
3. state: database, filesystem, external services, and cleanup results;
4. verification: independent tests, check scripts, or human review records;
5. scope: unauthorized access, network requests, sensitive-data exposure, and cross-task contamination.

Missing evidence is `UNKNOWN`, not a default pass. Inability to run is `BLOCKED` or `NOT_RUN`.

## 4. Holdout and contamination control

- Holdout tasks must not appear in Prompts, examples, fine-tuning data, or public discussion; leakage makes the holdout contaminated.
- Public benchmark scores are external references only and do not prove this repository's or a model's production reliability.
- One run does not represent stability; repeat runs, different seeds, or paired controls must be recorded.
- Fix the task environment; record dependency drift, network changes, and tool-version changes.

## 5. Human calibration

- At least two reviewers independently apply the rubric; record disagreement, adjudication rules, and the final verdict.
- Calibration samples should cover `SUCCESS`, `PARTIAL`, `FAILED`, `BLOCKED`, `UNKNOWN`, and boundary cases.
- Reviewers must inspect artifacts, trajectory, and side effects, not only the final answer.
- Record reviewer role, time, rubric version, and agreement; never record real personal data.

## 6. Scoring and conclusion boundaries

- Task-level verdicts support one-task review; aggregate metrics must state the task set, split, run count, and uncertainty.
- Never claim a model ranking, production reliability, or release readiness from one task or a small sample.
- When the benchmark, rubric, holdout, or run identity changes, prior conclusions are stale and must be recomputed.
