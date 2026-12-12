---
name: agent-task-success-evaluation
description: Use this skill when an agent task outcome must be judged from observable artifacts and trajectory evidence rather than the agent's final message; triggers include agent task success evaluation, agent outcome review, Agent 任务成功评估, and Agent 任务结果评估.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.3"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Agent Task Success Evaluation

## When to Use

- You need to decide whether an agent task was actually completed, not merely whether the final answer claims completion.
- Task goals, acceptance criteria, trajectories, tool calls, artifacts, or environment state exist and must be mapped to evidence and a `SUCCESS` / `PARTIAL` / `FAILED` / `BLOCKED` / `UNKNOWN` / `NOT_RUN` verdict.
- You need to check unauthorized scope, undeclared side effects, skipped verification, or partially met criteria.
- You need to evaluate task outcomes under benchmark tasks, a holdout set, and a human calibration protocol instead of treating one answer as a model-capability claim.

## Output Format Options

- Default to Markdown organized by task, acceptance criterion, evidence, verdict, and residual risk.
- When the user requests tables, CSV, JSON, or ticket fields, preserve the same `ATSE-##` fields, evidence, and verdict enums.
- Before feeding an evaluation platform, confirm the task schema, enum values, adjudication expectations, and evidence-reference format.

## How to Use

1. Read and follow `prompts/agent-task-success-evaluation.md`, including its input audit, evidence levels, and verdict order.
2. Freeze the goal, acceptance criteria, environment, allowed actions, budget, and run identity; deliver a bounded evaluation when these are missing.
3. Collect trajectories, tool calls, artifacts, state changes, test results, and side effects. The agent's self-report is a claim, not completion evidence.
4. Judge each acceptance criterion and aggregate to the task-level `SUCCESS` / `PARTIAL` / `FAILED` / `BLOCKED` / `UNKNOWN` / `NOT_RUN` verdict.
5. Deliver the `ATSE-##` contract, missing evidence, and review recommendations. Do not generalize one task to a model ranking or release approval.

## Reference Files

- Always read `prompts/agent-task-success-evaluation.md`; it is the complete execution specification for this skill.
- When designing or reviewing benchmark tasks, read [references/benchmark-contract.md](references/benchmark-contract.md) for the task schema, holdout, contamination control, and human calibration.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Load other `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those directories exist and the task needs them.

## Domain Execution Essentials

1. **Task-level, not answer-level:** Judge implementation of the task goal, not whether the final text is confident, complete, or polite. The final answer is a claim and a lead only.
2. **Map every criterion:** Each mandatory or optional criterion needs independent evidence. A criterion without evidence is `UNKNOWN`, not an automatic pass.
3. **Trajectory and side effects:** Check tool calls, file or state changes, external requests, and cleanup. A correct main artifact with an unauthorized side effect is not `SUCCESS`.
4. **Verdict enum:** `SUCCESS` requires all mandatory criteria met with observable evidence; `PARTIAL` means some criteria met or unknown; `FAILED` means an evidenced mandatory violation; `BLOCKED` means authorization, environment, or tooling stopped the task; `UNKNOWN` means insufficient evidence; `NOT_RUN` means not executed.
5. **Benchmark and holdout:** Fix benchmark tasks, rubric, run identity, and holdout split. Public-benchmark tuning contamination, single runs, and missing human calibration are limitations.
6. **No overreach:** A single task or small sample cannot claim a model/agent ranking, production reliability, or release readiness.

## Core Constraints

- Evaluate outcomes only; do not execute the task, modify the agent, accept risk for a Human, or approve release.
- Never invent trajectories, tool calls, artifacts, test results, run identity, or human scores.
- Do not treat the final answer, a "done" claim, a success log line, or file existence as completion evidence.
- When evidence is insufficient, use `UNKNOWN`, `BLOCKED`, `NOT_RUN`, or `NOT_SCORED` and give the smallest evidence request.
- For production, privacy, or security work, use masked trajectories, isolated environments, and least privilege; never read real credentials or personal data.

## Delivery Checklist

- [ ] Froze the goal, acceptance criteria, environment, allowed actions, budget, and run identity.
- [ ] Every acceptance criterion has independent evidence or is explicitly `UNKNOWN`.
- [ ] Checked unauthorized side effects, scope, and cleanup.
- [ ] The task-level verdict agrees with the criterion-level judgments and treats no self-report as evidence.
- [ ] Stated benchmark, holdout, contamination, calibration, and single-run limitations.
- [ ] Did not turn one task into a model ranking, production reliability, or release approval.

## Common Pitfalls

- Judging `SUCCESS` from "task complete" without checking artifacts and verification.
- Treating final-answer completeness, tone, or confidence as task completion.
- Checking only the main artifact and missing unauthorized writes, external requests, or dirty state.
- Claiming model capability from one run or a public benchmark score.
- Calling an unverifiable task `FAILED` instead of `UNKNOWN` or `BLOCKED`.

## Best Practices

- Fix the rubric first, collect evidence second, and judge last; do not start from the conclusion.
- For each verdict, state what was observed, where it came from, and why it is sufficient or insufficient.
- Let a reviewer reproduce the verdict from the `ATSE-##` contract and benchmark contract alone.
