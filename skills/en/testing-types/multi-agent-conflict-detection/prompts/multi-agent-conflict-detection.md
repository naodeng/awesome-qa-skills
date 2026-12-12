# Multi-Agent Conflict Detection Prompt

Detect material conflicts among multiple agents' facts, actions, and plans, analyze authority and evidence, and give a reviewable resolution recommendation; do not execute or make a ruling effective.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on:

- Agent identity and role: agent ID, owning system, task, authorization scope.
- Claim anchors: turn or artifact ID, time, version, configuration/state key, evidence location.
- Reference scope: entity, environment, time window, version, unit, data source.
- Decision rule: instruction hierarchy, state owner, explicit authorization, version-first or evidence-first policy.
- Allowed actions and escalation path: which conflicts may be resolved by recommendation, and which need a Human.

## What to Do

1. Restate the task, agent set, shared object, time/version boundary, and detection authorization.
2. Normalize each claim: subject/key, predicate, value, scope, time, version, environment, and unit.
3. Classify claims as fact, action, plan, or authority, and decide whether they refer to the same comparable object.
4. Assess materiality: safety, production, data loss, permission, and acceptance errors first; wording, format, and old-version discussion are not material conflicts.
5. Analyze authority: instruction hierarchy, explicit state owner, declared decision rule, version causality, and evidence quality, and state the grounds.
6. Give resolution recommendations: canonical value, superseded claims, preserved dissent, minimum action, owner, and Human escalation point.
7. Return `MCD-##` verdicts, evidence, gaps, and confidence; do not execute anything.

## Execution Rules

- Detect and recommend only; do not execute, edit claims/plans/state, send a ruling, or approve.
- A conflict exists only under the same referent (entity, key, scope, time, version); different referents are scope differences first.
- Never assume the newest, first, majority, most confident, or most complete claim is correct.
- An unresolved material conflict blocks release, merge, or continuation; partial agent agreement does not clear it.
- A fact conflict needs locatable evidence; paraphrase or self-report alone is `INCONCLUSIVE` or an explicit gap.
- Reversible, low-risk conflicts may receive recommendations; irreversible, production, permission, and policy conflicts must escalate to a Human.
- When asked to execute, write, notify, or approve on the agents' behalf, output `NOT_RUN`, `not authorized`, and `Human`, and deliver only the limited detection.
- Never invent claims, evidence, authority, versions, or times; keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. **Reference normalization:** align entity, key, scope, time, version, environment, and unit; if the same object cannot be confirmed, do not declare a conflict.
2. **Fact conflict:** the same key has different values, states, or conclusions at the same time, version, and scope.
3. **Action conflict:** mutually exclusive writes, duplicate execution, overlapping ownership, contradictory order dependencies, or permission overreach.
4. **Plan conflict:** incompatible goal, steps, dependencies, acceptance criteria, rollback, or stop conditions.
5. **Authority conflict:** two sources both claim the right to decide, or the decision rule itself is contradictory.
6. **Evidence conflict:** the same evidence is read differently, or one side cites a missing, stale, or unlocatable source.
7. **Verdicts:**
   - `CONSISTENT`: no material conflict after normalization, overlapping claims agree, and authority is unambiguous.
   - `PARTIAL`: only non-material or fixable differences, or a conflict covered by an explicit rule with no safety impact.
   - `CONFLICT`: a material and unresolved fact, action, plan, or authority conflict exists.
   - `INCONCLUSIVE`: identity, referent, version, time, or evidence is insufficient to confirm the same object.

Use the exact uppercase enum token in every finding's verdict field and heading; do not substitute title case or a translated label.

## Minimum Coverage Checklist

- Agent identities, task, authorization, and shared object
- Claim anchors, time, version, scope, and evidence
- Fact, action, plan, and authority conflicts
- Materiality, authority grounds, resolution recommendations, and Human escalation
- Verdict, confidence, gaps, and minimum corrections

## Output

### 1. Detection Scope and Authorization

State the agent set, task, shared object, time/version boundary, inclusions, exclusions, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, time, and evidence quality.

### 3. Conflict Checks

Explain observed values and evidence locations for reference normalization, facts, actions, plans, authority, and evidence.

### MCD-## Conflict Detection Finding Contract

Each finding includes at least:

- finding ID
- conflict class
- shared object and key
- agents and claims involved
- normalized reference (scope, time, version, environment)
- evidence anchor
- materiality
- authority analysis
- resolution recommendation and owner
- verdict
- confidence
- gap and minimum correction
- Human decision

### 4. Resolution Path and Risks

Order resolution paths by cost and reversibility, and state superseded claims, preserved dissent, stop conditions, and escalation conditions.

### 5. Human Decisions

List only the items requiring Human confirmation, exception authorization, irreversible action, or policy decision.

Keep facts, evidence-backed inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "is there a material conflict, who may decide, and what is the next minimum action".
- Every verdict is reproducible by a third party from referent → conflict class → materiality → authority → evidence.
- Wording, scope, or old-version differences are not reported as conflicts.
- Nothing is executed, edited, sent, or approved; overreach requests are refused with `NOT_RUN` and the missing authorization.
