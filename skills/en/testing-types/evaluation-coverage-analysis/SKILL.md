---
name: evaluation-coverage-analysis
description: Use this skill when an evaluation set must be analyzed against an obligation list, sample mapping, and risk weights to separate covered, uncovered, and unknown obligations and report stratified coverage; triggers include evaluation coverage analysis, coverage gap analysis, obligation coverage, 评估覆盖分析, and 覆盖缺口.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.1"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Evaluation Coverage Analysis

## When to Use

- You need to decide which obligations an evaluation set actually exercises, not how many samples it contains.
- You have an obligation list, sample mapping, and risk weights and need covered, uncovered, and unknown obligations plus stratified coverage.
- Many similar or duplicate samples must not hide an uncovered high-risk obligation.
- You need to separate "coverage" from "pass rate" before reporting eval readiness or quality.

## Output Format Options

- Default to Markdown plus `ECA-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `COVERED`, `PARTIAL`, `GAP`, `INCONCLUSIVE`.
- When execution or release overreach is refused, use `NOT_RUN` and keep the `ECA-##` contract.
- Every coverage number states its unit (obligations or samples), numerator, denominator, stratum, and input version.

## How to Use

1. Read and follow `prompts/evaluation-coverage-analysis.md`.
2. Fix the coverage question, scope, obligation-list version, sample-inventory version, risk tiers and weights, and strata.
3. Deduplicate samples by equivalent scenario and obligation; map each sample to obligations with an evidence reference and oracle.
4. Classify every obligation as covered, uncovered, or unknown; compute raw and risk-weighted coverage per stratum.
5. Return the `ECA-##` verdict, high-risk gaps, and minimum sample additions; do not execute tests or approve release.

## Reference Files

- Always read `prompts/evaluation-coverage-analysis.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Obligation inventory:** every requirement, policy, or risk control becomes an obligation with ID, source, acceptance criterion, risk tier, and weight; an incomplete or missing list caps the verdict at `INCONCLUSIVE`.
2. **Sample mapping:** each sample links to obligations through an evidence reference and oracle; one sample may cover several obligations, and each obligation needs at least one valid mapped sample.
3. **Three-state classification:** covered means valid mapped evidence; uncovered means no mapped sample; unknown means unverifiable mapping, missing/stale oracle, or ambiguous evidence. Unknown is never counted as covered.
4. **Risk weighting and stratification:** report raw coverage, risk-weighted coverage, and per-stratum numerator/denominator and sample count; high-risk strata are reported separately and never blended into a single favorable number.
5. **Similar-sample pressure:** report sample volume apart from obligation coverage; many easy samples in one stratum cannot compensate for an uncovered high-risk obligation.
6. **Duplicates do not add coverage:** paraphrases, repeated runs of the same scenario, and resampled variants count once per obligation; dedupe by equivalent scenario and obligation.
7. **Coverage is not pass:** a covered obligation may still fail; never infer pass rate, quality, or release readiness from coverage.

## Core Constraints

- Analyze coverage only; do not execute tests, edit datasets, fabricate samples, or approve release.
- Never invent obligations, mappings, risk weights, strata, or coverage numbers.
- Missing obligation list, sample mapping, or risk weights means `INCONCLUSIVE`; never default to `COVERED`.
- Duplicates and near-duplicates add zero coverage.
- An uncovered or unknown high-risk obligation forces `GAP`; no aggregate percentage may hide it.
- Mask sensitive sample content; keep facts, inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] Coverage question, scope, obligation-list version, sample-inventory version, weights, and strata are fixed.
- [ ] Every obligation is classified covered, uncovered, or unknown with evidence and a reason.
- [ ] Duplicates and near-duplicates are deduplicated by equivalent scenario and obligation.
- [ ] Raw and risk-weighted stratified coverage is computed with explicit numerator and denominator.
- [ ] High-risk uncovered and unknown obligations appear first and are not averaged away.
- [ ] The verdict matches the evidence, and coverage is not written as pass, quality, or release approval.

## Common Pitfalls

- Counting samples instead of obligations.
- Letting two hundred similar happy-path samples paper over a missing high-risk rejection obligation.
- Treating unknown mapping as covered.
- Reporting one blended coverage percentage that hides an uncovered high-risk stratum.
- Writing coverage as pass rate or release readiness.

## Best Practices

- Drive the analysis with an obligation, sample, evidence, risk, and verdict matrix.
- Freeze and version the obligation list, weights, and strata before analyzing.
- Report per-stratum coverage beside the aggregate, highest risk first.
- Require one minimum sample addition for each uncovered or unknown obligation.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-coverage-analysis.md](prompts/evaluation-coverage-analysis.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
