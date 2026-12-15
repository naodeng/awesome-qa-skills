# Evaluation Coverage Analysis Prompt

Assess whether an evaluation set covers each obligation in the obligation list and report risk-weighted stratified coverage; do not execute tests.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the coverage question and scope, obligation list and version, sample inventory and version, sample-to-obligation mapping, oracles, risk tiers and weights, duplicate/equivalence rules, strata (risk tier, feature, user segment), and existing coverage reports.

## What to Do

1. Restate the coverage question, scope, obligation-list version, sample-inventory version, risk weights, and strata.
2. Deduplicate samples by equivalent scenario and obligation; state the dedup key.
3. Map every sample to obligations with an evidence reference and oracle, then classify each obligation as covered, uncovered, or unknown.
4. Compute raw and risk-weighted coverage per stratum with explicit numerator and denominator; list high-risk uncovered and unknown obligations first.
5. Return the `ECA-##` verdict, gaps, and minimum sample additions; do not execute tests or approve release.

## Execution Rules

- Analyze coverage only; do not execute tests, edit datasets, fabricate samples, or approve release.
- Without an obligation list, sample mapping, or risk weights, return `INCONCLUSIVE`; never default to `COVERED`.
- Duplicates and near-duplicates add zero coverage; count each equivalent scenario once per obligation.
- An uncovered or unknown high-risk obligation forces `GAP`; an aggregate percentage cannot hide it.
- Coverage is not pass: never infer pass rate, quality, or release readiness from coverage.
- Never invent obligations, samples, mappings, weights, strata, or coverage numbers; mask sensitive sample content.
- When refusing execution or release overreach, output `NOT_RUN` and keep the Human decision boundary; keep the `ECA-##` contract.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Obligation inventory: obligation ID, source, acceptance criterion, risk tier and weight, owning stratum; an incomplete list limits the verdict.
2. Sample mapping: sample ID, mapped obligations, evidence reference, oracle; one sample may cover several obligations, and one obligation needs at least one valid sample.
3. Three-state classification: covered (valid mapped evidence), uncovered (no mapped sample), unknown (unverifiable mapping, missing or stale oracle, ambiguous evidence); unknown is not covered.
4. Risk weighting and stratification: raw coverage, weighted coverage, per-stratum numerator/denominator, and sample count; report risk tiers separately.
5. Similar-sample pressure: report sample volume apart from obligation coverage; many easy samples in one stratum never compensate for an uncovered high-risk obligation.
6. Duplicates: dedupe by equivalent scenario and obligation; paraphrases, repeated runs of the same scenario, and resampled variants do not add coverage.
7. Verdict: every in-scope obligation covered by valid evidence -> `COVERED`; only fixable low/medium gaps or unknowns -> `PARTIAL`; any high-risk obligation uncovered or unknown, or a high-risk stratum below its required coverage -> `GAP`; missing inputs or unverifiable mapping -> `INCONCLUSIVE`.
8. Boundary: coverage does not replace pass rate, defect evidence, release approval, or execution results.

## Minimum Coverage Checklist

- Coverage question, scope, obligation-list version, sample-inventory version
- Risk tiers, weights, strata, duplicate/equivalence rules
- Sample dedup, sample-to-obligation mapping, evidence, oracle
- Covered/uncovered/unknown obligations with reasons
- Raw and risk-weighted coverage with numerator/denominator per stratum
- High-risk uncovered/unknown obligations, gaps, minimum additions
- Verdict, confidence, and Human decisions

## Output

### Goal and Scope

### Input Audit

### ECA-## Coverage Finding Contract

Each entry includes at least: obligation ID and source, risk tier and weight, mapped samples, evidence reference, oracle, state (covered/uncovered/unknown), contribution to coverage, gap, verdict contribution, confidence, and minimum addition.

### Coverage and Risk

### Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The analysis answers "which obligations does this eval set actually exercise, and which high-risk obligations remain uncovered or unknown".
- Coverage is not pass, quality, or release approval.
- Duplicates and similar samples never inflate obligation coverage.
- A third party can recompute every number from the obligation list, sample mapping, weights, and dedup rule.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Map each obligation to samples and assertions; mark topic-only matches without discriminating assertions as uncovered.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
