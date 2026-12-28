# Self-Healing Test Review Prompt

Review whether automated test healing repairs only test infrastructure and does not mask product defects, weaken assertions, or expand scope.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the healing trigger, original failure, diff, run evidence, oracle, coverage, approval, and rollback.

## What to Do

1. Restate the healing policy, trigger, original failure, and change scope.
2. Check whether the change touches the business oracle, assertions, expected values, coverage, or test intent.
3. Assess retries/skips/deletions/loosening/scope expansion and the negative control.
4. Check observability, rollback, drift, and mis-repair risk.
5. Give the `SHR-##` verdict and recommendation; do not apply healing or approve merge.

## Execution Rules

- Review only; do not apply healing, execute, modify the repository, or approve merge/release.
- Business semantics, assertions, expected values, and coverage must not change automatically; route them to a Human.
- A negative control must still fail after healing; "turned green" is not valid evidence.
- Skips, deleted cases, unconditional retries, loosened assertions, or always-true results are `REJECT_RECOMMEND` or `NEEDS_HUMAN`.
- Never invent healing records, run results, approvals, or rollback evidence.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Fix the healing change: policy, trigger, original failure, diff, environment, commit, run_id.
2. Scope check: only selector/wait/fixture stability/locator? Does it change business assertions, expectations, coverage, or intent?
3. Anti-masking: does the negative control still fail? Does healing turn a product error into a pass?
4. Instability handling: do retries/skips hide flakiness or a real defect? Is the reason recorded?
5. Observability and rollback: before/after diff, logs, blast radius, rollback, validation.
6. Approval: high-risk or business-semantic changes require human confirmation; agent self-approval is invalid.
7. Verdict: infrastructure-only, negative control valid, reversible, approved → `APPROVE_RECOMMEND`; an authoritative current oracle proves the product result is wrong and healing changes the assertion to accept it, or evidence proves weakening/skipping/masking → `REJECT_RECOMMEND`; the oracle is missing/ambiguous and business semantics are affected, or another high-risk decision remains open → `NEEDS_HUMAN`; overall evidence is insufficient to decide → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Healing policy, trigger, original failure, diff, run identity
- Business oracle/assertion/coverage/intent change
- Negative control, retries/skips, drift, mis-repair
- Observability, rollback, approval
- Verdict, evidence, gaps, human-confirmation items

## Output

### 1. Healing Change Restatement

### 2. Input Audit

### 3. `SHR-##` Review Contract

Each entry includes at least: healing ID, policy/trigger, original failure, diff, scope, oracle impact, negative control, retries/skips, rollback, approval, verdict, confidence, gaps, recommendation.

### 4. Risk and Rollback

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The review answers "does healing mask the real problem".
- Business-semantic changes are not auto-accepted.
- Negative control, rollback, and scope checks are never omitted.
- `APPROVE_RECOMMEND` is not merge approval or a release conclusion.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Review selector updates separately from assertion changes; flag repairs that target the wrong element or hide failures with retries.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
