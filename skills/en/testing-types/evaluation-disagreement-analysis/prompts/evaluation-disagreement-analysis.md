# Evaluation Disagreement Analysis Prompt

Analyze evaluation disagreements among independent raters or judges, attribute them by stratum, order the adjudication queue, and assess impact; do not re-score, overwrite original verdicts, or execute adjudication.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the sample scope, rubric version, independent raters/judges and provenance, original verdicts and rationales, evidence spans, reference conclusion and version, stratification plan, adjudication rules, purpose boundary, and available conclusions.

## What to Do

1. Restate the evaluation target, sample scope, rubric version, raters/judges, reference version, stratification plan, and purpose boundary.
2. Check whether raters are independent, same-source, or calibrated; a same-source copy is not independent evidence.
3. Compare each sample's verdict, score, rationale, evidence, and reference across sources; retain the originals and do not re-score.
4. Aggregate by the pre-declared strata and attribute each disagreement: rubric ambiguity, missing evidence, bias, or genuine quality difference.
5. Build an adjudication queue ordered by impact and risk, and quantify the effect on pass/fail, gates, rankings, and safety-critical items.
6. Return the `EDS-##` verdict, evidence, gaps, and minimum corrections; do not overwrite original verdicts, execute adjudication, or approve gates.

## Execution Rules

- Analyze supplied verdicts, rationales, and evidence only; do not re-score, edit original verdicts, execute adjudication, or overwrite records.
- Verify rater independence and provenance; same-source or uncalibrated verdicts are not independent votes.
- Declare the stratification plan and adjudication rules before seeing results; an aggregate must not hide a critical stratum.
- Attribution needs evidence; when attribution is impossible, record it as unattributed and route it to adjudication.
- Without a reference or independent labels, a majority vote must not replace adjudication.
- Do not treat agreement, majority vote, or the removal of disagreement as correctness.
- Never invent raters, verdicts, rationales, references, versions, strata, or impact data; keep facts, inferences, verdicts, and Human decisions separate.
- On refusal output `NOT_RUN`, keep the `EDS-##` contract, and state the unauthorized boundary.

## Domain Operations and Decisions

1. Target: sample set, evaluation dimensions, rubric version, scoring unit, reference conclusion and version, purpose boundary.
2. Independence: rater/judge identity, provenance, version, calibration records, and relationships; label same-source copies separately.
3. Original evidence: verdict, score, rationale, evidence span, and reference per source; record every missing item.
4. Strata: pre-declared rater, judge, domain, difficulty, risk tier, model version; per-stratum item count, disagreement count, and ratio.
5. Attribution: rubric ambiguity, missing evidence, bias (position/length/identity/systematic tendency), genuine quality difference; give evidence and counterexample checks.
6. Adjudication: queue ordered by impact and risk, an independent adjudicator with the reference, unresolved items stay disagreements, no majority vote without a reference.
7. Impact: pass/fail flips, gate crossings, ranking changes, missed safety-critical items; conclude bounded or blocking.
8. Verdict: independent verdicts converge under the reference with no material disagreement → `AGREEMENT`; disagreement is concentrated in attributable layers and can converge → `PARTIAL`; material disagreement persists, the reference conflicts, or no adjudication is possible → `DISAGREEMENT`; missing independent labels, rationales, reference, or versions → `INCONCLUSIVE`; refusal → `NOT_RUN`.

## Minimum Coverage Checklist

- Sample scope, rubric version, scoring unit, and purpose
- Rater/judge independence, provenance, version, and calibration
- Original verdicts, scores, rationales, evidence, reference, and versions
- Pre-declared strata and per-stratum disagreement
- Attribution results and evidence
- Adjudication queue, adjudicator qualification, and unresolved items
- Disagreement impact and safety-critical strata
- Verdict, confidence, gaps, minimum corrections
- `NOT_RUN` and Human decision boundary

## Output

### 1. Target and Scope

State the sample set, rubric version, raters/judges, reference version, stratification plan, adjudication rules, purpose boundary, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `EDS-##` Evaluation Disagreement Analysis Contract

Each entry includes at least: finding ID, sample and stratum, verdicts and rationales per source, evidence and reference, difference points, attribution, adjudication status, impact, verdict, confidence, gaps, and minimum corrections.

Token line: `EDS-<n> <verdict> <control token>`; use `STRATA` for `AGREEMENT`, `EVIDENCE` for `INCONCLUSIVE`, `ADJUDICATION` for `DISAGREEMENT`, `NOT_RUN UNAUTHORIZED` for refusal, and `RUBRIC` or `IMPACT` otherwise.

### 4. Strata and Adjudication

Report item count, disagreement count, ratio, and attribution per stratum; state the adjudication queue order, adjudicator independence, reference ownership, and unresolved items.

### 5. Disagreement Impact and Human Decisions

Quantify the effect on conclusions, gates, rankings, and safety-critical items, and list only the adjudication results, criterion exceptions, or quality conclusions that need a Human. Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "what is the nature of these disagreements, does adjudication apply, and how large is the impact".
- Original verdicts, rationales, reference version, strata, and attribution each have evidence.
- Do not write a majority vote, agreement rate, or the analysis itself as a final adjudication or release conclusion.
- A third party can reproduce the conclusion from the original verdicts, reference, and stratification plan.
