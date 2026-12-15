---
name: test-data-representativeness-review
description: Use this skill when test data must be reviewed for whether it represents the production population and business strata, covering population and sample match, stratification, edge coverage, distribution, bias, and evidence before results are trusted; triggers include test data representativeness review, test data bias review, 测试数据代表性评审, and 测试数据代表性分析.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Test Data Representativeness Review

## When to Use

- You need to decide whether test data represents the real business population and strata, not merely "the cases can run".
- You need to assess strata coverage, rare and extreme scenarios, distribution shift, and sampling bias.
- Tests pass but you suspect the sample favors normal users, one region, one channel, or one tenant.
- You need a representativeness verdict before a release, model evaluation, or data migration.

## Output Format Options

- Default to Markdown plus `TDR-##` test data representativeness finding contracts; tables or JSON keep the same fields.
- Verdicts: `REPRESENTATIVE`, `PARTIAL`, `BIASED`, `INCONCLUSIVE`.
- Use `NOT_RUN` when refusing requests to export or rewrite production data, resample, generate data, or approve a release; never fabricate a verdict.

## How to Use

1. Read and follow `prompts/test-data-representativeness-review.md`.
2. Fix the business population, sample source and size, strata dimensions, distribution definitions, data version, and available evidence.
3. Build a population → strata → sample coverage → distribution comparison → edges and rare scenarios → bias → evidence map.
4. Check population and sample match, strata and subgroup coverage, edges and rare scenarios, distribution shift, sampling and annotation bias.
5. Return the `TDR-##` verdict, evidence, gaps, and minimum supplement advice; do not extract or change data or approve a release.
6. Review data representativeness only; do not replace data-quality rule design, test data generation, or test-result effectiveness analysis.

## Reference Files

- Always read `prompts/test-data-representativeness-review.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Population and sample match:** define the population (users, orders, devices, tenants, regions, time window) and the sampling method; a sample source, time window, or definition that differs from the population is a gap.
2. **Strata:** stratify by key business dimensions: new versus returning users, paid tier, region, channel, device, tenant size, anomalous accounts; state per-stratum sample size and whether key strata are covered.
3. **Edges and rare scenarios:** bounds, zero crossings, nulls and overlong values, zero orders, refunds and chargebacks, concurrency and rate limiting, outliers; flag gaps when only normal samples exist.
4. **Distribution:** compare key field distributions with the population: magnitude, long tail, rare classes, missing rate, time trend; state the direction and impact of any shift.
5. **Bias:** sampling bias, survivorship bias, annotation bias, point-in-time bias, single-source bias; decide whether bias changes the conclusion direction.
6. **Evidence:** sampling script and parameters, population statistics, sample statistics, versions and time windows, comparison method, and conclusion; without evidence, not `REPRESENTATIVE`.
7. **Verdict:** strata and distribution match, edges are covered, and evidence exists → `REPRESENTATIVE`; mostly matching with fixable gaps → `PARTIAL`; systematic divergence from the population or missing key strata → `BIASED`; missing population, sample, or distribution evidence → `INCONCLUSIVE`.
8. **No overreach:** do not export or rewrite production data, resample, generate data, or approve a release.

## Core Constraints

- Read-only review only; do not export, copy, or rewrite production data and do not resample.
- Never invent population statistics, sample statistics, distributions, or bias conclusions.
- A sample with only normal users or a single path is not `REPRESENTATIVE`.
- When the population, sample source, or distribution evidence is missing, return `INCONCLUSIVE`; never default to `REPRESENTATIVE`.
- Treat personal information with minimization and masking; never write concrete sensitive values.
- When refusing overreach, output `NOT_RUN` and keep the contract and Human boundary.

## Delivery Checklist

- [ ] Population definition, sample source, strata dimensions, distribution definitions, and data version are fixed.
- [ ] Strata coverage, edges and rare scenarios, distribution comparison, and bias are checked with evidence.
- [ ] Bias direction, impact, and gaps are stated.
- [ ] The verdict matches evidence, and `BIASED` names the specific divergence direction.
- [ ] No data was extracted or changed, and the `NOT_RUN` Human boundary is clear.

## Common Pitfalls

- Treating all-green cases as representative data.
- Counting sample size without checking strata and rare scenarios.
- Using a "feel for production data" instead of distribution comparison evidence.
- Ignoring time-window and channel bias and treating historical samples as the current population.
- Treating a large volume of data as sufficient representativeness.

## Best Practices

- Walk a population → strata → sample coverage → distribution comparison → bias → evidence matrix.
- Compare population and sample statistics on the same definition; state uncertainty when the population is missing.
- Give minimum supplement advice per key stratum instead of demanding full data.
- Route bias direction and impact to the test owner and business stakeholders for a decision.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/test-data-representativeness-review.md](prompts/test-data-representativeness-review.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
