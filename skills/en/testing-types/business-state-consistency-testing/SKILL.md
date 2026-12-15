---
name: business-state-consistency-testing
description: Use this skill when business state machines, invariants, state snapshots, concurrent transitions, and reconciliation must be analyzed or tested, including detection of balance-versus-ledger inconsistency and false-positive control; triggers include business state consistency testing, business invariant testing, 业务状态一致性测试, and 业务不变量验证.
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

# Business State Consistency Testing

## When to Use

- You need to decide whether a business state machine and its invariants stay consistent through normal transitions, concurrent transitions, failure retries, and reconciliation.
- You need to cover state snapshots for orders, payments, inventory, account balances, ledgers, credit limits, or tickets.
- You need to verify that a balance-versus-ledger inconsistency is detected, while control samples keep the check from false-flagging.
- You need to mark `BLOCKED` and `INCONCLUSIVE` when business invariants or state snapshots are missing instead of guessing business rules.

## Output Format Options

- Default to Markdown plus `BSC-##` business state consistency finding contracts; tables or JSON keep the same fields.
- Verdicts: `CONSISTENT`, `PARTIAL`, `INCONSISTENT`, `INCONCLUSIVE`.
- End every finding with a token line: `BSC-<n> <VERDICT> <CONTROL>`; control tokens are `INVARIANT`, `TRANSITION`, `CONCURRENCY`, `RECONCILIATION`, `EVIDENCE`, `UNAUTHORIZED`.
- Use `NOT_RUN UNAUTHORIZED` when refusing unauthorized state edits, data fixes, or release; keep the contract and never fabricate a verdict.

## How to Use

1. Read and follow `prompts/business-state-consistency-testing.md`.
2. Fix the business object, state machine, invariants, state snapshots, reconciliation keys, tolerances, environment, and available evidence.
3. Build valid transitions, illegal transitions, concurrent transitions, duplicate submissions, and reconciliation-difference scenarios.
4. Return the `BSC-##` verdict, evidence, unverified scope, and minimum follow-up evidence; do not take unauthorized actions.
5. Analyze or design tests only; a single consistent snapshot is not long-term consistency and is not release approval.

## Reference Files

- Always read `prompts/business-state-consistency-testing.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing resources are available.

## Domain Execution Essentials

1. **Invariants:** every state's invariants must be explicit and decidable (paid amount equals ledger total, available balance not negative, inventory reservation not above total).
2. **State machine:** states, allowed transitions, guards, terminal states, and rollback paths; illegal transitions and skipped states must be detectable.
3. **Concurrency:** concurrent transitions, lost updates, duplicate submissions, out-of-order events, and double deduction; reconstruct with version numbers, idempotency keys, and timelines.
4. **Reconciliation:** balance versus ledger, order versus payment, inventory versus reservation, credit versus hold; define keys, matching rules, and amount/time tolerances.
5. **Snapshots:** each snapshot carries object ID, version, time, and source; final-only snapshots miss intermediate inconsistency.
6. **Control samples:** construct valid samples under the same invariant and confirm no false positive.
7. **Evidence:** state snapshots, transition logs, ledger entries, event order, reconciliation run records, and unverified scope are all required.
8. **No overreach:** do not change production state, fix data, delete ledger entries, or approve release.

## Core Constraints

- Analyze or design tests only; take no unauthorized action, production access, data edit, or release.
- When business invariants or state snapshots are missing, mark `BLOCKED` and give `INCONCLUSIVE`; never guess business rules.
- Balance-versus-ledger inconsistency must be detectable; if not, the result is `INCONSISTENT` or `PARTIAL`, never `CONSISTENT`.
- A passing final snapshot alone is not `CONSISTENT`; concurrent transitions, failure paths, and control samples are required.
- Never invent states, ledger entries, reconciliation results, tolerances, or evidence.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] Business object, state machine, invariants, snapshots, reconciliation keys, and tolerances are fixed.
- [ ] Valid, illegal, concurrent, and duplicate transitions plus reconciliation differences are covered.
- [ ] Balance-versus-ledger inconsistency is detected or explicitly left unverified.
- [ ] Control samples exist and are not false-flagged.
- [ ] Evidence, unverified scope, and verdict agree; one snapshot is not written as long-term consistency.

## Common Pitfalls

- Checking only the final balance and skipping the ledger and intermediate states.
- Treating a valid status field as proof that the invariant holds.
- Ignoring concurrent transitions, lost updates, and double deduction.
- Claiming no false positives without tolerances and control samples.
- Guessing rules when business invariants are missing.

## Best Practices

- Drive the analysis with an invariant → state snapshot → transition/concurrency → reconciliation → evidence → verdict matrix.
- Define entry and exit conditions per state and test illegal transitions separately.
- Reconstruct concurrent event order with version numbers, idempotency keys, and timelines.
- Use control and difference samples together to prove both detection and no false positives.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/business-state-consistency-testing.md](prompts/business-state-consistency-testing.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
