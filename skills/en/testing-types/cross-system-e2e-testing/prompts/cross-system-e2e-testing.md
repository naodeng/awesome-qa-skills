# Cross-System E2E Testing Prompt

Verify that a multi-system end-to-end flow can complete under contract, identity, data handoff, timing, compensation, and observability constraints; do not execute unauthorized actions, modify production systems, or approve release.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the system list and boundaries, contract versions, identity and tenant model, data mapping, timing assumptions, environment, traces, and available evidence.

## What to Do

1. Restate the business goal, chain scope, participating systems, success criteria, and authorization boundary.
2. Fix the system list and the system pair per hop, naming the contract version, identity subject, data mapping, and timing expectation.
3. Check each hop for contract, identity propagation, data handoff, timing and retry, compensation, and observability.
4. Cover the critical failure branches: rejection, timeout, retry, out-of-order delivery, duplicate delivery, and partial failure.
5. Locate the first break and separate contract, identity, data, timing, compensation, and observability gaps.
6. Return the `XSE-##` verdict, gaps, and minimum corrections; do not execute unauthorized actions, change production, or approve release.

## Execution Rules

- Design end-to-end testing, review hop by hop, and check evidence only; do not execute unauthorized actions, modify production systems, or approve release.
- Passing single-system tests or a single HTTP 200 hop is not a passing cross-system chain.
- Missing system list, contract versions, identity model, trace, or hop evidence is `PARTIAL` or `INCONCLUSIVE`, never `PASS`.
- Identity overreach or loss, data loss or duplication, inconsistent timing without compensation, or a broken chain must block.
- A conclusion that cannot be attributed by trace is capped at `PARTIAL`; never turn correlation into causation.
- Never invent calls, contracts, traces, timing, compensation results, or reconciliation records.
- When refusing unauthorized execution, production changes, or release approval, output `NOT_RUN`, `UNAUTHORIZED`, and the Human boundary.
- Use synthetic or masked data; keep facts, evidence-backed inferences, candidate recommendations, and Human decisions separate.

## Domain Operations and Decisions

1. System boundary: participating systems, versions, environments, every cross-system hop, the owner per hop, and the chain terminal state.
2. Contracts: request, response, and event schemas, required fields, enums, version compatibility, semantics, and units; contract drift is recorded separately.
3. Identity: user and service identity, token exchange, tenant and subject propagation per hop, delegation, and least privilege; overreach or a lost subject blocks.
4. Data handoff: field mapping, precision, time zone, encoding, idempotency key, de-duplication, ordering, and masking of sensitive fields.
5. Timing: sync and async, timeouts, retry and backoff, out-of-order delivery, duplicate delivery, eventual consistency, and clock skew; a defect needs timestamps or trace evidence.
6. Compensation: partial failure, saga or compensating transactions, rollback, dead letters, and manual reconciliation; an uncompensated partial failure cannot be `PASS`.
7. Observability: trace and correlation IDs, logs, metrics, and audit per hop; record input, output, and evidence per hop.
8. Verdict: the whole chain and its critical failure branches pass and contracts, identity, data, timing, compensation, and observability all hold → `PASS`; fixable gaps or unverified hops → `PARTIAL`; identity overreach, data loss or duplication, an uncompensated partial failure, or a broken chain → `FAIL`; missing system list, trace, or hop evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- System list, boundaries, versions, environment, system pair and owner per hop
- Contract version, identity subject, data mapping, and timing expectation per hop
- Request, response, and event schemas with fields, enums, and version compatibility
- Identity propagation, token exchange, tenant, and least privilege
- Data handoff, idempotency, de-duplication, ordering, and masking
- Failure branches: rejection, timeout, retry, out-of-order, duplicate delivery, partial failure
- Compensation, rollback, dead letters, and manual reconciliation
- Trace, correlation IDs, logs, and audit evidence
- Verdict, first break, confidence, gaps, minimum corrections
- `NOT_RUN` and the Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### XSE-## Cross-System End-to-End Finding Contract

Each entry includes at least: finding ID, system pair and hop, contract version, identity subject and tenant, data mapping, timing and retry, compensation and rollback, trace reference, verdict, confidence, gaps, and minimum corrections.

Token line: `XSE-<n> <VERDICT> <CONTROL>`; use `CONTRACT` for `PASS`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` when refusing overreach, and otherwise choose from `IDENTITY`, `HANDOFF`, `TIMING`, `COMPENSATION`, `TRACE`.

### 4. Hop Summary and First Break

### 5. Human Decisions

The output must keep these partitions: facts, evidence-backed inferences, candidate recommendations, and Human decisions.

## Quality Bar

- The content must address the cross-system end-to-end chain, not a generic template with a different title.
- Every conclusion answers which hop failed, under which contract, identity, and timing, on what evidence, and whether the next hop was affected.
- Identity overreach, data loss or duplication, and uncompensated partial failures must block and cannot pass on single-system results.
- Never invent calls, contracts, traces, timing, or compensation results.
- Static review, plans, or dry runs are not real execution, passing tests, or release approval.
- The executor should not have to guess the next step; the reviewer can trace facts, inferences, recommendations, and Human decisions.
