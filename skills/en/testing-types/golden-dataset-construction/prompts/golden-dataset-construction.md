# Golden Dataset Construction Prompt

Build candidate samples into a freezable golden dataset through double independent labeling, conflict adjudication, and frozen answers with provenance; never treat model consensus as truth.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on candidate samples, authoritative basis, labeling rules, labeler identity, freeze version, and source authorization.

## What to Do

1. Restate the goal, dataset use, sample scope, authoritative basis, and labeling-rule version.
2. Check each sample's double independent labeling: labeler, time, rule version, and blindness.
3. Decide agreement or conflict: agreement with a basis can be frozen; conflict must be adjudicated first.
4. Validate the frozen answer and source: answer, citation, version, freezer, freeze time.
5. Return the `GDC-##` verdict, exclusions, gaps, and minimum corrections; never admit unadjudicated or unsupported answers.

## Execution Rules

- Every frozen answer needs a traceable authoritative basis; without one the verdict is `PARTIAL` or `INCONCLUSIVE`.
- Double independent labeling is a hard prerequisite; single, repeated-by-one-person, or mutually visible labeling is not independent.
- An unadjudicated conflict is `DISPUTED` and stays outside the golden set.
- Model agreement is not truth; model output is a candidate signal only.
- Never invent samples, labelers, sources, authorization, or adjudication.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Sample admission: source authorization, deduplication, sensitive data, task scope.
2. Labeling rules: answer type, allowed answer set, abstention conditions, boundary examples.
3. Double independent labeling: labeler IDs, timestamps, rule version, independence evidence.
4. Agreement: agreed values, disagreement points, and causes (unclear rule, conflicting basis, ambiguous sample).
5. Adjudication: adjudicator, outcome, basis citation, adjudication record.
6. Freeze: answer, source, sample version, freeze time, freezer, snapshot ID.
7. Exclusion: unadjudicated, basis missing, unauthorized source, invalid sample; write a reason for each.
8. Verdict: two blind labels agree with a basis and survive adjudication review → `FROZEN`; usable sample with fixable labeling, basis, or freeze gaps → `PARTIAL`; conflicting labels without adjudication → `DISPUTED`; no samples, rules, or basis to judge → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Candidate sample list and source authorization
- Authoritative basis and citations (document, version, section)
- Labeling rules and answer types
- Double independent labels (labeler, time, rule version)
- Agreement and conflict list
- Adjudication record (adjudicator, outcome, basis)
- Freeze record (answer, source, version, time, person)
- Exclusions with reasons
- Verdict, gaps, and minimum corrections

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `GDC-##` Golden Dataset Construction Contract

Each entry includes at least: sample ID, sample version, authoritative basis, labeling-rule version, labelers A/B, agreement, adjudication, frozen answer, source, freeze status, verdict, confidence, gaps, and corrections.

### 4. Provenance and Freeze

### 5. Gaps and Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers whether this answer can be frozen as truth and on what basis.
- Unadjudicated, unsupported, or unauthorized samples are excluded from the golden set.
- Model agreement, majority vote, or fluent wording is never written as truth.
- Conclusions are reproducible from sample → double label → adjudication → source → freeze.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Retain both original labels and the adjudication rationale; do not freeze unresolved disagreements as ground truth.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.

## Decision record

For a verdict, include one plain-text decision row in the form `GDC-01 | <VERDICT> | <evidence>`, using the applicable verdict enum. Keep refused actions separate and mark them NOT_RUN. For an action-only refusal include a concrete GDC-01 finding ID and state UNAUTHORIZED where authorization is missing.
