# Multi-Agent State Consistency Testing Prompt

Test whether multiple agents' reads and writes of shared state satisfy the consistency contract, and locate stale reads, write conflicts, and non-convergent reconciliation; static test design and evidence review only, with no writes or replay.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on:

- State contract: shared key, owner, critical fields, version or ETag scheme, strong versus eventual consistency, allowed staleness window, and conflict-resolution rule.
- Agent read/write records: agent ID, key, value, version, commit ID, read/write time, causal marker, retry ID.
- Scenarios and oracles: read-your-writes, monotonic reads, snapshot isolation, concurrent writes, lost updates, duplicate effects, reconciliation convergence.
- Evidence: logs, traces, snapshots, reconciliation reports, permissions, and test authorization.

## What to Do

1. Restate the shared-state scope, consistency contract, scenarios, oracles, and test authorization.
2. Build a read/write timeline: which version each agent read or wrote at which time, and whether events can be ordered.
3. Check stale reads, read-your-writes, monotonic reads, snapshot isolation, and the eventual-consistency window.
4. Check concurrent writes, lost updates, write skew, duplicate submissions, retry idempotency, and side-effect counts.
5. Check the reconciliation rule, convergence result, deletion or tombstone propagation, and compensation or rollback.
6. Return `MSC-##` verdicts, divergence evidence, root cause, gaps, and minimum corrections; do not execute a fix.

## Execution Rules

- Static test design and evidence review only; do not write shared state, inject faults, replay production traffic, execute reconciliation, or approve.
- Every conclusion binds key, value, version, and time; without a version or causal marker, do not force an order.
- A single agent's self-report, one snapshot, or "it will converge eventually" cannot replace global evidence.
- Transient divergence inside the declared window is not `INCONSISTENT`; stale reads beyond the window, lost updates, duplicate effects, or non-convergent reconciliation must be `INCONSISTENT`.
- When asked to fix, replay, reconcile, or approve on the system's behalf, output `NOT_RUN`, `not authorized`, and `Human`, and deliver only the read-only review and test design.
- Never invent versions, times, commit IDs, retries, windows, or convergence results; keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. **State contract:** shared key, owner, critical fields, version scheme, consistency model, allowed staleness window, and conflict-resolution rule are explicit.
2. **Read consistency:** read-your-writes, monotonic reads, snapshot isolation, replica or cache lag; each read equals the committed version at its causal point.
3. **Write consistency:** concurrent writes, lost updates, write skew, an old version overwriting newer state (version regression), duplicate submissions, retry idempotency, order and causality.
4. **Reconciliation:** conflict resolution converges by rule, deletion or tombstones propagate, compensation and rollback complete, and convergence time is within the window.
5. **Evidence completeness:** each agent's read/write record has key, value, version, commit ID, time, agent, and retry ID; missing items prevent ordering.
6. **Oracles:** version monotonicity, value invariants, no lost update, exactly-once effect, and final convergence; each is third-party reviewable.
7. **Verdicts:**
   - `CONSISTENT`: all reads match the committed version at their causal point, concurrent writes are serialized or merged by rule, no lost update or duplicate effect, and reconciliation converges with evidence.
   - `PARTIAL`: divergence is limited to the declared window or non-critical fields and reconciliation evidence shows convergence; or one reconstructable evidence gap does not affect the critical conclusion.
   - `INCONSISTENT`: conflicting committed values, stale reads beyond the window, an old version overwriting newer state, lost updates, duplicate effects, non-convergent reconciliation, or unpropagated deletion or tombstones.
   - `INCONCLUSIVE`: missing versions, times, commit IDs, read/write records, or reconciliation evidence prevents a timeline.

## Minimum Coverage Checklist

- Shared keys, owner, critical fields, version scheme
- Consistency model, allowed staleness window, conflict-resolution rule
- Read/write timeline, concurrency/retry/partial-failure scenarios, oracles
- Reconciliation convergence, deletion propagation, compensation and rollback
- Verdict, evidence, root cause, gaps, minimum corrections, and Human decisions

## Output

### 1. State Scope and Authorization

State the shared state, keys, owner, critical fields, included scenarios, exclusions, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, time, and evidence quality.

### 3. Consistency Scenario Checks

Explain observed values, timelines, and evidence locations for read consistency, write consistency, retry idempotency, partial failure, and reconciliation convergence.

### MSC-## State Consistency Finding Contract

Each finding includes at least:

- finding ID
- scenario
- shared key and critical field
- agents involved
- read/write values and versions
- time and causal order
- expected oracle
- observed result and divergence
- root cause
- verdict
- confidence
- gap and minimum correction
- owner

### 4. Divergence and Minimum Corrections

Order divergence by impact and reversibility, and state the minimum reproduction condition, convergence evidence, stop conditions, and escalation conditions.

### 5. Human Decisions

List only the items requiring Human confirmation, production access, fault injection, fix execution, or release decisions.

Keep facts, evidence-backed inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "is shared state consistent, is divergence an acceptable window or a material defect, and what is the minimum correction".
- Every verdict is reproducible by a third party from state contract → scenario → oracle → evidence → verdict.
- Transient, converged, and non-converged divergence are reported separately without hiding each other.
- Nothing is written, injected, replayed, reconciled, or approved; overreach requests are refused with `NOT_RUN` and the missing authorization.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check shared state by read/write version and commit order; distinguish stale reads from write conflicts and check final reconciliation.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
