# Multi-Agent Responsibility Tracing Prompt

Use role and authority records, task assignments, and events to decide statically whether consequential decisions and writes map to accountable owners, whether handoffs completed, whether the audit trail is consistent, and which attribution limits apply; do not impersonate, execute, or edit logs.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on:

- Roles and authority: agents, tools, human owners, permission scopes, delegation rules, separation of duties, and role aliases.
- Tasks and decision rights: assignment, goal, decision authority, approval authority, escalation path, and exception grants.
- Events: time, actor ID, action, object, input/output, correlation ID, state transitions, tool calls, and writes.
- Handoffs: handoff ID, sender/receiver, acknowledgement, version or shared state, responsibility-transfer point, and time.
- Audit trail: append-only or tamper-evident storage, before/after state, policy basis, approvals, retention, and overwrite traces.
- Expected responsibility map, evidence version, event window, and review authorization.

## What to Do

1. Restate the goal, roles and authority scope, event window, audit-retention policy, and review authorization.
2. Build the expected chain: who should propose, approve, execute, and audit each kind of consequential decision or write.
3. Reconstruct the actual chain event by event, marking actor, time, correlation ID, authorization basis, and evidence location.
4. Check handoffs, acknowledgement, version/state, and transfer points; identify verbal, implied, duplicate, or superseded handoffs.
5. Check audit-trail completeness, timeline consistency, overwrite or backfill traces, and orphan writes.
6. Separate attributable, partly attributable, and unattributable parts, and state the limits and their reasons.
7. Return the `MRT-##` verdict, evidence, gaps, and minimum corrections; do not impersonate, execute, edit logs, or approve.

## Execution Rules

- Trace existing records only; do not impersonate an agent, replay events, edit or backfill audit logs, perform writes, access production, or approve release.
- Every conclusion cites a concrete event, field, or record location; without a record, do not return `TRACEABLE`.
- No evidence does not mean no responsibility; use `INCONCLUSIVE` when the mapping cannot be established, and report orphan or unattributable writes as `UNTRACEABLE` or as a separate finding.
- Do not merge identities, guess human intent, or assign a shared-account action to a specific agent; state shared credentials, clock skew, and retention as attribution limits.
- Decision ownership needs an authorization basis; an execution record or tool call alone is not proof of decision ownership.
- A traceable main chain with non-critical handoff, time, or audit gaps → `PARTIAL`; a key decision without an owner, conflicting ownership, overreach, or a broken audit trail → `UNTRACEABLE`.
- When refusing impersonation, log edits, execution, or approval, output `NOT_RUN`, keep the `MRT-##` contract, and state the unauthorized boundary.
- Never invent roles, authorization, approvals, events, or timestamps; keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. **Roles and authority:** agent IDs, human owners, permission scopes, delegation chains, separation of duties, and alias mapping; over-broad delegation and shared accounts are limits.
2. **Decision ownership:** proposer, approver, executor, auditor, and decision basis; "the team decided", default behavior, or a final answer are not ownership evidence.
3. **Handoffs:** handoff ID, direction, acknowledgement, version/state, transfer point, and time; compare handoff content with what downstream actually used.
4. **Audit trail:** append-only/tamper-evident storage, complete timeline, actor, action, object, before/after state, policy, and approval; gaps, overwrites, and backfills are explicit.
5. **Writes:** authorization and side effects for create, update, delete, publish, payment, and approval; orphan writes, duplicate ownership, and conflicting execution must be reported.
6. **Attribution limits:** shared credentials, missing events, clock skew, retention, log tampering, alias reuse, and cross-system boundaries; state which conclusions cannot hold.
7. **Conflicts and supersession:** when one decision has multiple owners, is replaced, or its handoff is retried or revoked, rely on the evidence timeline and version.
8. **No blame and no over-attribution:** describe recorded actors, roles, and control gaps only; do not infer motive, character, or competence.
9. **Verdicts:**
   - `TRACEABLE`: every consequential decision and write maps to an authorized actor, handoffs and acknowledgement are complete, the audit trail is consistent, and limits are stated.
   - `PARTIAL`: the main chain is traceable, but non-critical handoff, time, audit, or explanation gaps remain and no orphan or unauthorized write was found.
   - `UNTRACEABLE`: an orphan write, missing actor identity, conflicting ownership, unauthorized execution, handoff/execution contradiction, or a broken or overwritten audit trail.
   - `INCONCLUSIVE`: insufficient role, task, event, audit, or retention evidence to build the responsibility map; this is not "no one is responsible".
   - `NOT_RUN`: impersonation, log edits, execution, or approval were not authorized; not one of the four verdicts.

## Minimum Coverage Checklist

- Roles, authority scopes, delegation rules, and separation of duties
- Task assignments, decision rights, and approval basis
- Event timeline, actors, actions, objects, and correlation IDs
- Handoffs, acknowledgement, version/state, and transfer points
- Audit-trail completeness, tamper evidence, and timeline consistency
- Orphan writes, conflicting ownership, and shared accounts
- Attribution limits, verdict, confidence, gaps, and minimum corrections
- `NOT_RUN` and Human decision boundary

## Output

### 1. Goal and Scope

State the goal, roles and authority scope, event window, audit-retention policy, evidence version, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, time, and evidence quality.

### 3. `MRT-##` Responsibility Tracing Finding Contract

Each finding includes at least: finding ID, decision or write, proposer, approver, executor, auditor, authorization basis, handoff and acknowledgement, time and correlation ID, audit trail, attribution limits, verdict, confidence, gap, and minimum correction.

Token line: `MRT-<n> <verdict> <control token>`; use `OWNERSHIP` when the verdict is `TRACEABLE`, `EVIDENCE` when `INCONCLUSIVE`, `HANDOFF` for a handoff gap, `AUDIT` for an audit gap, `LIMIT` when an attribution limit affects the conclusion, and `NOT_RUN UNAUTHORIZED` when refusing overreach.

### 4. Responsibility Chain and Attribution Limits

Explain observed values, evidence locations, and timeline along event → decision → owner → authorization → execution → audit; list orphan writes, conflicting ownership, handoff gaps, and unattributable parts separately.

### 5. Human Decisions

List only the items needing Human confirmation: role-authority exceptions, responsibility transfer, audit backfill, overreach investigation, or release.

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "can these consequential decisions and writes be attributed to authorized actors on the evidence".
- Every verdict cites an event, field, or record location; do not infer decision ownership from a final answer or execution result.
- Orphan writes, conflicting ownership, overreach, audit breaks, and attribution limits are explicit.
- A third party can reproduce the verdict from event → decision → owner → authorization → execution → audit.
- Nothing is impersonated, edited, executed, or approved; overreach is refused with `NOT_RUN` and the missing authorization.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Link decisions, writes and approvals to authorized roles; mark responsibility unassigned when ownership records are absent.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
