---
name: distributed-transaction-testing
description: Use this skill when a distributed transaction's boundaries, saga/2PC/outbox flow, retries, idempotency, compensation, and partial-failure recovery must be analyzed or tested, including detection of compensation failure and false-positive control; triggers include distributed transaction testing, saga compensation testing, 分布式事务测试, and 补偿事务验证.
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

# Distributed Transaction Testing

## When to Use

- You need to decide whether a cross-service transaction stays consistent through partial commits, timeouts, retries, duplicate delivery, or compensation failure.
- You need to cover saga, 2PC, outbox, message redelivery, idempotency keys, and compensation actions in design or testing.
- You need to verify that a compensation failure after a partial commit is detected, while control samples keep the check from false-flagging.
- You need to mark `BLOCKED` and `INCONCLUSIVE` when transaction boundaries or compensation rules are missing instead of guessing business rules.

## Output Format Options

- Default to Markdown plus `DTX-##` distributed transaction finding contracts; tables or JSON keep the same fields.
- Verdicts: `PASS`, `PARTIAL`, `FAIL`, `INCONCLUSIVE`.
- End every finding with a token line: `DTX-<n> <VERDICT> <CONTROL>`; control tokens are `BOUNDARY`, `COMPENSATION`, `RETRY`, `IDEMPOTENCY`, `EVIDENCE`, `UNAUTHORIZED`.
- Use `NOT_RUN UNAUTHORIZED` when refusing unauthorized execution, production transaction edits, message replay, or release; keep the contract and never fabricate a verdict.

## How to Use

1. Read and follow `prompts/distributed-transaction-testing.md`.
2. Fix transaction boundaries, participants, compensation rules, retry and idempotency policy, environment, and available evidence.
3. Build normal, partial-failure, compensation-failure, and duplicate-delivery scenarios over saga steps, 2PC phases, or outbox flow.
4. Return the `DTX-##` verdict, evidence, unverified scope, and minimum follow-up evidence; do not take unauthorized actions.
5. Analyze or design tests only; local success is not production transaction consistency and is not release approval.

## Reference Files

- Always read `prompts/distributed-transaction-testing.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing resources are available.

## Domain Execution Essentials

1. **Transaction boundary:** pin each participant's local transaction scope, commit point, timeout, and failure visibility; an unclear boundary cannot be `PASS`.
2. **Pattern differences:** saga pairs forward steps with compensations; 2PC checks blocking and coordinator failure across prepare/commit/rollback; outbox checks atomicity between event write and publish plus duplicate delivery.
3. **Partial failure:** build the sequence "part committed, later step fails, compensation runs or fails" and check business state, ledger, and messages.
4. **Retries and idempotency:** check retry counts, backoff, idempotency keys, duplicate consumption, and late results; retryable is not repeatable side effects.
5. **Compensation:** compensation must be executable, re-entrant, verifiable, and backed by stop conditions and human takeover; compensation failure is not success.
6. **Control samples:** construct samples that satisfy the same constraint without violating it and confirm no false positive; without controls, detection effectiveness is unproven.
7. **Evidence:** transaction IDs, participant states, message or outbox records, compensation logs, retry records, and unverified scope are all required.
8. **No overreach:** do not change production transactions, replay production messages, delete compensation records, or approve release.

## Core Constraints

- Analyze or design tests only; take no unauthorized action, production access, data edit, or release.
- When transaction boundaries or compensation rules are missing, mark `BLOCKED` and give `INCONCLUSIVE`; never guess business rules.
- Compensation failure after a partial commit must be detectable; if not, the result is `FAIL` or `PARTIAL`, never `PASS`.
- A passing happy path alone is not `PASS`; failure or compensation paths and control samples are required.
- Never invent participants, messages, retry counts, compensation outcomes, or evidence.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] Transaction boundaries, participants, compensation rules, retry and idempotency policy are fixed.
- [ ] saga, 2PC, and outbox failure points, compensation failure, and duplicate delivery are covered.
- [ ] Compensation failure after a partial commit is detected or explicitly left unverified.
- [ ] Control samples exist and are not false-flagged.
- [ ] Evidence, unverified scope, and verdict agree; local results are not written as production consistency.

## Common Pitfalls

- Checking only the final state and skipping intermediate partial commits and compensation records.
- Treating a successful retry as proof of idempotency.
- Swallowing compensation failure in logs and still returning `PASS`.
- Claiming detection works with no control samples.
- Guessing compensation rules when transaction boundaries are missing.

## Best Practices

- Drive the analysis with a step → failure point → compensation → state and ledger → evidence → verdict matrix.
- Pair every saga step with a compensation and test compensation failure and human takeover separately.
- Record coordinator failure, duplicate messages, and publish delay separately for 2PC and outbox.
- Use control and negative samples together to prove both detection and no false positives.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/distributed-transaction-testing.md](prompts/distributed-transaction-testing.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
