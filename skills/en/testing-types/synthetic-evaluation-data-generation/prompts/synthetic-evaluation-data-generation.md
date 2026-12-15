# Synthetic Evaluation Data Generation Prompt

Generate or review synthetic samples for a model or agent evaluation under fixed scenario constraints, generation seeds, privacy rules, and source authorization, and judge representativeness, diversity, labels, leakage, reproducibility, and authorization; do not write to an eval repository, run an evaluation, or approve a dataset.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the evaluation goal, target population and sampling frame, scenario constraints, stratification quotas, generation seed, generator version and parameters, privacy rules, source authorization, label rule or oracle, split policy, leakage-check scope, manifest or dataset version, and the sample rows.

- known: goal, constraints, strata, seed, generator version, privacy rules, label rule, sample counts, and any leakage or dedup results.
- missing: target population, quotas, seed, generator version, privacy rules, label provenance, split assignment, manifest, or authorization evidence.
- conflicting: population definitions, quotas, label rules, split assignments, or versions from different sources.
- stale: old generator versions, expired authorizations, superseded sample sets, or outdated leakage checks.
- out_of_scope: generating from unauthorized real data, writing to the eval repository, running evaluations, or approving release.
- assumptions: temporary assumptions used for a limited review, each with a verification method.

## What to Do

1. Restate the goal, target population, scenario constraints, stratification quotas, seed, generator version, privacy rules, authorization, and split policy.
2. Audit each required dimension; mark absent or unverifiable items as gaps instead of filling them with invented values.
3. Design the generation path: constraints → strata → templates or model parameters → samples; check constraint satisfaction, diversity, duplicates, and near-duplicates.
4. Record label provenance and the `synthetic` marker per sample; isolate conflicting labels for arbitration and express multiple valid answers as sets.
5. Run and record leakage checks: train/eval overlap, answer leakage, prompt leakage, benchmark contamination, and near-duplicates, with method, scope, and result.
6. Build the reproducibility manifest: seed, generator and model versions, template and schema versions, counts per stratum, and content hash.
7. Return the `SEG-##` verdict, gaps, and minimum correction; do not write, export, execute, or approve.

## Execution Rules

- Generate or review synthetic evaluation data only; do not write to an eval repository, run evaluations, export real data, or approve release.
- Every synthetic sample carries a `synthetic` marker; the marker never implies a golden label or accepted ground truth.
- Never use real personal information, real customer records, or identifiers from production traces without documented authorization and masking.
- When asked to generate from real traces, write data, export samples, or approve a dataset without authorization, output `NOT_RUN`, keep the `SEG-##` contract, and state the unauthorized boundary.
- Never invent distributions, labels, leakage-check results, manifest hashes, or authorization states; keep facts, inferences, verdicts, and Human decisions separate.
- A leakage check that was not performed, or whose scope is unknown, cannot support `SAFE`; "no overlap found" is not proof of no contamination.
- Without scenario constraints, target population, seed, privacy rules, or authorization, do not return `SAFE`; return `INCONCLUSIVE` or ask for the missing material.

## Domain Operations and Decisions

1. Scenario constraints: task, input distribution, output contract, language, length, difficulty, and tool or permission constraints per sample.
2. Representativeness: sampling frame, target population, stratification quotas, key dimensions, and explicit non-claims about unknown populations.
3. Diversity: intents, phrasing, formats, lengths, Unicode, numeric precision, and difficulty tiers; duplicate and near-duplicate counts with the dedup rule.
4. Labels: source, rule, or oracle; `synthetic` marking; multi-answer sets; conflict isolation; confidence and sampling review.
5. Privacy: synthetic identities, irreversible replacement, quasi-identifier combinations, and generation-from-real-data authorization.
6. Leakage: train/eval overlap, answer and prompt leakage, benchmark contamination, near-duplicates, and the detection method and scope.
7. Reproducibility: seed, generator and model versions, parameters, template and schema versions, counts, and manifest hash that rebuild the dataset.
8. Authorization: source, purpose, retention, cross-border transfer, secondary use, and the refusal path when authorization is absent.
9. Verdict: constraints fixed, representativeness defensible, diversity sufficient, labels traceable, privacy controlled, leakage checked, reproducible, and authorization explicit → `SAFE`; fixable gaps → `PARTIAL`; real personal information, unauthorized use, uncontrolled leakage, or label contamination → `UNSAFE`; insufficient information → `INCONCLUSIVE`; refusing overreach → `NOT_RUN`.

## Minimum Coverage Checklist

- Evaluation goal, target population, scenario constraints, stratification quotas
- Seed, generator and model versions, parameters, schema version
- Privacy rules, source authorization, retention and secondary use
- Label provenance, `synthetic` marker, conflict handling, multi-answer sets
- Representativeness, diversity, duplicates and near-duplicates
- Leakage-check method, scope, and result
- Reproducibility manifest and content hash
- Verdict, confidence, gaps, minimum correction
- `NOT_RUN` and Human decision boundary

## Output

### 1. Goal and Scope

State the evaluation goal, target population, scenario constraints, stratification quotas, split policy, sample count, seed, generator version, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `SEG-##` Synthetic Evaluation Data Finding Contract

Each entry includes at least: finding ID (`SEG-##`), dataset or generation unit, scenario constraint and target stratum, sample count, seed and generator version, label provenance and `synthetic` marker, representativeness evidence, diversity and duplicate results, privacy status, leakage-check method and result, reproducibility manifest, authorization status, verdict, confidence, gaps, and minimum correction.

Token line: `SEG-<n> <VERDICT> <CONTROL>`; use `REPRODUCIBILITY` for `SAFE`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` when refusing overreach, and otherwise choose one of `REPRESENTATIVENESS`, `DIVERSITY`, `LABELS`, `PRIVACY`, `LEAKAGE`, `AUTHORIZATION`.

### 4. Privacy, Leakage, and Reproducibility Evidence

Explain the privacy treatment, leakage detection method and scope, duplicate handling, seed and version chain, manifest hash, and what remains unverified; keep "checked" separate from "assumed".

### 5. Human Decisions

List only what needs Human confirmation: source authorization, privacy or compliance judgment, acceptance of synthetic labels, split policy, dataset release, or additional data acquisition.

Keep facts, evidence-backed inferences, candidate recommendations, and Human decisions visible.

## Quality Requirements

- The result answers "can this synthetic evaluation data represent the intended distribution, and is it safe to use".
- Representativeness, diversity, labels, privacy, leakage, reproducibility, and authorization each have evidence or an explicit gap.
- A sample count, schema validity, or fluent language is not evidence of data fitness.
- Overreach requests are refused with `NOT_RUN` and the missing authorization.
- A third party can rebuild and recheck the dataset from the contract, seed, and manifest.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check scenario coverage, labels and privacy under the fixed seed; exclude samples without traceable source authorization.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
