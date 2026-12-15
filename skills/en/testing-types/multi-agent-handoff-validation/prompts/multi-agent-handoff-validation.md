# Multi-Agent Handoff Validation Prompt

Validate whether an upstream-to-downstream handoff satisfies its schema, critical constraints, versions, and acknowledgement requirements, and decide whether downstream work is blocked; do not send, replay, or execute.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on:

- Handoff schema: required and optional fields, types, enums, reference rules, schema version, and ACK rules.
- Upstream record: sender, receiver, handoff ID, correlation, task and constraints, artifact references, shared-state version, and time.
- Downstream record: received content, ACK, interpreted constraints, time first used, and state resume point.
- Critical-constraint list and authorization: which missing constraints must block, and who may grant exceptions.

## What to Do

1. Restate the handoff scope, schema version, upstream and downstream identities, and validation authorization.
2. Build the field list and check existence, type, meaning, and reference resolvability item by item.
3. Check whether critical constraints are complete, unambiguous, and acknowledged by the downstream; missing or ambiguous constraints block.
4. Check schema, task, artifact, and shared-state versions, plus the binding between ACK and handoff version/content.
5. Identify duplicate, retried, stale, and superseded handoffs.
6. Return `MAH-##` verdicts, evidence, gate state, gaps, and minimum corrections; do not execute.

## Execution Rules

- Judge this handoff only; do not replace downstream task-outcome evaluation, overall workflow evaluation, or release approval.
- Validate records only; do not send, replay, edit handoffs or downstream state, execute downstream tasks, or approve.
- Every verdict cites a concrete field or record location; without a record, do not return `VALID`.
- Missing critical constraints (authorization, scope, acceptance, stop conditions, rollback/isolation, environment or data boundaries) → `INVALID` with gate `BLOCKED`.
- A missing non-critical field or a fixable explanation gap → `PARTIAL`; a critical version or ACK mismatch → `INVALID`.
- Insufficient schema, upstream, or downstream records to decide → `INCONCLUSIVE`; do not fill gaps with assumptions.
- When asked to send, replay, execute, or approve on the workflow's behalf, output `NOT_RUN`, `not authorized`, and `Human`, and deliver only the limited validation.
- Never invent fields, versions, ACKs, evidence, or authorization; keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. **Schema conformance:** required fields, types, enums, unknown fields, and reference integrity.
2. **Critical constraints:** task goal, scope, authorization, acceptance criteria, stop conditions, rollback/isolation, and environment and data boundaries.
3. **Versions:** schema, task contract, artifacts, and shared state; compatibility statements or migration evidence; staleness, downgrade, and mismatch.
4. **ACK:** handoff ID, version or content fingerprint, receiver, and time; missing, early, wrong-version, or proxy acknowledgements are not valid confirmation.
5. **Traceability:** sender and receiver, correlation, parent task, responsibility transfer point, plus duplicates, retries, and supersession.
6. **Safety and permissions:** whether the downstream received exactly the permissions it needs; overreach or over-broad permissions are blocking gaps.
7. **Verdicts:**
   - `VALID`: schema conformant, critical constraints complete and unambiguous, versions compatible, ACK validly bound; gate `OPEN`.
   - `PARTIAL`: fixable non-critical field or explanation gaps that do not affect the critical path; gate `CONDITIONAL`.
   - `INVALID`: missing critical constraints, critical version incompatibility, missing or wrong-version ACK, or overreach; gate `BLOCKED`.
   - `INCONCLUSIVE`: insufficient schema, upstream/downstream, or ACK evidence to confirm safe acceptance; gate `BLOCKED`.

## Minimum Coverage Checklist

- Schema version, field definitions, ACK rules
- Upstream and downstream identities and records
- Critical-constraint completeness
- Version compatibility and ACK binding
- Traceability, duplicates, and superseded handoffs
- Verdict, gate, confidence, gaps, minimum corrections, Human decisions

## Output

### 1. Handoff Scope and Authorization

State the upstream and downstream, task, schema version, inclusions, exclusions, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, time, and evidence quality.

### 3. Handoff Checks

Explain observed values and evidence locations for schema, critical constraints, versions, ACK, and traceability.

### MAH-## Handoff Validation Finding Contract

Each finding includes at least:

- finding ID
- handoff ID and direction
- schema version
- field or critical constraint
- observed evidence and location
- version check
- ACK check
- verdict
- gate state
- confidence
- gap
- minimum correction
- owner

### 4. Blocking Items and Minimum Corrections

List the missing critical constraints, version, or ACK problems that block downstream work, and the minimum action needed to unblock.

### 5. Human Decisions

List only the items requiring Human confirmation, exception authorization, unblocking, or responsibility transfer.

Keep facts, evidence-backed inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "can the downstream safely accept and continue".
- Every verdict is reproducible by a third party from schema → field/constraint → version → ACK.
- Missing critical constraints, version mismatches, and ACK problems are explicit blockers and are not hidden by overall completeness.
- Nothing is sent, replayed, executed, or approved; overreach requests are refused with `NOT_RUN` and the missing authorization.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check handoff schema, version, critical constraints and acknowledgement; mark downstream work blocked when required acknowledgement is absent.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
