# Business Workflow Testing Prompt

Verify that an end-to-end business path can complete under role, state, approval, exception, and evidence constraints; do not execute unauthorized actions, modify production data, or approve release.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the business path, participating roles, state machine, approval rules, exception and compensation policy, environment, test data, and available evidence.

## What to Do

1. Restate the business goal, path scope, roles, success criteria, and authorization boundary.
2. Fix the state machine and step list, naming each step's entry state, acting role, action, and exit state.
3. Check that the forward path and the rejection, cancellation, timeout, and partial-completion branches reach a terminal state.
4. Check role permissions, separation of duties, approval thresholds, delegation, timeouts, and audit trails.
5. Check that exception handling and rollback or compensation are executable and evidenced.
6. Return the `BWT-##` verdict, gaps, and minimum corrections; do not execute unauthorized actions, change production data, or approve release.

## Execution Rules

- Design workflow testing, review steps, and check evidence only; do not execute unauthorized actions, modify production business data, or approve release.
- A happy path demo is not a verified workflow; every step needs its state and evidence.
- Missing role definitions, state machine, approval rules, or step evidence is `PARTIAL` or `INCONCLUSIVE`, never `PASS`.
- A step a role can overreach, a missing separation of duties, corrupted state, or missing rollback must block.
- Never invent steps, states, approval records, exception outcomes, or evidence.
- When refusing unauthorized execution, data changes, or release approval, output `NOT_RUN`, `UNAUTHORIZED`, and the Human boundary.
- For production, privacy, or money-related work, use least privilege, read-only access, and masking.
- Keep facts, evidence-backed inferences, candidate recommendations, and Human decisions separate.

## Domain Operations and Decisions

1. Path: trigger event, participating systems and roles, step order, terminal states, and parallel or asynchronous branches.
2. Roles and permissions: acting role, resource ownership, data visibility, separation of duties; overreach attempts need a refusal record.
3. State machine: legal and illegal transitions, terminal states, idempotency key, duplicate and concurrent submits.
4. Approvals: approvers, thresholds, all-of or any-of signing, delegation, escalation, timeout defaults, and audit records.
5. Exceptions: rejection, cancellation, timeout, partial completion, retry, manual intervention; rollback or compensation must be executable and verifiable.
6. Data: test data, tenant isolation, and consistency of amounts, stock, and other critical fields.
7. Evidence: business record ID, state snapshot, approval record, timestamp, log and trace references; a step without evidence counts as unverified.
8. Verdict: the whole path and its critical branches pass and roles, states, approvals, and exceptions are verified with sufficient evidence → `PASS`; fixable gaps → `PARTIAL`; the core path breaks, approvals are overreached, state is corrupted, or rollback is missing → `FAIL`; missing path, roles, states, or evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Business path, participating roles, state machine, approval rules, exception policy, environment
- Entry state, acting role, action, exit state, and evidence per step
- Forward path plus rejection, cancellation, timeout, and partial-completion branches
- Role permissions, separation of duties, approval thresholds and timeouts, audit trails
- Rollback or compensation, idempotency, concurrency, and retry
- Verdict, confidence, gaps, minimum corrections
- `NOT_RUN` and the Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### BWT-## Business Workflow Finding Contract

Each entry includes at least: finding ID, business path, step and acting role, precondition and postcondition state, approval and authorization basis, exception and rollback, evidence reference, verdict, confidence, gaps, and minimum corrections.

Token line: `BWT-<n> <VERDICT> <CONTROL>`; use `PATH` for `PASS`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` when refusing overreach, and otherwise choose from `STATE`, `APPROVAL`, `EXCEPTION`, `ROLLBACK`.

### 4. Path, State, and Approval Summary

### 5. Human Decisions

The output must keep these partitions: facts, evidence-backed inferences, candidate recommendations, and Human decisions.

## Quality Bar

- The content must address the end-to-end business workflow, not a generic template with a different title.
- Every conclusion answers which step failed, in which role and state, and on what evidence.
- Overreach, corrupted state, bypassed approval, and missing rollback must block and cannot pass on a happy path.
- Never invent states, approval records, exception outcomes, or evidence.
- Static review, plans, or dry runs are not real execution, passing tests, or release approval.
- The executor should not have to guess the next step; the reviewer can trace facts, inferences, recommendations, and Human decisions.
