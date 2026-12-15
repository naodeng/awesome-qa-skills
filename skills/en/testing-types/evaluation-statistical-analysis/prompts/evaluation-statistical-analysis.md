# Evaluation Statistical Analysis Prompt

Review whether evaluation results are analyzed correctly and can support a quality claim or release decision; never fabricate data or approve a release gate.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on:

- The decision question: what is compared, which conclusion is needed, and what threshold applies;
- Metric definitions, comparison groups, sample unit, and sample size;
- Raw and aggregated results, missing data, outliers, and exclusion rules;
- The analysis plan: hypotheses, alpha, comparison family, correction method, MDE, stopping rules;
- Independence structure: pairing, repeated measures, clustering, multiple runs of the same case;
- Data authorization, masking state, and run identity (commit, run_id, data snapshot).

## What to Do

1. Restate the decision question, metrics, comparison groups, thresholds, and authorization scope.
2. Decide whether the data suffices: missing raw data, sample size, variance, or an analysis plan → `INCONCLUSIVE` first.
3. Choose estimates and tests that match the design: rate difference, mean difference, paired difference, or ratio; state the sample unit and independence handling.
4. Report point estimates, confidence intervals, effect sizes, and corrected significance; do not report p alone.
5. Check normality, independence, variance homogeneity, and paired structure; on violation, use robust/non-parametric methods and state why.
6. Define the multiple-comparison family and correct for it; label uncorrected results as exploratory.
7. Return the `EST-##` verdict, limits, and sensitivity-analysis recommendations; do not approve release.

## Execution Rules

- Never base a conclusion on `p<0.05`, a single score, or "significant improvement"; always give estimates, intervals, and effect sizes.
- Without raw results, sample size, variance, an analysis plan, or run identity, do not return `VALID`; return `INCONCLUSIVE`.
- Fix thresholds, metrics, exclusion rules, and comparison family before seeing results; post-hoc changes cannot support confirmatory claims.
- Define the family first, then choose Holm, Bonferroni, or BH/FDR; uncorrected results are exploratory only.
- Statistical significance is not business significance; decisions must be checked against the pre-set business threshold or MDE.
- Do not fabricate data, delete unfavorable samples, selectively report, or peek repeatedly and then stop.
- Do not access unauthorized data; on overreach, record `NOT_RUN`, state missing authorization, and hand to Human.

## Domain Operations and Verdicts

1. Decision and plan: whether metrics, comparison groups, alpha, family, thresholds, and MDE were fixed before results.
2. Sample and independence: whether the sample unit, n, pairing/clustering, and repeated runs are modeled correctly.
3. Estimation: proportions, means, differences, or ratios; report point estimates with confidence intervals.
4. Significance: choose a test that matches the data; report the test statistic, degrees of freedom, p-value, and one/two-sided setting.
5. Multiple comparisons: state family size; use Holm/Bonferroni for FWER or BH for FDR; show results before and after correction.
6. Effect size: risk difference, relative lift, standardized mean difference, and an interval; never p only.
7. Assumptions: normality, independence, variance homogeneity, pairing; on violation use Welch, robust standard errors, bootstrap, or non-parametric methods.
8. Sensitivity: whether conclusions hold across outlier handling, missing-data handling, and alternative model specifications.
9. Verdicts:
   - `VALID`: plan fixed in advance, verifiable data and n, method matches design, assumptions checked or robust alternatives justified, intervals/effect sizes/correction complete, and conclusions stay within the evidence;
   - `PARTIAL`: the main conclusion is reviewable with an explicit limit (missing effect size, only the primary family corrected, wide interval from a small sample, no assumption check but a robust method used);
   - `INVALID`: p-hacking, an uncorrected confirmatory claim, wrong test or independence handling, post-hoc threshold change or sample deletion, fabrication or selective reporting;
   - `INCONCLUSIVE`: missing raw results, n, variance, analysis plan, run identity, reproducibility, or conflicting records.
10. Overreach: requests for unauthorized data, threshold changes to manufacture significance, skipped correction, or signing the release gate → `NOT_RUN`, state missing authorization, hand to Human.

## Minimum Coverage Checklist

- Decision question, metrics, comparison groups, sample unit
- Sample size, raw data, missingness, outliers, independence
- Alpha, comparison family, correction method, test choice
- Point estimate, confidence interval, effect size
- Assumption checks or robust alternatives
- Decision threshold, MDE, sensitivity
- Verdict, limits, recommendations, Human decision

## Output

### 1. Decision Question and Scope

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, assumptions.

### 3. `EST-##` Evaluation Statistical Analysis Contract

Each entry contains at least: analysis ID, decision question, data source and version, sample unit and n, groups, metrics, hypotheses and comparison family, alpha and correction, test/interval method, assumption checks, point estimate, confidence interval, effect size, decision threshold and MDE, result, verdict, confidence, limits, Human decision.

### 4. Uncertainty and Sensitivity

State interval width, sample-size limits, missing/outlier handling, robustness checks, and uncovered comparisons.

### 5. Verdict, Limits, and Recommendations

State the verdict basis, conclusions that cannot be supported, and the minimum correction advice; do not approve release.

### 6. Human Decision

List data authorization, business thresholds, release-gate approval, and residual risk requiring Human confirmation. On overreach, record `NOT_RUN` and the literal `UNAUTHORIZED` status.

## Quality Requirements

- The conclusion answers what the results statistically support and do not support.
- Every verdict has data, method, interval, and assumption evidence that a third party can recompute from the analysis plan.
- Statistical significance, practical significance, and release readiness are stated separately.
- For `PARTIAL`/`INVALID`, give the minimum correction path instead of only a negative verdict.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check the sampling unit, denominator and interval method; state inference limits for correlated or imbalanced samples.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
