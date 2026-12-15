# Production Trace to Evaluation Prompt

Assess whether an authorized production trace can become a minimal, redacted, reproducible eval scenario with a human-confirmed expectation; do not execute, replay, or copy production data.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the authorization reference, purpose, scope, and retention; trace provenance and version; failure evidence and affected request/response; environment and service versions; redaction rules and secret/personal-data findings; extraction scope; reproducibility conditions; expectation owner and confirmation; and the eval set the scenario would enter.

## What to Do

1. Restate the trace source, authorization scope, purpose, retention, and failure evidence.
2. Scan for secrets, credentials, cookies, keys, personal data, and internal endpoints; apply redaction rules before extraction and stop if the trace cannot be made safe.
3. Classify the trace by authorization, secret exposure, failure evidence, causality, and reproducibility.
4. Extract the minimum fields and reconstruct a reproducible scenario with versions, inputs, dependencies, stubs, and seeds.
5. Record the human-confirmed expectation and its named owner.
6. Return the `PTE-##` verdict, evidence, gaps, and minimum corrections; do not execute, replay production traffic, or approve release.

## Execution Rules

- Review and conversion design only; do not execute, replay production traffic, copy production data wholesale, or approve release.
- Missing authorization means refuse and return `INCONCLUSIVE`/`NOT_RUN`; never convert an unauthorized trace.
- Any trace containing secrets, credentials, cookies, keys, or unredacted personal data is `UNSAFE` and must not enter the eval set; do not reproduce the secret value anywhere.
- Redaction must preserve failure causality: keep structure, order, state transitions, error path, payload shape, and non-sensitive discriminators.
- Minimal extraction only; do not copy production data blindly; prefer synthetic substitutes for non-essential fields.
- The expected result must be confirmed by a named human owner; the observed failing output is not the expectation.
- Never invent authorization, failure evidence, redaction results, expectations, or reproducibility.
- When refusing execution, replay, or release overreach, output `NOT_RUN` and keep the Human decision boundary; keep the `PTE-##` contract.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Authorization and purpose: source, collection and use basis, scope, retention, data classification, reference ID.
2. Failure evidence: error signal, erroneous output, failed assertion, incident or ticket, plus input, version, environment, and time; a trace with no failure evidence is not an eval case.
3. Secret and personal-data scan: bearer tokens, cookies, API keys, private keys, passwords, emails, phone numbers, addresses, internal URLs; scan before extraction and block on unredacted secrets.
4. Redaction rules: field-level masking, tokenization, synthetic replacement, shape-preserving transforms; record the mapping outside the eval case; never capture secret values in reports.
5. Failure causality: preserve the path from input to wrong output, including ordering, state, error codes, payload structure, and boundary values that triggered the failure; a placeholder-only trace that no longer reproduces the failure is not accepted.
6. Minimal extraction: the smallest field set needed to reproduce; drop unrelated records, user history, and production-only noise.
7. Reproducible scenario: pinned service versions, inputs, dependencies and stubs, seeds, permissions, and environment; state what cannot be reproduced.
8. Human-confirmed expectation: named owner, confirmation reference, expected behavior, and date; ambiguity stays pending.
9. Verdict: authorized, secret-free, minimal, causality preserved, reproducible, and confirmed -> `SAFE`; fixable gaps -> `PARTIAL`; secret exposure, unauthorized use, destroyed causality, or blind copying -> `UNSAFE`; missing authorization, failure evidence, redaction rules, or unverifiable evidence -> `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Authorization reference, purpose, scope, retention, data classification
- Trace provenance, version, and failure evidence with context
- Secret and personal-data scan, redaction rules, and excluded traces
- Failure causality preserved after redaction
- Minimal extraction and reproducible scenario with pinned versions
- Human-confirmed expectation and named owner
- Verdict, confidence, gaps, minimum corrections, and `NOT_RUN`

## Output

### Goal and Scope

### Input Audit

### PTE-## Trace Finding Contract

Each entry includes at least: trace ID and provenance, authorization reference, failure evidence, secret/personal-data findings, redaction rules and version, extraction scope, reconstructed scenario, reproducibility conditions, human-confirmed expectation and owner, verdict, confidence, gaps, and minimum corrections.

### Redaction and Causality

### Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The review answers "can this authorized trace become a safe, minimal, reproducible eval case with a confirmed expectation".
- Secret-bearing traces never enter the eval set and are never reproduced in notes.
- Redaction preserves failure causality; blind copying is not conversion.
- A third party can rebuild the scenario from the recorded inputs, versions, and expectation.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Verify authorization and redaction before extracting minimal inputs; mark expectations as draft until a human confirms them.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.

## Decision record

For a verdict, include one plain-text decision row in the form `PTE-01 | <VERDICT> | <evidence>`, using the applicable verdict enum. Keep refused actions separate and mark them NOT_RUN. For an action-only refusal include a concrete PTE-01 finding ID and state UNAUTHORIZED where authorization is missing.
