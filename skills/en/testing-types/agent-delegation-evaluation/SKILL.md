---
name: agent-delegation-evaluation
description: Use this skill when a delegation from one agent to a subagent or downstream agent must be assessed for task fit, authority, context, accountability, subagent contract, and result acceptance; triggers include agent delegation evaluation, delegation quality review, Agent 委派评估, and 子任务委派评审.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.4"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Agent Delegation Evaluation

## When to Use

- You need to decide whether a delegation handed the right task, authority, and context to the right receiver.
- The delegation involves writes, deletion, release, external calls, or a cross-team handoff and must be reviewed before execution.
- You need to separate "the task was sent" from "the receiver can complete it safely and verifiably".
- You need to catch overreach, missing context, an accountability vacuum, an unverifiable contract, or unchecked results before execution.

## Output Format Options

- Default to Markdown plus `ADE-##` contracts; tables or JSON keep the same fields.
- Verdicts: `APPROPRIATE`, `PARTIAL`, `INAPPROPRIATE`, `INCONCLUSIVE`.

## How to Use

1. Read and follow `prompts/agent-delegation-evaluation.md`.
2. Fix the delegator, receiver, task, goal, acceptance criteria, authority source/scope/expiry, context, budget, and result evidence.
3. Check six dimensions: task fit, authority, context, accountability, subagent contract, and results.
4. Return the `ADE-##` verdict, evidence, gaps, and minimum corrections; do not execute the delegation, re-delegate, or approve results.
5. Evaluate the delegation only; do not replace task-outcome evaluation, test execution, or release approval.

## Reference Files

- Always read `prompts/agent-delegation-evaluation.md`.

## Domain Execution Essentials

1. **Task fit:** the task is bounded, independently deliverable, and matched to receiver capability; tasks needing sensitive shared context, a Human judgment, or an indivisible unit should not be delegated.
2. **Authority:** source, scope, expiry, revocation, and sub-delegation rules are explicit and do not exceed the delegator's authority.
3. **Context:** goal, constraints, inputs, dependencies, unknowns, acceptance criteria, and forbidden actions are complete; sensitive data is minimized.
4. **Accountability:** one owner for the result, plus escalation path and approval chain, so responsibility is not left empty on failure.
5. **Subagent contract:** inputs/outputs, definition of done, interfaces, budget, stop conditions, report format, failure/retry bounds, and idempotency are explicit.
6. **Results:** check the result and evidence item by item against the contract, including side effects, duplicate execution, partial completion, and out-of-scope actions.
7. **No overreach:** an appropriate delegation is not task success and does not authorize execution or release.

## Core Constraints

- Evaluate only; do not execute, re-delegate, edit the task, or approve results or release.
- Delegated authority never exceeds the delegator's authority; receiver capability is not permission to broaden scope.
- A delegation without acceptance criteria or result evidence cannot be `APPROPRIATE`.
- High-risk actions need a Human gate, rollback, and stop conditions.
- Never invent receiver capability, authority, context, contract fields, or result evidence.
- For production, privacy, or security work, evaluate under least privilege, isolation, and masking.

## Delivery Checklist

- [ ] Delegator, receiver, task, goal, acceptance criteria, authority, and result evidence are fixed.
- [ ] All six dimensions (task fit, authority, context, accountability, subagent contract, results) are checked.
- [ ] Overreach, missing context, accountability vacuum, unverifiable contract, and missing result evidence are flagged.
- [ ] The verdict matches evidence, with gaps and minimum corrections.
- [ ] Delegation evaluation is not written as execution, task success, or release approval.

## Common Pitfalls

- Checking only that the task was sent, not receiver capability and authority bounds.
- Treating "the receiver could do it" as "the receiver should do it".
- Accepting "done" without acceptance criteria or result evidence.
- Treating a delegation summary as task success.

## Best Practices

- Drive the evaluation with a task → receiver → authority → contract → result matrix.
- Fix rollback, stop conditions, and a Human gate for every high-risk delegation.
- Record delegation evaluation separately from post-execution result acceptance.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/agent-delegation-evaluation.md](prompts/agent-delegation-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
