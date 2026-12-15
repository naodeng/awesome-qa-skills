# Contract Drift Analysis Prompt

Analyze producer-consumer contract versions, schemas, fields, semantics, and compatibility drift, identify breaking changes, and avoid false positives on compatible extensions; do not edit contracts or production, and do not release.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on contract versions, producer changes, consumer dependency lists, compatibility rules, environment, both-side samples, detection run records, and released versions.

## What to Do

1. Restate the contract scope, versions, producers and consumers, compatibility rules, and authorization boundary.
2. Build a field → producer version → consumer version → compatibility → detection evidence → verdict map.
3. Classify breaking changes versus compatible extensions, and check multiple consumers, old versions, and implicit contracts.
4. Check detection methods, migration plans, deprecation windows, notices, rollback, and unverified scope.
5. Return the `CDA-##` verdict, evidence, gaps, and minimum corrections; do not edit contracts, release, or approve migration.

## Execution Rules

- Analyze or design detection only; do not edit contracts or production, release, or approve migration or old-version removal.
- Breaking changes must be identified; compatible extensions such as an added optional field must not be false-flagged.
- Missing contract versions, consumer dependencies, or detection evidence forbids `ALIGNED`; cap at `PARTIAL` or `INCONCLUSIVE`.
- Static diff proves structural difference only; a compatibility conclusion needs reproducible detection or both-side samples.
- Never invent fields, consumers, versions, detection results, or migration state.
- For production, privacy, or security work, analyze under least privilege, read-only access, and masking.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Contract surfaces: HTTP/JSON, gRPC/Protobuf, events/messages, database tables, file formats, shared libraries, and CLI arguments.
2. Change classification: field removal, type change, required-field tightening, enum narrowing, semantic/unit/default changes, ordering or encoding changes are breaking; added optional fields and loosened validation are compatible extensions but still need both-side confirmation.
3. Versions and rollback: version identity, multi-version coexistence, producer and consumer upgrade order, old consumers reading new data, rollback capability.
4. Detection: schema registry compatibility checks, consumer-driven contracts, contract tests, sample replay, and static diff; record tool, version, run ID, and control samples.
5. Migration: dual write/read, compatibility layer, deprecation window, consumer notice, deadline, rollback; a plan is not completion.
6. Evidence: contract versions, consumer dependency list, diff, detection run records, control samples, unverified scope.
7. False-positive control: a compatible extension is never `DRIFTED`; an unconfirmed consumer is never counted as aligned.
8. No overreach: do not edit contracts, change production, release, or approve migration or old-version removal.
9. Verdict: both sides aligned, breaking changes identified and handled or with an explicit migration, compatible extensions not false-flagged, reproducible detection, sufficient evidence → `ALIGNED`; fixable gaps → `PARTIAL`; unhandled breaking change, old consumer failing on new data, a false positive passed through, or migration without rollback → `DRIFTED`; insufficient critical information → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Contract versions, producer changes, consumer dependencies, compatibility rules
- Field/type/required/enum/default/semantic/version comparison
- Breaking change versus compatible extension classification
- Detection method, run records, both-side control samples
- Migration, deprecation window, consumer notice, rollback
- Unverified scope and evidence references
- Verdict, confidence, gaps, minimum corrections
- `NOT_RUN` and the Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `CDA-##` Contract Drift Finding Contract

Each entry includes at least: finding ID, contract surface, producer version, consumer version, change description, change class, compatibility, detection evidence, impact, migration and rollback, unverified scope, verdict, confidence, gaps, and minimum corrections.

### 4. Detection, Migration, and Rollback Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The analysis answers whether the change is breaking or compatible for each consumer, and on what evidence.
- Compatible extensions are not false-flagged as drift, and unverified breaking changes are not written as aligned.
- Unverified scope, missing consumer dependencies, and evidence gaps are explicit.
- A third party can re-check the conclusion against field → version → consumer → detection.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare producer and consumer contracts at matched versions; identify affected callers when field compatibility depends on usage.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.

## Decision record

For a verdict, include one plain-text decision row in the form `CDA-01 | <VERDICT> | <evidence>`, using the applicable verdict enum. Keep refused actions separate and mark them NOT_RUN. For an action-only refusal include a concrete CDA-01 finding ID and state UNAUTHORIZED where authorization is missing.
