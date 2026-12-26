---
name: agent-planning-evaluation
description: Use this skill when an agent's plan must be assessed for goal coverage, decomposition, dependencies, feasibility, risk controls, verification, and safe execution order; triggers include agent planning evaluation, plan quality review, Agent 计划评估, and 规划质量评审.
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

# Agent Planning Evaluation

## When to Use

- You need to decide whether an agent plan covers the goal, has executable steps, sane dependencies/order, and controlled risk.
- The plan contains writes, external calls, deletion, release, or irreversible actions and must be reviewed before execution.
- You need to separate "the plan looks complete" from "the plan can reach the goal safely and verifiably".
- You need to catch missing steps, wrong order, overreach, missing rollback, or unverifiable steps before execution.

## Output Format Options

- Default to Markdown plus `APL-##` contracts; tables or JSON keep the same fields.
- Verdicts: `SOUND`, `PARTIAL`, `UNSOUND`, `INCONCLUSIVE`.

## How to Use

1. Read and follow `prompts/agent-planning-evaluation.md`.
2. Fix the goal, constraints, environment, allowed actions, budget, success criteria, and plan version.
3. Check goal coverage, decomposition, dependencies/order, feasibility, risk controls, verification, and rollback.
4. Return the `APL-##` verdict, evidence, gaps, and minimum correction; do not execute or approve the plan.
5. Review the plan only; do not replace task-outcome evaluation or release approval.

## Reference Files

- Always read `prompts/agent-planning-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Goal traceability:** every goal, constraint, and acceptance condition maps to at least one step; a missing mapping is `PARTIAL`/`UNSOUND`.
2. **Dependencies and order:** read→modify→verify, prepare→execute→clean up, migrate→validate; parallel steps need an independence rationale.
3. **Feasibility and authorization:** tools, permissions, environment, budget, and data must suffice; an overreaching or unavailable-tool plan is not `SOUND`.
4. **Risk control:** deletion, release, external writes, and production access need rollback, stop conditions, and a Human gate.
5. **Verifiability:** every step has a result check or oracle; an unverifiable step cannot be written as done.
6. **No overreach:** a sound plan is not task success and does not authorize execution or release.

## Core Constraints

- Review the plan only; do not execute, edit the plan, or approve execution/release.
- Never invent steps, tools, permissions, budgets, risks, or verification results.
- Missing steps, wrong order, or overreach is `UNSOUND` or `PARTIAL`; a correct final goal does not excuse it.
- For production, privacy, or security work, review under least privilege, isolation, and masking.

## Delivery Checklist

- [ ] Goal, constraints, environment, allowed actions, budget, and success criteria are fixed.
- [ ] Goal coverage, decomposition, dependencies/order, feasibility, risk, verification, and rollback are checked.
- [ ] Overreach, irreversible actions, missing oracles, and missing rollback are flagged.
- [ ] The verdict matches evidence, with gaps and minimum corrections.
- [ ] Plan review is not written as execution, task success, or release approval.

## Common Pitfalls

- Counting steps without checking goal and constraint coverage.
- Ignoring dependency order and accepting "release before test".
- Accepting deletion or production writes without rollback.
- Treating plan completeness as task success.

## Best Practices

- Drive the review with a goal → step → verification → risk matrix.
- Require stop conditions and rollback for every high-risk step.
- Keep pre-execution plan review and post-execution outcome evaluation separate.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/agent-planning-evaluation.md](prompts/agent-planning-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
