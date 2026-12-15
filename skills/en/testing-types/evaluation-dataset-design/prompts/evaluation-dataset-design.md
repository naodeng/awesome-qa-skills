# Evaluation Dataset Design Prompt

Design a reviewable sampling frame, stratified quotas, dev/holdout split, and data card from the target population, task strata, and source authorization; do not collect unauthorized data, edit source data, or publish the dataset.

## Input

Start with an input audit recording known, missing, conflicting, stale, out_of_scope, and assumptions:

- known: target population (objects, time window, channel, inclusion/exclusion rules), task strata, source and authorization basis, retention period, masking rules, available sample volume, existing data card, and split goal.
- missing: population definition, stratification plan, source authorization, split rules, grouping keys, or data card fields.
- conflicting: population versus sampling frame, overlapping strata, quota totals versus sample size, or authorization scope versus purpose.
- stale: expired data snapshots, old stratum or data card versions, or historical samples that do not match the current task.
- out_of_scope: collecting unauthorized data, editing source data, publishing the dataset, approving data use, or accepting privacy risk.
- assumptions: assumptions used to produce a bounded design, each with a verification method.

## What to Do

1. Restate in one sentence the target population, task strata, source authorization, data card version, and split goal.
2. Define the sampling frame, inclusion/exclusion rules, coverage gaps, and unreachable part.
3. Define mutually exclusive and decidable task strata, quotas and rationale per stratum, and a minimum quota or full inclusion for rare high-risk scenarios.
4. Define the dev/holdout split rule, grouping keys, and seed; check that no group crosses sets and regroup if needed.
5. Return the `EVD-##` contract, data card, gaps, and minimum corrections; do not collect, edit, or publish.

## Execution Rules

- Define the population before the frame; a convenience sample must be labeled with its limits and never claimed to represent an unknown population.
- Unauthorized sources never enter the dataset; source, authorization basis, and retention period must be recorded item by item.
- The same user, session, or document crossing sets requires regrouping; an untreated leak is `BIASED`.
- Rare high-risk scenarios need their own stratum with a minimum quota or full inclusion; proportional dilution without disclosure is `BIASED`.
- Never invent the population, sampling frame, quotas, sample counts, authorization basis, or data card content.
- Design only; do not collect unauthorized data, edit source data, publish the dataset, or approve data use.
- Keep facts, assumptions, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Population definition: objects, time window, channel, language, inclusion/exclusion rules, unreachable part, and unobservable part.
2. Sampling frame: candidate sources, coverage method, de-duplication rules, coverage gaps, convenience-sample limits, and sampling method.
3. Task strata: build mutually exclusive strata by intent, difficulty, risk, or channel; state the decision rule and boundary-sample ownership.
4. Quotas: target and minimum sample per stratum with rationale; rare high-risk scenarios get their own stratum with a minimum quota or full inclusion.
5. Source authorization: source list, authorization basis, purpose limits, retention period, personal-data handling, and masking rules.
6. Split: dev/holdout ratio, grouping keys (user/session/tenant/document), random seed, de-duplication, and cross-check; report a zero cross-set group count.
7. Data card: name/version, population, strata and quotas, sampling frame, split rule and grouping keys, sample counts, source and authorization, masking, known bias, limitations, date, and owner.
8. Verdict:
   - Clear population, covering frame, complete strata and quotas (including rare high risk), authorized sources, leak-free grouped split, complete data card → `REPRESENTATIVE`.
   - Fixable gaps (for example an under-filled stratum that is disclosed, or a data card missing its owner) that do not weaken high-risk coverage → `PARTIAL`.
   - Known systematic bias: cross-set session leakage, rare high risk not stratified, a convenience sample posing as the population, unauthorized sources, or an undisclosed quota shortfall → `BIASED`.
   - Missing target population, task strata, or source authorization, so representativeness cannot be judged → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Target population, time window, channel, inclusion/exclusion rules, and unreachable part
- Sampling frame, candidate sources, de-duplication rules, and coverage gaps
- Task strata, decision rules, and mutual exclusivity
- Stratified quotas, minimum samples, and rare high-risk handling
- Source authorization, purpose limits, retention period, and masking rules
- Dev/holdout split, grouping keys, seed, and cross-set leakage check
- Data card fields, known bias, limitations, and owner
- Verdict, confidence, gaps, and minimum corrections

## Output

### 1. Population and Goal

State the target population, time window, channel, inclusion/exclusion rules, split goal, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### EVD-## Findings Contract

Each dataset design must include:

- Dataset ID (`EVD-##`)
- Target population and time window
- Task strata, decision rules, and mutual-exclusivity statement
- Stratified quotas and minimum samples; separate handling and inclusion method for rare high-risk scenarios
- Sampling frame, candidate sources, de-duplication rules, and coverage gaps
- Source authorization, purpose limits, retention period, and masking rules
- Dev/holdout ratio, grouping keys, seed, and cross-set leakage check result
- Data card: version, sample counts, known bias, limitations, date, and owner
- Verdict (`REPRESENTATIVE` / `PARTIAL` / `BIASED` / `INCONCLUSIVE`) and confidence
- Gaps, limitations, and minimum corrections

### 3. Sampling and Split

List the sampling frame, quotas, minimum samples, and obtainable samples per stratum; state split order, grouping keys, and leakage check.

### 4. Data Card

Draft the data card by field, stating known bias, unreachable part, and applicable boundary.

### 5. Human Decisions

Keep facts, assumptions, verdicts, and pending decisions visible; data authorization, privacy approval, and dataset release belong to a Human.

## Quality Requirements

- The design answers "where the samples come from, which strata they cover, how they split, and whether they can represent the target population".
- Rare high-risk scenarios are not diluted by proportional sampling and have a minimum quota or full inclusion.
- The same user, session, or document never crosses dev and holdout, and the leakage check is reviewable.
- Populations, authorizations, and sample counts are never invented; no representativeness claim is made about an unknown population.
- A third party can reproduce the conclusion through population → strata → quotas → grouping keys → data card.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Fix the target population and authorized sources before allocating strata; prevent related samples leaking across development and holdout splits.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
