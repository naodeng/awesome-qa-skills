# Test Data Representativeness Review Prompt

Review whether test data represents the real business population and strata, covering population and sample match, stratification, edges and rare scenarios, distribution, bias, and evidence; read-only, no data extraction or change, no release approval.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the population definition and statistics, sample source and size, sampling method and parameters, strata dimensions, distribution definitions, data version and time window, and available evidence.

## What to Do

1. Restate the business population, sample scope, strata dimensions, distribution definitions, and data version.
2. Build a population → strata → sample coverage → distribution comparison → edges and rare scenarios → bias → evidence map.
3. Check whether population and sample definitions, time windows, and sources match, and whether the sample size supports stratified conclusions.
4. Check key strata, edges and rare scenarios, and differences between key field distributions and population statistics.
5. Check sampling bias, survivorship bias, annotation bias, point-in-time bias, and single-source bias.
6. Return the `TDR-##` verdict, evidence, gaps, and minimum supplement advice; do not extract or change data or approve a release.

## Execution Rules

- Read-only review only; do not export, copy, or rewrite production data, resample, or generate data.
- Every representativeness conclusion needs population statistics, sample statistics, sampling parameters, or distribution comparison evidence.
- A sample with only normal users or a single path cannot be `REPRESENTATIVE`.
- When the population definition, sample source, or distribution evidence is missing, return `INCONCLUSIVE`; never default to `REPRESENTATIVE`.
- Never invent population, sample, distribution, or bias conclusions; minimize and mask sensitive fields.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Population and sample: population definition, sampling method, time window, source, and definitions must match.
2. Strata: sample size and coverage for new versus returning users, paid tier, region, channel, device, tenant size, and anomalous accounts.
3. Edges and rare scenarios: bounds, zero crossings, nulls and overlong values, zero orders, refunds and chargebacks, concurrency and rate limiting, outliers.
4. Distribution: magnitude, long tail, rare classes, missing rate, and time trend of key fields compared with the population.
5. Bias: sampling, survivorship, annotation, point-in-time, and single-source bias and their impact on conclusion direction.
6. Verdict: strata and distribution match, edges covered, and evidence exists → `REPRESENTATIVE`; mostly matching with fixable gaps → `PARTIAL`; systematic divergence or missing key strata → `BIASED`; missing population, sample, or distribution evidence → `INCONCLUSIVE`.
7. No overreach: do not extract or change data, resample, or approve a release.

## Minimum Coverage Checklist

- Population definition, statistics definition, and data version
- Sample source, sampling method, and size
- Strata dimensions and key-stratum coverage
- Key field distributions compared with the population
- Edges and rare scenarios
- Bias types and impact direction
- Verdict, confidence, gaps, minimum supplement advice
- `NOT_RUN` and the Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `TDR-##` Test Data Representativeness Finding Contract

Each entry includes at least: finding ID, data or field, population definition, sample source and size, strata coverage, edges and rare scenarios, distribution comparison, bias type, evidence, verdict, confidence, gaps, and minimum supplement advice.

### 4. Bias Direction and Impact Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "can this test data represent the real population and key strata".
- Passing cases, a large data volume, or a production source is not `REPRESENTATIVE`.
- Missing strata, missing edges, distribution shift, and bias direction are explicit.
- Conclusions are reproducible from population → strata → distribution comparison → bias by a third party.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare sample and population strata and boundary values; do not claim representativeness without population data.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
