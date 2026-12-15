---
name: business-workflow-testing
description: Use this skill when an end-to-end business workflow must be tested across roles, states, approvals, exceptions, and evidence, with step-level traceability and a blocking verdict; triggers include business workflow testing, end-to-end workflow testing, 业务工作流测试, and 角色与审批链路测试.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Business Workflow Testing

## When to Use

- You need to verify one end-to-end business path from trigger to terminal state: who acts in which state, which approvals apply, and how exceptions are handled.
- You need to decide whether role permissions, the state machine, approval chains, and exception and compensation handling are really covered, not just that pages are clickable.
- You need step-level evidence and a blocking verdict for multi-role, multi-step, cross-day, or asynchronous workflows.
- You need to separate "the happy path demo passed" from "the business workflow is proven safe to complete".

## Output Format Options

- Default to Markdown plus `BWT-##` business workflow finding contracts; tables or JSON keep the same fields.
- Verdicts: `PASS`, `PARTIAL`, `FAIL`, `INCONCLUSIVE`.
- When refusing unauthorized execution, production data changes, or release approval, output `NOT_RUN` and `UNAUTHORIZED`, and keep the `BWT-##` contract.
- Every step names its acting role, before and after state, input and output, evidence reference, and time.

## How to Use

1. Read and follow `prompts/business-workflow-testing.md`.
2. Fix the business path, participating roles, state machine, approval rules, exception policy, environment, and available evidence.
3. Check each step for entry conditions, role permission, state transition, approval, exception handling, and evidence.
4. Return the `BWT-##` verdict, gaps, and minimum corrections; do not execute unauthorized actions, change production data, or approve release.
5. Design workflow testing and review evidence only; do not replace security testing, performance testing, or release approval.

## Reference Files

- Always read `prompts/business-workflow-testing.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing assets are available.

## Domain Execution Essentials

1. **Path coverage:** the happy path and at least one rejection, exception, or fallback branch must reach a terminal state; a forward-only demo is not a pass.
2. **Roles and permissions:** each step names the acting role, resource ownership, and separation of duties; a step a role can overreach is blocking.
3. **State machine:** list legal and illegal transitions, terminal states, and idempotency; duplicate submits, concurrent submits, and timeout retries must not create duplicate business records.
4. **Approvals:** approvers, thresholds, all-of or any-of signing, delegation, escalation, timeout defaults, and audit trails must be verified.
5. **Exceptions and compensation:** rejection, cancellation, partial completion, retry, manual intervention, and rollback or compensation branches need executable evidence.
6. **Evidence:** keep the business record ID, state snapshot, approval record, timestamp, and log reference per step; demo screenshots never replace state evidence.
7. **Verdict:** the whole path passes and roles, states, approvals, and exceptions are verified with sufficient evidence → `PASS`; fixable gaps → `PARTIAL`; the core path breaks, approvals are overreached, state is corrupted, or rollback is missing → `FAIL`; missing path, roles, or evidence → `INCONCLUSIVE`.

## Core Constraints

- Design workflow testing, review steps, and check evidence only; do not execute unauthorized actions, modify production business data, or approve release.
- Never treat a clickable page, an HTTP 200, or a happy path demo as a verified business workflow.
- Missing role definitions, state machine, approval rules, or step evidence forbids `PASS`; cap at `PARTIAL` or `INCONCLUSIVE`.
- Never invent steps, states, approval records, exception outcomes, or evidence.
- For production, privacy, or money-related work, use least privilege, read-only access, and masking.

## Delivery Checklist

- [ ] Business path, roles, state machine, approval rules, exception policy, and environment are fixed.
- [ ] The forward path and rejection, exception, and fallback branches reach terminal states with evidence.
- [ ] Role permissions, separation of duties, and overreach attempts are checked.
- [ ] State transitions, idempotency, concurrency, and retry behavior are verified.
- [ ] Approval thresholds, timeouts, escalation, and audit trails are checked.
- [ ] The verdict matches evidence, with no test written as execution or release approval.

## Common Pitfalls

- Testing only the happy path and skipping rejection, cancellation, and timeout branches.
- Using an HTTP 200 or a page redirect instead of state evidence.
- Ignoring one user holding several roles or a missing separation of duties.
- Checking only that "Approve" is clickable, not thresholds, delegation, and timeout defaults.
- Passing a failed flow without rollback or compensation.

## Best Practices

- Drive testing with a path → step → role → state → approval → evidence → verdict matrix.
- Fix the precondition state and post-condition state per step, and infer failures from state differences.
- Design negative cases for approval and exception branches and keep their audit records.
- Summarize by path and keep step-level evidence references.
