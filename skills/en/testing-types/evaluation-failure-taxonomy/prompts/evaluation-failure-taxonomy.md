# Evaluation Failure Taxonomy Prompt

Classify evaluation failures into a fixed taxonomy and report definitions, counts, severity, and examples; keep unknown failures visible and block completeness; do not edit logs or approve release.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the failure list and scope, failure total, taxonomy version and definitions, per-failure logs/stage/error code/evidence, severity definitions, multi-cause rules, example masking requirements, and existing classification reports.

## What to Do

1. Restate the classification goal, scope, failure total, taxonomy version, and definitions.
2. Record failure ID, stage, symptom, evidence reference, category, severity, and confidence per failure.
3. Mark failures that cannot be classified as unknown/unclassified and state the missing evidence.
4. Summarize counts per category, stage, and severity, reconcile them with the failure total, and add masked examples.
5. Return the `EFT-##` verdict, unclassified list, and gaps; do not edit logs or approve release.

## Execution Rules

- Classify only; do not edit logs or original evidence, delete failure records, or approve release.
- Classification must cite a fixed-version definition; never add an undefined category on the fly.
- Every failure needs a stage and evidence reference; without logs or evidence it is only unknown.
- Unclassified failures must be listed separately and counted, and any unclassified failure prevents `COMPLETE`.
- Counts must reconcile with the failure total; a mismatch yields `INCOMPLETE`.
- Multi-cause failures keep primary cause, contributing cause, and confidence; never force a single cause.
- Never invent categories, counts, severity, examples, or evidence; mask sensitive content.
- When refusing log tampering, hidden unclassified failures, or release overreach, output `NOT_RUN` and keep the `EFT-##` contract.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Failure list: failure ID, task, stage (generation/execution/scoring/tool call), symptom, log and evidence reference, reproducibility.
2. Taxonomy: category ID, name, definition, inclusion/exclusion criteria, typical evidence, version; fixed before classification.
3. Five baseline classes: system-under-test, judge/evaluator, data, environment, tool/harness; plus unknown/unclassified.
4. Per-failure classification: category, primary/contributing cause, severity, confidence, evidence reference; no forced single cause.
5. Counts and reconciliation: category/stage/severity counts, unclassified count, failure total; all three views must agree.
6. Severity and examples: severity definitions and mapping, masked examples per class, examples tied to evidence.
7. Unknown handling: mark unknown when logs are missing, the stage is unclear, or evidence conflicts; state whether reclassification is possible after more evidence.
8. Verdict: fixed taxonomy, every failure classified with evidence, counts reconciled -> `COMPLETE`; all classified but fixable confidence/severity/example gaps -> `PARTIAL`; unclassified failures, unreconciled counts, or missing stage/evidence -> `INCOMPLETE`; missing failure list, taxonomy definitions, or logs -> `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Failure-list scope, failure total, task and stage distribution
- Taxonomy version, definitions, inclusion/exclusion criteria
- Stage, symptom, evidence reference, and category per failure
- Counts for the five classes plus unknown, with reconciliation
- Severity distribution and masked examples
- Multi-cause and confidence handling
- Unclassified failure list, verdict, gaps, Human decisions

## Output

### 1. Scope and Failure List

### 2. Input Audit

### 3. `EFT-##` Failure Taxonomy Finding Contract

Each entry includes at least: failure ID, task, stage, symptom, evidence reference, category ID, taxonomy-definition version, primary/contributing cause, severity, confidence, example reference, verdict contribution, gap, and evidence request.

### 4. Counts, Reconciliation, and Severity

### 5. Unclassified Failures and Gaps

### 6. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The classification answers "which failures come from the system under test, judge, data, environment, or tools, and which remain unclassified".
- Failures without logs or evidence are never written as model or judge errors.
- Unclassified failures are never hidden or excluded from the total.
- A third party can recheck every count and classification from failure IDs, taxonomy definitions, and evidence.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Give each failure class an exclusive definition and representative evidence; record ambiguity for adjudication when classification is not unique.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
