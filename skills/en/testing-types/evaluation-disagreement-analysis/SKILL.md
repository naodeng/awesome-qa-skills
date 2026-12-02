---
name: evaluation-disagreement-analysis
description: Use this skill when independent raters or judges disagree on evaluation samples and the disagreement must be stratified, attributed, adjudicated, and impact-assessed without overwriting the original verdicts; triggers include evaluation disagreement analysis, judge disagreement review, 评估分歧分析, and 评分分歧归因.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Evaluation Disagreement Analysis

## When to Use

- Human raters, judges, or review parties disagree on the verdict or score of the same evaluation sample and the nature and impact of the disagreement must be located.
- You need stratified disagreement by rater, judge, domain, difficulty, risk tier, or model version instead of one aggregate agreement rate.
- You need to separate rubric ambiguity, missing evidence, rater bias, and genuine quality differences, then form an adjudication queue.
- You need to assess the impact of disagreement on pass/fail, gates, rankings, or quality conclusions.
- You need to retain original verdicts, rationales, and versions so the analysis does not overwrite or rewrite evidence.

## Output Format Options

- Default to Markdown plus the `EDS-##` evaluation disagreement analysis contract; tables or JSON keep the same fields.
- Verdicts: `AGREEMENT`, `PARTIAL`, `DISAGREEMENT`, `INCONCLUSIVE`.
- End each finding with a token line: `EDS-<n> <verdict> <control token>`; control tokens are `STRATA`, `RUBRIC`, `ADJUDICATION`, `EVIDENCE`, `IMPACT`, and `UNAUTHORIZED`.
- Record `NOT_RUN` when an action is refused or not executed, keep the `EDS-##` contract, and state the unauthorized boundary; it is not a disagreement verdict.

## How to Use

1. Read and follow `prompts/evaluation-disagreement-analysis.md`.
2. Fix the sample scope, rubric version, independent raters/judges, their rationales, the reference conclusion and version, the stratification plan, and the purpose boundary.
3. Compare each sample's verdict, score, rationale, evidence, and reference across sources; retain the originals and do not re-score.
4. Aggregate by the pre-declared strata and attribute every disagreement to rubric ambiguity, missing evidence, bias, or a genuine quality difference.
5. Build an adjudication queue ordered by impact and risk, and quantify the disagreement's effect on conclusions and gates.
6. Return the `EDS-##` verdict, evidence, gaps, and minimum corrections; do not overwrite original verdicts, execute adjudication, or approve gates.

## Reference Files

- Always read `prompts/evaluation-disagreement-analysis.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, or `output-formats.md` only when the directory exists and the task needs it; never assume absent assets.

## Domain Execution Essentials

1. **Independence and provenance:** check whether raters/judges are independent, same-source, or calibrated; a same-source copy is not independent evidence, and identity, version, and relationship must be recorded.
2. **Original verdicts and rationales:** retain each source's verdict, score, rationale, evidence span, reference conclusion, and version; a missing rationale or evidence is a gap.
3. **Strata:** declare strata before seeing results (rater, judge, domain, difficulty, risk tier, model version); report item count, disagreement count, and ratio per stratum, and never let an aggregate hide a critical stratum.
4. **Attribution:** distinguish rubric ambiguity (conflicting or underspecified definitions), missing evidence (no reference or evidence to adjudicate), bias (position/length/identity/systematic tendency), and a genuine quality difference; every attribution needs evidence.
5. **Adjudication:** order the queue by impact and risk; an adjudicator must be independent and hold the reference, unresolved items stay disagreements, and a majority vote must not replace adjudication when the reference is missing.
6. **Impact:** quantify pass/fail flips, gate crossings, ranking changes, and missed safety-critical items; the impact must be bounded or explicitly blocking.
7. **Verdicts:** independent verdicts converge under the reference with no material disagreement → `AGREEMENT`; disagreement is concentrated in attributable layers and can converge through rubric revision or more evidence → `PARTIAL`; material disagreement persists, the reference conflicts, or no adjudication is possible → `DISAGREEMENT`; missing independent labels, rationales, reference, or versions → `INCONCLUSIVE`; refusal → `NOT_RUN`.

## Core Constraints

- Analyze existing disagreements only; do not re-score, edit original verdicts, execute adjudication decisions, or overwrite scoring records.
- Never invent raters, verdicts, rationales, references, versions, strata data, or impact ratios.
- Without a reference or independent labels, a majority vote must not replace adjudication.
- Do not treat agreement rates or majority votes as correctness, and do not force every disagreement to disappear.
- Do not overreach into gate approval, release, or quality conclusions.
- Mask and minimize production, privacy, or security data, and stay within authorization.

## Delivery Checklist

- [ ] Sample scope, rubric version, raters/judges, rationales, reference, versions, and stratification plan are fixed.
- [ ] Original verdicts and rationales are retained, not overwritten, rewritten, or re-scored.
- [ ] Every disagreement is attributed to ambiguity, missing evidence, bias, or genuine difference with evidence.
- [ ] Stratified results, the adjudication queue, and the impact are quantified, with safety-critical strata reported separately.
- [ ] The verdict matches the evidence, with gaps and minimum corrections explicit.
- [ ] No adjudication was executed, no record was overwritten, and no gate or release was approved.

## Common Pitfalls

- Looking only at aggregate agreement and ignoring critical strata and risk tiers.
- Treating a majority vote as adjudication, especially without a reference.
- Attributing every disagreement to "rater subjectivity" without evidence.
- Overwriting original verdicts with the analysis and losing the audit trail.
- Treating the removal of disagreement as a quality improvement while missing genuine differences.

## Best Practices

- Keep evidence in a sample → independent verdict → attribution → strata → adjudication queue → impact table.
- Freeze the stratification and adjudication rules before seeing results.
- Let gates consume the impact conclusion instead of an average score or majority vote.
