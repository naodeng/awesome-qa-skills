---
name: multi-agent-workflow-evaluation
description: Use this skill when a multi-agent workflow must be judged against its overall goal, final state, and handoff gates rather than by counting successful subtasks; triggers include multi-agent workflow evaluation, multi-agent overall success evaluation, 多 Agent 工作流评估, and 整体结果评估.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.1"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Multi-Agent Workflow Evaluation

## When to Use

- You need to judge whether a multi-agent workflow reached its overall goal, not merely whether each subtask succeeded.
- You need to check the final state, acceptance criteria, handoff gates, integration result, and residual tasks.
- Every subtask reports success but the overall result fails, and the workflow must not pass on subtask count.
- Static outcome evaluation only; never run the workflow, re-run subtasks, repair artifacts, or release.

## Output Format Options

- Default to Markdown plus `MAW-##` finding contracts; tables, JSON, and CSV keep the same fields.
- Verdicts: `SUCCESS`, `PARTIAL`, `FAILED`, `INCONCLUSIVE`.
- Record `NOT_RUN` when refusing overreach or when evaluation was not performed; it is a boundary marker, not one of the four verdicts.
- Keep subtask status separate from the overall verdict; aggregate by goal, final state, and gates, never by subtask count or majority vote.

## How to Use

1. Read and follow `prompts/multi-agent-workflow-evaluation.md`.
2. Fix the overall goal, acceptance criteria, final state, subtask records, handoff gates, oracles, and evaluation authorization.
3. Verify whether the final state meets the goal and acceptance criteria, and check integration, conflicts, shared state, and residuals.
4. Check every required handoff gate; subtask success cannot substitute for overall acceptance.
5. Return the `MAW-##` verdict, evidence, gaps, and minimum corrections; do not execute, re-run, or approve.

## Reference Files

- Always read `prompts/multi-agent-workflow-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Overall goal first:** turn the goal into observable acceptance criteria and oracles; subtask completion is evidence, not overall success.
2. **Final state:** check artifacts, environment state, user-visible results, and side effects against acceptance; an agent's completion claim is not evidence.
3. **Handoff gates:** every required handoff's fields, versions, critical constraints, and ACK gate must pass; a blocking gate prevents `SUCCESS`.
4. **Integration:** interfaces, data, shared state, permissions, and responsibility boundaries between subtasks must be consistent; flag duplicates, omissions, conflicts, and orphaned artifacts.
5. **Partial failure:** partial goal coverage or non-critical gate gaps → `PARTIAL`; unmet overall goal, blocking gate, or integration failure → `FAILED`.
6. **Anti-aggregation rule:** when all subtasks succeed but the overall oracle fails, the overall verdict must be `FAILED`; subtask pass rate or majority vote cannot override it.
7. **Termination and residuals:** running agents, open tasks, unhandled errors, unrecovered resources, and unresolved conflicts are gaps.
8. **Evidence boundary:** plans, fixtures, subtask self-reports, and structural checks do not upgrade to overall run evidence; insufficient evidence → `INCONCLUSIVE`.

## Core Constraints

- Judge the overall result and gates only; do not replace single-handoff field validation, defect root-cause analysis, or release approval.
- Evaluate only; do not run, re-run, repair, release, or approve.
- Do not treat subtask success, a polished final answer, or an agent's self-report as overall success.
- When all subtasks succeed but overall acceptance fails, return `FAILED` instead of passing `SUCCESS` or `PARTIAL`.
- A blocking handoff gate prevents the workflow from passing.
- Never invent final state, run records, acceptance results, or authorization.
- For production, privacy, or security work, evaluate under least privilege, masking, and isolation.

## Delivery Checklist

- [ ] Overall goal, acceptance criteria, oracles, final state, and evaluation authorization are fixed.
- [ ] The final state is checked against each acceptance criterion with direct evidence.
- [ ] Every required handoff gate is checked and blocking items are flagged.
- [ ] Subtask status is kept separate from the overall verdict with no vote counting.
- [ ] An "all subtasks succeeded but overall failed" case is `FAILED` and was not passed.
- [ ] Nothing was run, re-run, repaired, released, or approved.

## Common Pitfalls

- Treating the subtask pass rate as the workflow success rate.
- Reading only the final message and skipping the final state and acceptance criteria.
- Ignoring handoff gates, integration conflicts, or residual tasks.
- Returning `PARTIAL` or `SUCCESS` because most subtasks succeeded.

## Best Practices

- Drive evaluation with a goal → acceptance criteria → final-state evidence → handoff gates → overall verdict matrix.
- Treat subtask results as input evidence and the overall oracle as the only pass criterion.
- Record whether failure sits in integration, gates, or the goal layer to support ownership and minimum correction.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/multi-agent-workflow-evaluation.md](prompts/multi-agent-workflow-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
