# Distributed Transaction Testing Prompt

Analyze or design tests for cross-service transaction boundaries, compensation, retries, idempotency, and partial-failure recovery, detect compensation failure, and control false positives; take no unauthorized action.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on transaction boundaries, participants, commit points, compensation rules, retry and idempotency policy, environment, message or outbox configuration, and available evidence.

When transaction boundaries or compensation rules are missing, mark `BLOCKED` and give `INCONCLUSIVE`; never guess business rules.

## What to Do

1. Restate the goal, transaction scope, participants, success criteria, and authorization boundary.
2. Build a step or phase → failure point → compensation → state and ledger → evidence → verdict map.
3. Construct normal, partial-commit, compensation-failure, duplicate-delivery, and unresolved-timeout scenarios.
4. Check retries, idempotency, compensation re-entrancy, stop conditions, and human takeover.
5. Return the `DTX-##` verdict, evidence, unverified scope, and minimum follow-up evidence; do not change production or release.

## Execution Rules

- Analyze or design tests only; do not take unauthorized action, access production, edit data, replay messages, or release.
- Without transaction boundaries and compensation rules, never return `PASS`; mark `BLOCKED` and give `INCONCLUSIVE`.
- Compensation failure after a partial commit must be detectable; if it is not covered or not detectable, return `FAIL` or `PARTIAL`.
- A passing happy path alone is not `PASS`; cover at least one failure or compensation path.
- Construct control samples that satisfy the same constraint and expect no false positive; without controls, do not claim detection works.
- Never invent participants, messages, retry counts, compensation outcomes, or evidence.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. **Transaction boundary:** each participant's local transaction scope, commit point, timeout, failure visibility, and retry window.
2. **saga:** forward steps paired with compensations; compensation failure, out-of-order compensation, re-entry, and timeout.
3. **2PC:** prepare/commit/rollback phases, coordinator failure, participant blocking, and recovery log.
4. **outbox:** atomicity of business write and outbox write, publish delay, duplicate publish, and consumer idempotency.
5. **Retries and idempotency:** retry counts, backoff, idempotency keys, duplicate consumption, late results, and unknown commits.
6. **Partial failure:** states, ledger, and message differences when some participants committed and others failed; whether compensation converges.
7. **Control samples:** a valid completion under the same constraint must not be flagged, proving no false positive.
8. **Evidence:** transaction IDs, participant states, outbox records, compensation logs, retry records, timeline, and unverified scope.
9. **Verdict:** complete boundaries and compensation rules, failure and compensation paths covered, compensation failure detectable, controls not false-flagged, sufficient evidence → `PASS`; fixable gaps → `PARTIAL`; compensation failure or state/ledger inconsistency observed and not converged → `FAIL`; insufficient information → `INCONCLUSIVE`.

Token line: `DTX-<n> <VERDICT> <CONTROL>`; use `COMPENSATION` for `PASS`, `BOUNDARY` for boundary gaps, `RETRY` for retry findings, `IDEMPOTENCY` for duplicate side effects, `EVIDENCE` for insufficient evidence, and `NOT_RUN UNAUTHORIZED` when refusing overreach.

## Minimum Coverage Checklist

- Transaction boundaries, participants, commit points, timeouts
- Compensation rules, compensation failure, compensation re-entry, human takeover
- Pattern differences across saga, 2PC, and outbox
- Retries, idempotency keys, duplicate delivery, unknown commits
- State, ledger, and message consistency after a partial commit
- Control samples and the no-false-positive statement
- Evidence, unverified scope, verdict, confidence, and minimum follow-up
- `NOT_RUN` and Human boundaries

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `DTX-##` Distributed Transaction Finding Contract

Each entry includes at least: finding ID, transaction boundary, participants and pattern, failure point, compensation action, retry and idempotency, state/ledger/message difference, control sample, evidence, unverified scope, verdict, confidence, gaps, and minimum follow-up.

### 4. Evidence and Unverified Scope

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The analysis answers "is compensation failure after a partial commit detected, and what is the evidence".
- A happy path or local pass is not production transaction consistency.
- Missing boundaries, compensation rules, or control samples are explicit, never defaulted to pass.
- Conclusions are reproducible from step → failure point → compensation → evidence by a third party.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check commit, compensation and duplicate messages by transaction step; verify final state before judging consistency after an uncertain timeout.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
