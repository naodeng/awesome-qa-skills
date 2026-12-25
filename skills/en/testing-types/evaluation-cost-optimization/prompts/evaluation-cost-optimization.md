# Evaluation Cost Optimization Prompt

Assess whether an evaluation cost-reduction plan is within budget, preserves coverage, keeps miss risk controlled, and is reproducible; do not run the evaluation.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on cost logs, baseline, budget, task set and risk tiers, coverage requirements, quality gates, judge configuration, caching/sampling/cascade plans, holdout rules, retry and Human cost, and the use boundary.

## What to Do

1. Restate the baseline, budget, task set and risk tiers, coverage requirements, quality gates, and cost-reduction target.
2. Recompute each technique's cost, savings, coverage impact, and miss risk.
3. Check cache-key versioning and holdout isolation, stratified-sampling representativeness, and cascaded-judge consistency.
4. Return the `ECO-##` verdict, savings/coverage/risk table, and minimum corrections against the budget and coverage requirements.
5. Do not run the evaluation, buy credits, or change budgets or gates.

## Execution Rules

- Assess existing cost and coverage evidence only; do not execute, rerun, buy credits, or change budgets, billing, or gates.
- Skipping high-risk samples, cross-version caching, holdout leakage, weakening a critical judge, or a required-coverage drop means the plan cannot be `EFFICIENT`.
- No baseline, no cost log, no coverage evidence, or no budget unit means `INCONCLUSIVE`.
- Cost reduction does not replace quality gates; coverage loss must be quantified and sent to a Human.
- Never invent costs, hit rates, savings, coverage, or miss data.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Baseline: units, time window, model and judge versions, sample size, failure/retry/Human cost.
2. Risk tiers: high, medium, and low risk with language, capability, and severity strata; high-risk tiers are full-coverage or carry a miss upper bound.
3. Sampling: ratio, seed, sample size, confidence interval, and stratum weights; check representativeness.
4. Caching: versioned keys and parameters, holdout isolation, hit rate, invalidation, and contamination checks.
5. Judges: cascade tiers, call counts, consistency spot checks; critical verdicts cannot rely only on a weak judge.
6. Budget: cap, spend, remaining, overrun handling, and stop conditions; savings are reproducible against the baseline.
7. Coverage: required coverage, monitored metrics, and quality gates; quantify any drop.
8. Miss risk: false negatives, false positives, long-tail and high-risk sample miss bounds.
9. Verdict: reproducible savings, no coverage drop, controlled miss risk, within budget → `EFFICIENT`; limited savings or a small coverage drop with bounded risk → `PARTIAL`; savings invalid, coverage or gates damaged, cache leakage, or a wrong cost account → `INEFFICIENT`; insufficient evidence → `INCONCLUSIVE`; refusal → `NOT_RUN`.

## Minimum Coverage Checklist

- Baseline, budget, and cost unit
- Risk tiers, sampling, caching, and cascaded judges
- Coverage requirements, quality gates, and holdout
- Savings, coverage change, and miss risk
- Verdict, confidence, gaps, and minimum corrections
- `NOT_RUN` and Human decision boundary

## Output

### 1. Goal and Scope

State the baseline cost, budget, task set, risk tiers, coverage requirements, quality gates, cost-reduction target, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `ECO-##` Evaluation Cost Optimization Contract

Each entry includes at least: finding ID, baseline cost, budget, technique, sampling/cache/judge configuration, coverage impact, miss risk, savings, verdict, confidence, gaps, and minimum corrections.

Token line: `ECO-<n> <verdict> <control token>`; use `COVERAGE` for `EFFICIENT`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` for refusal, and `SAMPLING`, `CACHE`, `JUDGE`, `BUDGET`, or `RISK` otherwise. Use exactly one control token per verdict.

### 4. Cost, Coverage, and Risk

List baseline cost, post-change cost, saving sources, coverage change, miss upper bound, and stop conditions; separate reproducible savings from estimates.

### 5. Human Decisions

List only decisions needing a Human: confirmation, accepting a coverage drop, adding budget, approving a cache policy, or deciding whether to continue.

Keep facts, evidence-backed inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "how much was saved, did coverage hold, and is the miss risk acceptable".
- Do not write a lower bill as a quality improvement or a passed gate.
- Cache, sampling, judge, and budget boundaries are explicit.
- A third party can reproduce the conclusion from the baseline, strata, and coverage table.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare savings and missed-risk by stratum; flag cache reuse when keys omit model or prompt versions.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.

## Cost per effective generated test

Report generated, deduplicated, independently accepted and unknown counts separately. The effective denominator includes only traceable, oracle-defined, independently accepted, nonduplicate tests; exclude duplicates, unreviewed and rejected items. Include actual generation, failed/retried attempt, judge and human-review costs within a fixed currency and window, deduplicated by cost record ID. Divide total cost by the effective denominator; zero denominator, missing rates or incomplete ledgers give null/INCONCLUSIVE. Generated count cannot substitute for effectiveness. Without monetary rates report time only. Synthetic review flags are not calibration gold; unit cost does not establish ROI or effectiveness uplift. Follow bounded JSON field contracts without extra decision rows.
