# Evaluation Reproducibility Review Prompt

Review the reproducibility of an evaluation run: check the manifest, pinned versions, environment, seeds, commands, artifacts, and independent rerun evidence, then report differences and uncontrollable factors; do not execute, rerun, or approve release.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the run manifest, code commit, model and immutable version, prompt/template version, tool/harness/evaluator versions, data version and content hash, configuration, environment, seed, repeat count, commands, artifacts, tolerance, equivalence criteria, and independent rerun record.

## What to Do

1. Restate the reproduction goal, run identity, allowed conditions, and intended use of the conclusion.
2. Check that the manifest agrees with the run record and that versions, hashes, commands, parameters, environment summary, and artifacts are complete.
3. Check whether the environment, seeds, repeat count, commands, and artifacts let a third party rerun as-is.
4. Check independent rerun evidence: executor, time, machine, identical conditions, pre-declared tolerance and equivalence criteria, and item-by-item differences.
5. Return the `ERR-##` verdict, evidence, difference classes, gaps, and minimum rerun plan; do not execute, rerun, edit inputs or configuration, or approve release.

## Execution Rules

- Review reproducibility only; do not execute evaluations, rerun, edit inputs/configuration/logs, or approve release.
- A single run, a missing manifest, missing version identity, or missing independent rerun evidence caps the result at `INCONCLUSIVE`; never return `REPRODUCIBLE`.
- Unidentifiable or drifted model, prompt, data, or environment versions must explicitly limit the conclusion.
- Tolerance and output equivalence criteria are declared before results are seen and never relaxed afterwards.
- `REPRODUCIBLE` is unavailable when artifacts are missing, the manifest contradicts commands or results, or differences are unexplained.
- Never invent versions, hashes, seeds, repeat counts, commands, artifacts, or rerun results; mask sensitive values.
- Separate expected nondeterminism, uncontrollable drift, and unexplained differences; do not label model sampling variance as environment drift.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Run identity: run_id, code commit, model ID and immutable version, prompt/template version, tool/harness/evaluator versions, data version and hash, configuration hash.
2. Manifest: versions, commands, parameters, environment summary, artifact hashes, run time, and consistency with the run record.
3. Pinned environment: image digest, dependency lock, OS and driver, region and endpoint, feature flags, cache state.
4. Seeds and repeats: seed strategy, repeat count, independence, per-run seed record, observation method.
5. Executable commands: working directory, environment variable placeholders, parameters, and order; secrets appear only as placeholders.
6. Artifacts: inputs, raw outputs, logs, sample-level scores, aggregate metrics, hashes, and retention location.
7. Independent rerun: executor, time, machine, condition agreement, pre-declared tolerance and equivalence criteria, item-by-item differences, sample-level comparison.
8. Difference classes: expected nondeterminism, uncontrollable drift (environment/data/version), unexplained differences, and the handling proposed for each.
9. Verdict: complete manifest, identifiable and pinned versions, identical environment and data, re-checkable commands and artifacts, and an independent rerun within the pre-declared tolerance → `REPRODUCIBLE`; fixable gaps or explainable partial drift → `PARTIAL`; version/data/environment drift making runs non-comparable, a rerun outside tolerance, or a manifest contradicting results → `NON_REPRODUCIBLE`; a single run or missing critical evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Reproduction goal, run identity, allowed conditions, intended use
- Model/prompt/tool/harness/evaluator/data versions and hashes
- Manifest, pinned environment, seeds, repeat count
- Commands, artifacts, retention location
- Independent rerun evidence and pre-declared tolerance
- Difference classes and uncontrollable factors
- Verdict, confidence, gaps, minimum rerun plan
- `NOT_RUN` and the Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `ERR-##` Reproducibility Review Finding Contract

Each entry includes at least: finding ID, run identity, manifest, pinned versions, environment, seeds and repeats, commands, artifacts, independent rerun evidence, difference classes, verdict, confidence, gaps, and minimum rerun plan.

### 4. Difference, Variance, and Uncontrollable-Factor Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The review answer says whether a third party can rerun under the same conditions from the manifest and commands, and whether differences stay within the pre-declared tolerance.
- Reproducible is not written as metric met, task success, or release approval.
- A single run, unidentifiable versions, missing artifacts, undeclared tolerance, or unexplained differences are explicit.
- A third party can re-check the conclusion from the same manifest, commands, and equivalence criteria.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Check input, environment, model and evaluator fingerprints; list missing artifacts when run conditions cannot be reconstructed.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
