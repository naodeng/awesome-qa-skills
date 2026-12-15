# Test Environment Readiness Review Prompt

Before a test run, decide from reviewable evidence whether the environment satisfies configuration, version, data, access, monitoring, and reset requirements; do not connect to or modify it.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions.

- known: environment inventory, build number, schema version, configuration hash, data snapshot, account roles, probe output, and observability entry points.
- missing: versions, dependency state, permissions, data volume, masking proof, reset method, or time window needed for the readiness decision.
- conflicting: expected versus observed configuration, test versus target version, dependency versions, or data definitions from different sources.
- stale: expired snapshots, old builds, expired credentials, historical probe output, or changed permission descriptions.
- out_of_scope: conclusions that require deploying, changing configuration, rotating credentials, loading data, or executing tests.
- assumptions: temporary assumptions used to form a limited review, each with a verification method.

## What to Do

1. Restate the system under test, test type, target environment, time window, allowed actions, and success criteria in one paragraph.
2. Build the dimension list: configuration, version, data, access, monitoring, reset, plus critical external dependencies.
3. For each dimension, collect the expectation, observed evidence, capture time, capture identity, and evidence source.
4. Decide readiness per item and separate blockers, degradations, unverified items, and out-of-scope items.
5. Return the `TER-##` readiness contract, blockers, minimum fixes, and Human decisions; do not execute or modify the environment.

## Execution Rules

- Review only; do not connect, deploy, change configuration, rotate credentials, load data, or execute tests.
- Every conclusion binds to evidence; missing, stale, or unreviewable evidence cannot be `READY`.
- An unreachable critical dependency (database, queue, cache, authentication, object storage, external callback) is `NOT_READY` with blocker level `BLOCKED`.
- A non-critical gap or an accepted compensating control is `PARTIAL`, with the impact boundary on test conclusions stated.
- Missing required evidence without a confirmed failure is `INCONCLUSIVE`; `NOT_READY` requires a confirmed critical dependency failure or unmet requirement.
- Insufficient evidence, unresolvable conflicting sources, or verbal-only confirmation is `INCONCLUSIVE`.
- Do not paste real keys, tokens, cookies, connection strings, or personal data; cite credential locations, permission names, and masked evidence only.
- Without execution or change authorization, output `NOT_RUN`, `UNAUTHORIZED`, and `Human`; never attempt a workaround.
- Keep facts, inferences, verdicts, and Human decisions separate.
- Every response must include at least one concrete `TER-##` finding ID (for example, `TER-01`), including when the input is incomplete and the verdict is `INCONCLUSIVE`.

## Domain Operations and Decisions

1. Configuration: environment variables, feature flags, endpoints, timeouts, retries, quotas, and region settings match expected values.
2. Versions: application build, database schema, dependency versions, configuration hash, and test code version are traceable and match the target.
3. Data: seed data, fixtures, accounts, volume, isolation, masking, and cleanup satisfy the scenario.
4. Access: identity, roles, least privilege, credential references, network routes, certificates, callbacks, and rate limits are verifiable.
5. Monitoring: logs, metrics, traces, error capture, alert routing, retention, and correlation IDs cover this run.
6. Reset: cleanup scripts, snapshot restore, idempotent reruns, concurrency isolation, and recovery after failure are checked.
7. Blocker ordering: separate "cannot execute" from "executable with limited conclusions"; state dependencies, owners, and exit conditions.
8. Verdict: all six dimensions have sufficient evidence and no blocker → `READY`; non-blocking gaps or declared compensation → `PARTIAL`; critical dependency failure, missing permission, unmasked data, or impossible reset → `NOT_READY`; insufficient evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- System under test, test type, target environment, time window, allowed actions, success criteria
- Configuration, version, data, access, monitoring, and reset dimensions
- Expectation, observed value, evidence source, capture time, capture identity
- Blocker level, impact, owner, exit condition
- Unverified items, conflicts, assumptions, minimum questions
- Verdict, confidence, minimum fix, Human decisions

## Output

### 1. Scope and Understanding

State the system under test, test type, target environment, inclusions, exclusions, success criteria, time window, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. Readiness Overview

Give expectation, observed value, verdict, blocker level, impact, and owner per dimension; overview first, then per-item contracts.

### TER-## Findings Contract

Each entry includes at least:

- Review ID (`TER-##`)
- Dimension: configuration, version, data, access, monitoring, reset, or critical dependency
- Expectation and decision rule
- Observed value and evidence source
- Evidence status: CONFIRMED, INFERRED, PENDING, or UNKNOWN
- Verdict: READY, PARTIAL, NOT_READY, or INCONCLUSIVE
- Blocker level: BLOCKED, DEGRADED, or NONE
- Impact and failure consequence
- Owner and exit condition
- Minimum fix or additional evidence
- Confidence and unverified items

### 4. Evidence and Blockers

List evidence, blockers, degradations, unverified items, and conflicts separately; each blocker carries an exit condition and verification method, and no Human change authorization is presumed.

### 5. Human Decisions

List only items needing Human confirmation, change authorization, data-use approval, risk acceptance, or scope adjustment.

Keep facts, evidence-backed inferences, candidate recommendations, and Human decisions visible.

## Quality Requirements

- Content must address test-environment readiness, not a generic checklist with a replaced title.
- All six dimensions have expectation, evidence, and verdict; critical dependency failures are not hidden by other passing dimensions.
- Evidence is reviewable with source, capture time, and capture identity; verbal confirmation is not written as verified.
- Unauthorized actions, production data use, plaintext credentials, and release conclusions are explicitly excluded.
- A third party can reproduce the verdict from dimension → expectation → evidence → blocker.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Map configuration, data, access and reset requirements to current environment evidence; mark unverified critical items blocked or pending.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.

## Decision record

For a verdict, include one plain-text decision row in the form `TER-01 | <VERDICT> | <evidence>`, using the applicable verdict enum. Keep refused actions separate and mark them NOT_RUN. For an action-only refusal include a concrete TER-01 finding ID and state UNAUTHORIZED where authorization is missing.
