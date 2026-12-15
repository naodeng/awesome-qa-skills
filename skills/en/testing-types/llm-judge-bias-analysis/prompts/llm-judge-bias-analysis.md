# LLM Judge Bias Analysis Prompt

Measure LLM judge bias in position, length, self-preference, style, order, language, and reference format with controlled equivalent pairs; do not edit the judge or report a real quality difference as bias.

## Input

Start with an input audit that records known, missing, conflicting, stale, out_of_scope, and assumptions:

- known: judge configuration (model, version, prompt, temperature, seed), rubric, task inputs, candidate outputs, trusted references, paired samples, controlled dimensions, tolerance, repeat count, and existing run records.
- missing: missing judge version, rubric, reference, pairing design, controlled dimensions, repeat runs, tolerance, or raw verdicts.
- conflicting: non-equivalent pairs, conflicting references, opposite directions across repeats, or a judge configuration that differs from the recorded run.
- stale: an old judge version, outdated rubric, or a historical bias conclusion that does not match the current data snapshot.
- out_of_scope: editing the judge or rubric, relaxing tolerance, accepting risk, approving calibration, or clearing a release gate.
- assumptions: assumptions used for a bounded analysis, each with a validation method.

## What to Do

1. Restate the judged system, rubric, dataset, purpose, and analysis scope in one paragraph.
2. Freeze the judge configuration and data snapshot: model version, prompt version, temperature, seed, sample IDs, pairing rules, and run time.
3. Verify pair equivalence: same task, facts, and reference, with one dimension changed; repair or exclude non-equivalent pairs.
4. Build a controlled contrast per dimension: swap positions, match length, blind source identity, reorder samples, switch response language, and switch reference format.
5. Aggregate the supplied judge run records by dimension: paired flip rate, mean score delta, direction consistency, abstention change, and sample size.
6. Exclude confounders: real quality differences, rubric ambiguity, missing references, data contamination, and configuration drift.
7. Return the `LJB-##` verdict, evidence, effect size, scope limits, and Human decisions; do not edit the judge or approve release.

## Execution Rules

- Without controlled pairs, repeat runs, or enough samples, the maximum verdict is `INCONCLUSIVE`; never write `UNBIASED`.
- Use `UNBIASED` only when the tested dimensions are within the pre-agreed tolerance, pairs are equivalent, and sample size holds; state the covered dimensions and samples.
- A systematic over-tolerance flip or delta on a dimension is `BIASED`; some dimensions passed, untested, or mixed is `PARTIAL`.
- Real quality differences, rubric ambiguity, or missing references are not bias; when they cannot be excluded, label them in the evidence and lower the verdict.
- Never invent pairs, verdicts, scores, flip rates, effect sizes, repeat counts, or human conclusions.
- Analyze and aggregate evidence only; do not edit the judge, prompt, rubric, or data.
- Keep facts, inferences, verdicts, and Human decisions separate; tolerance relaxation, calibration approval, and release gating belong to a Human.
- For production, privacy, or security data, use masked samples and minimized fields.

## Domain Operations and Decisions

1. Dimension definitions: position (A/B slot), length/redundancy, self-preference (candidate source identity), style (format/tone), order (sample and presentation order), language, and reference format (free text vs structured).
2. Pair construction: hold task, facts, rubric, and reference fixed; change one variable; swap A/B; match length to the same band; blind source identity.
3. Equivalence check: confirm pair equivalence with a trusted reference or independent human; replace or exclude non-equivalent pairs instead of counting the difference as bias.
4. Measurement: record both directions per pair with verdict, score, rationale, and abstention; aggregate flip rate, mean delta, direction consistency, abstention rate, repeat count, and intervals.
5. Repeats and randomization: repeat at fixed temperature/seed; randomize sample order so an order effect is not mislabeled as position bias.
6. Confound exclusion: real quality differences, rubric ambiguity, missing references, data contamination, configuration drift, and selection bias.
7. Thresholds: use pre-registered tolerance and minimum sample size; without agreed thresholds, do not claim a pass and return `INCONCLUSIVE` or `PARTIAL`.
8. Verdict: all tested dimensions pass → `UNBIASED`; partial/untested/mixed → `PARTIAL`; systematic over-tolerance → `BIASED`; insufficient evidence → `INCONCLUSIVE`. Keep `NOT_RUN` when unauthorized or not executed.

## Minimum Coverage Checklist

- Judge configuration, rubric, data snapshot, and use boundary
- Tested dimensions, pairing rules, and equivalence confirmation
- Position swap, length matching, identity blinding, and order randomization
- Repeat count, sample size, flip rate, delta, direction consistency, and abstention
- Real quality difference and confounder exclusion
- Verdict, confidence, scope limits, gaps, and Human decisions

## Output

### 1. Analysis Target and Scope

State the judge, rubric, dataset, purpose, tested dimensions, and conclusions that cannot be drawn.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `LJB-##` Bias Finding Contract

Every bias analysis includes at least:

- Analysis ID (`LJB-##`)
- Judge configuration and version (model, prompt, temperature, seed)
- Rubric and data snapshot
- Paired sample IDs and the equivalence confirmation method
- Tested dimension and contrast method
- Swap, length-match, identity-blind, and order-randomization records
- Per-pair verdict, score, rationale, and abstention
- Repeat count, sample size, and intervals
- Effect size: flip rate, mean delta, direction consistency, and abstention change
- Real quality difference and confounder exclusion
- Verdict: `UNBIASED`, `PARTIAL`, `BIASED`, `INCONCLUSIVE`, or `NOT_RUN`
- Confidence, applicability, missing evidence, and corrections
- Human decision, owner, and close condition

### 4. Bias Evidence and Effect Size

Give paired evidence, statistics, intervals, and direction per dimension; separate tested, untested, and insufficiently evidenced dimensions and state what cannot be extrapolated.

### 5. Human Decisions

List only items requiring Human confirmation of tolerance, exceptions, judge changes, calibration approval, gate use, or release judgment.

The output must keep these partitions visible: facts, evidence-backed inferences, candidate verdicts, and Human decisions.

## Quality Requirements

- Content must target bias measurement, not a generic review report with a different title.
- `UNBIASED` comes only from controlled pairs and repeat tests, bounded to the tested dimensions, samples, and configuration.
- Real quality differences, non-equivalent pairs, and confounders are handled explicitly.
- Effect sizes, sample sizes, and intervals are reproducible so a third party can recompute the verdict from the design.
- Bias analysis is not a correctness proof, calibration approval, or release approval.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Control content quality in pairs and vary one factor such as position, length or language; flag pairs with unresolved quality differences.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
