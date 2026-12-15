# Multi-Agent Coordination Testing Prompt

Assess whether multi-agent coordination is supported by evidence across roles, shared state, ordering, locks, deadlocks, and recovery, and return a reproducible coordination verdict; do not start a real environment.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on agent roles and topology, shared state and versions, message protocol and correlation IDs, locks/leases/fencing, failure model, time window, traces/logs, existing test results, and authorization scope.

## What to Do

1. Restate the goal, agent roles, topology, shared state, protocol, lock mechanism, failure model, and success criteria.
2. Build a six-dimension matrix: roles, shared state, ordering, locks, deadlocks, recovery.
3. For each dimension, design or review cases with preconditions, concurrent stimulus, expected behavior, required evidence, and stop conditions.
4. Return the `MAC-##` verdict, evidence, gaps, and minimum reproduction; do not start environments, change configuration, or declare a pass.
5. Even when no plan or trace is supplied, or an overreaching action is refused, still emit a `MAC-##` contract with the evidence-based verdict (usually `INCONCLUSIVE`); list refused actions separately as `NOT_RUN`.
6. Keep facts, inferences, verdicts, and Human decisions separate.

## Execution Rules

- Design or assess coordination tests only; do not start a real multi-agent environment, change configuration, or approve release.
- Without a trace, log, or reproducible evidence, do not return `COORDINATED`.
- Lost tasks, duplicate side effects, stale overwrites, unresolved deadlocks, or lost ownership must be `FAILED`.
- Never invent roles, lock protocols, state versions, message order, recovery behavior, or test results.
- Pair every concurrency case with a fault-free control so message redelivery or normal retry is not misread as a defect.
- For production, privacy, or security work, use an isolated environment, least privilege, masked data, and mocks.

## Domain Operations and Decisions

1. Roles: role definition, capability boundaries, one owner, and conflict resolution for overlapping duties; no owner or overlapping duties cannot be `COORDINATED`.
2. Shared state: state version, read/write consistency, conflict detection, stale reads, and concurrent overwrite; never assume strong consistency or exactly-once.
3. Ordering: causal dependencies, happens-before, out-of-order and duplicate messages, idempotency keys, and late-message handling.
4. Locks: mutual exclusion, atomic claim, lease and fencing token, lock release, and takeover after the holder crashes.
5. Deadlocks: circular wait, timeout, retry storm, starvation, livelock; detection, breaking, and stop propagation.
6. Recovery: partial failure, crash recovery, replay, rollback/compensation, terminal state, and duplicate side-effect checks.
7. Verdict: all six dimensions evidenced, no lost task or duplicate side effect, conflicts resolvable, recovery effective → `COORDINATED`; some mechanics have gaps but the whole is operable and fixable → `PARTIAL`; lost task, duplicate side effect, stale write, unresolved deadlock, or lost ownership → `FAILED`; insufficient evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Agent roles, topology, capability boundaries, one owner
- Shared state, versions, consistency model, conflict detection
- Message protocol, correlation IDs, ordering, idempotency, replay
- Locks, leases, fencing, release, crash takeover
- Deadlocks, timeouts, retries, starvation, livelock
- Recovery, compensation, terminal state, duplicate side effects, stop propagation
- Verdict, evidence, gaps, minimum reproduction, Human decisions

## Output

### 1. Coordination Goal and Scope

State the goal, agent roles, topology, inclusions, exclusions, success criteria, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `MAC-##` Coordination Testing Contract

Each entry includes at least: case ID, roles/topology, shared state, ordering/idempotency, locks/leases, deadlocks and timeouts, recovery path, expected behavior, required evidence, verdict, confidence, gaps, and minimum reproduction.

### 4. Risk and Recovery

List lost-task, duplicate-side-effect, stale-write, deadlock, and recovery-failure risks, plus rollback, compensation, stop conditions, and escalation path.

### 5. Human Decisions

List only what needs Human confirmation, environment authorization, risk acceptance, exception, or release judgment.

Keep facts, evidence-backed inferences, verdicts, and Human decisions visible.

## Quality Requirements

- The assessment answers "can coordination be proven COORDINATED, and can a failure be reproduced and recovered".
- Multiple agents returning results is not coordination correctness.
- Lost tasks, duplicate side effects, stale writes, and deadlocks are explicit.
- Conclusions are reproducible from roles → state → ordering → locks → recovery by a third party.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check roles, locks and shared state in event order; record deadlock evidence and recovery conditions for unresolved wait cycles.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
