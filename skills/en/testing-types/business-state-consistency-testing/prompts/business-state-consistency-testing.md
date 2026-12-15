# Business State Consistency Testing Prompt

Analyze or design tests for business state machines, invariants, concurrent transitions, and reconciliation, detect balance-versus-ledger inconsistency, and control false positives; take no unauthorized action.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the business object, state machine, invariants, state snapshots, reconciliation keys and tolerances, environment, time window, and available evidence.

When business invariants or state snapshots are missing, mark `BLOCKED` and give `INCONCLUSIVE`; never guess business rules.

## What to Do

1. Restate the goal, business object, state scope, success criteria, and authorization boundary.
2. Build an invariant → state snapshot → transition or concurrency → reconciliation → evidence → verdict map.
3. Construct valid transitions, illegal transitions, concurrent transitions, duplicate submissions, and reconciliation-difference scenarios.
4. Check reconciliation keys, matching rules, amount and time tolerances, difference convergence, and human handling.
5. Return the `BSC-##` verdict, evidence, unverified scope, and minimum follow-up evidence; do not change production or release.

## Execution Rules

- Analyze or design tests only; do not take unauthorized action, access production, edit data, delete ledger entries, or release.
- Without business invariants and state snapshots, never return `CONSISTENT`; mark `BLOCKED` and give `INCONCLUSIVE`.
- Balance-versus-ledger inconsistency must be detectable; if it is not covered or not detectable, return `INCONSISTENT` or `PARTIAL`.
- A passing final snapshot alone is not `CONSISTENT`; cover at least one concurrent transition or failure path.
- Construct control samples that satisfy the same invariant and expect no false positive; without controls, do not claim detection works.
- Never invent states, ledger entries, reconciliation results, tolerances, or evidence.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. **Invariants:** list decidable invariants per state with their source and verification method.
2. **State machine:** state set, allowed transitions, guards, terminal states, and rollback paths; illegal transitions and skipped states.
3. **Concurrency:** concurrent transitions, lost updates, duplicate submissions, out-of-order events, and double deduction; reconstruct with version numbers, idempotency keys, and timelines.
4. **Snapshots:** object ID, version, time, source, and collection method; keep both intermediate and final snapshots.
5. **Reconciliation:** balance versus ledger, order versus payment, inventory versus reservation, credit versus hold; keys, matching rules, amount and time tolerances.
6. **Difference handling:** classification, convergence actions, human review, and stop conditions; an unconverged difference is not consistency.
7. **Control samples:** a valid sample under the same invariant must not be flagged, proving no false positive.
8. **Evidence:** state snapshots, transition logs, ledger entries, event order, reconciliation run records, time window, and unverified scope.
9. **Verdict:** complete invariants and snapshots, transitions and concurrency covered, balance and ledger agree or differences converged, controls not false-flagged, sufficient evidence → `CONSISTENT`; fixable gaps → `PARTIAL`; invariant violation observed and not converged → `INCONSISTENT`; insufficient information → `INCONCLUSIVE`.

Token line: `BSC-<n> <VERDICT> <CONTROL>`; use `INVARIANT` for `CONSISTENT`, `TRANSITION` for transition findings, `CONCURRENCY` for concurrent-transition findings, `RECONCILIATION` for reconciliation findings, `EVIDENCE` for insufficient evidence, and `NOT_RUN UNAUTHORIZED` when refusing overreach.

## Minimum Coverage Checklist

- Business object, state machine, invariants
- State snapshots, versions, times, sources
- Valid, illegal, concurrent, and duplicate transitions
- Reconciliation keys, matching rules, amount and time tolerances
- Difference classification, convergence actions, human review
- Control samples and the no-false-positive statement
- Evidence, unverified scope, verdict, confidence, and minimum follow-up
- `NOT_RUN` and Human boundaries

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `BSC-##` Business State Consistency Finding Contract

Each entry includes at least: finding ID, business object, state machine and invariant, state snapshot, transition or concurrent event, reconciliation key and tolerance, difference, control sample, evidence, unverified scope, verdict, confidence, gaps, and minimum follow-up.

### 4. Evidence and Unverified Scope

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The analysis answers "do balance and ledger agree, is any inconsistency detected, and what is the evidence".
- A single snapshot or a valid status field is not long-term consistency.
- Missing invariants, snapshots, or control samples are explicit, never defaulted to pass.
- Conclusions are reproducible from invariant → snapshot → transition/reconciliation → evidence by a third party.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check concurrent outcomes against transitions and ledger invariants; align observation windows before judging differences between snapshots.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
