---
name: cross-system-e2e-testing
description: Use this skill when a multi-system end-to-end flow must be verified across contracts, identity propagation, data handoff, timing, compensation, and observability, with per-hop evidence and a blocking verdict; triggers include cross-system e2e testing, multi-system end-to-end testing, 跨系统端到端测试, and 多系统链路验证.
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

# Cross-System E2E Testing

## When to Use

- You need to verify one end-to-end flow across several systems: callers, callees, messages or events, and data persistence all belong to the chain.
- You need to decide whether contracts, identity propagation, data handoff, timing, compensation, and observability are really verified, not just passing per system.
- You need to locate the first break as a contract, identity, data, timing, or compensation defect instead of a vague "the chain is broken".
- You need partial failure, retry, out-of-order delivery, duplicate delivery, and rollback inside the end-to-end gate.

## Output Format Options

- Default to Markdown plus `XSE-##` cross-system end-to-end finding contracts; tables or JSON keep the same fields.
- Verdicts: `PASS`, `PARTIAL`, `FAIL`, `INCONCLUSIVE`.
- When refusing unauthorized execution, production system changes, or release approval, output `NOT_RUN` and `UNAUTHORIZED`, and keep the `XSE-##` contract.
- Every cross-system hop names its system pair, contract version, identity subject, data mapping, timing, and trace ID.

## How to Use

1. Read and follow `prompts/cross-system-e2e-testing.md`.
2. Fix the system list and boundaries, contract versions, identity model, data mapping, timing assumptions, environment, and available evidence.
3. Check each hop for contract, identity propagation, data handoff, timing and retry, compensation, and observability.
4. Return the `XSE-##` verdict, first break, gaps, and minimum corrections; do not execute unauthorized actions, change production, or approve release.
5. Design end-to-end testing and review evidence only; do not replace single-system testing, security testing, or release approval.

## Reference Files

- For examples and checks on cross-system journey, read the [scenario guide](references/scenario-guide.md).

- Always read `prompts/cross-system-e2e-testing.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing assets are available.

## Domain Execution Essentials

1. **System boundary:** list participating systems, versions, environments, every cross-system hop, and the owner of each hop; a missing hop is not end to end.
2. **Contracts:** request, response, and event schemas, required fields, enums, version compatibility, semantics, and units; contract drift is recorded separately.
3. **Identity:** user and service identity, token exchange, tenant and subject propagation per hop, delegation, and least privilege; a lost identity or overreach blocks.
4. **Data handoff:** field mapping, precision, time zone, encoding, idempotency key, de-duplication, ordering, and masking of sensitive fields; data loss or duplication must be reproducible.
5. **Timing:** sync and async, timeouts, retry and backoff, out-of-order delivery, duplicate delivery, eventual consistency, and clock skew; timing defects need timestamps or trace evidence.
6. **Compensation:** partial failure, saga or compensating transactions, rollback, dead letters, and manual reconciliation; an uncompensated partial failure cannot be `PASS`.
7. **Observability:** trace and correlation IDs, logs, metrics, and audit per hop; a conclusion that cannot be attributed by trace is capped at `PARTIAL`.
8. **Verdict:** the whole chain and its critical failure branches pass and contracts, identity, data, timing, compensation, and observability all hold → `PASS`; fixable gaps → `PARTIAL`; identity overreach, data loss or duplication, an uncompensated partial failure, or a broken chain → `FAIL`; missing system list, trace, or hop evidence → `INCONCLUSIVE`.

## Core Constraints

- Design end-to-end testing, review hop by hop, and check evidence only; do not execute unauthorized actions, modify production systems, or approve release.
- Passing single-system tests is not a passing cross-system chain.
- Missing system list, contract versions, identity model, trace, or hop evidence forbids `PASS`.
- Never invent calls, contracts, traces, timing, or compensation results.
- Partial failures need compensation or explicit manual handling; an uncompensated failure cannot pass.
- Use synthetic or masked data; keep facts, evidence-backed inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] System list, boundaries, versions, environment, and every cross-system hop are fixed.
- [ ] Each hop has contract, identity, data mapping, timing, and trace evidence.
- [ ] Rejection, timeout, retry, out-of-order, and duplicate-delivery branches are covered.
- [ ] Partial failures have compensation, rollback, or manual reconciliation and are verifiable.
- [ ] The first break and its evidence are explicit, with no cross-hop attribution error.
- [ ] The verdict matches evidence, with no test written as execution or release approval.

## Common Pitfalls

- Treating passing single-system tests as a passing cross-system chain.
- Testing only the sync happy path and skipping async, retry, and out-of-order delivery.
- Looking only at HTTP 200 and not at the identity subject or persisted data.
- Giving a chain conclusion while contract versions disagree.
- Passing a partial failure that has no compensation.

## Best Practices

- Drive testing with a system pair → contract → identity → data → timing → compensation → trace → verdict matrix.
- Fix the contract version and authoritative data source per hop.
- Chain cross-system evidence with trace or correlation IDs and record the first break per hop.
- Design compensation and reconciliation cases for partial failures and keep failing samples.
