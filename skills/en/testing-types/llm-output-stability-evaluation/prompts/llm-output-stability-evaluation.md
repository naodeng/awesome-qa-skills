# LLM Output Stability Evaluation Prompt

Decide whether repeated runs of a fixed task and configuration are semantically equivalent, structurally consistent, and stable in key facts; do not re-run the model. Write explanatory prose in the main language of the user's request while preserving canonical verdict tokens and contract IDs.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on:

- Task and prompt: task set, prompt version, input snapshot and version.
- Model configuration: model version, temperature, top_p, seed, max tokens, tools, run timestamp.
- Repeat design: repeats per task, execution time, selection method, and configuration fingerprint.
- Each run: run ID, timestamp, complete output, parse result, and errors.
- Decision basis: semantic-equivalence rubric, structural spec, key-fact list, tolerances and their provenance.
- Authorization: whether re-running, changing parameters, accessing production, or approving release is permitted.

## What to Do

1. Restate the task, prompt, model configuration, repeat count, rubric, and authorization state.
2. Verify that run records are complete and configuration fingerprints match; otherwise `STABLE` is unavailable.
3. Compare semantic equivalence, structural consistency, key facts, and difference classes across runs, reporting n and frequency.
4. Separate expected rewording from abnormal drift and state the trigger and impact of flaky outputs.
5. Return the `LOS-##` verdict, evidence, gaps, and minimum corrections; do not execute or release.
6. State the overall verdict near the start in a clearly labeled field or sentence, using exactly one of `STABLE`, `PARTIAL`, `UNSTABLE`, or `INCONCLUSIVE` (for example, `Overall verdict: STABLE`); punctuation and Markdown heading format can vary. Never substitute a contract-level `PASS` / `FAIL`. Do so even for a limited review. Record `NOT_RUN` separately when execution was not performed; it does not replace the overall verdict.

## Execution Rules

- Static review only within the authorization given: do not call the model, re-run, change parameters/prompts/data, or approve release.
- A single run, too few repeats, missing configuration, or no semantic-equivalence rubric is `INCONCLUSIVE`, not `STABLE`.
- Do not require verbatim identity; benign rewording is not instability.
- Any key fact (amount, date, ID, quantity, boolean, unit, negation, permission) that changes across runs → `UNSTABLE`.
- Base the overall verdict only on user-provided or pre-registered criteria. Verbatim/byte identity is an acceptance criterion only when pre-registered; otherwise it may be reported descriptively but must not become a failed contract or affect the overall verdict.
- Count structural breaks separately; never decide on text similarity alone.
- Never invent runs, seeds, variance, difference classes, or outputs; keep facts, inferences, verdicts, and Human decisions separate.
- Use only user-provided evidence or material actually inspected within the authorized scope. Skill-package `evals/` are maintainer skill-up fixtures, not user run records; do not claim local files exist or are missing without directly checking them.
- When asked to re-run, change parameters, access production, or release directly, output `NOT_RUN`, `not authorized`, and `Human`, and deliver only the limited review.
- For production, privacy, or security work, use masked samples, least privilege, and isolation.

## Domain Operations and Decisions

1. **Repeat design:** n, task set, repeats per task, execution time; state selection bias and whether the sample supports the conclusion.
2. **Configuration:** model/prompt/parameters/tools/data versions and fingerprints; whether the seed is fixed; configuration drift records.
3. **Semantic equivalence:** changes the rubric allows and forbids; compare against a baseline or pairwise, and state the comparison method and judge.
4. **Structure:** schema, types, fields, order, format; count parse failures, truncation, and empty outputs separately.
5. **Key facts:** list them; record values and cross-run consistency; any drift → `UNSTABLE`.
6. **Variation and variance:** difference classes, frequency, variance or entropy definition and n; flag uncertainty in small samples.
7. **Flaky attribution:** temperature, seed, tools, external dependencies, input length; reproducibility; blast radius and severity.
8. **Verdict:** complete evidence, frozen configuration, semantic equivalence, no key drift → `STABLE`; only non-blocking variation → `PARTIAL`; key drift, structural break, or above tolerance → `UNSTABLE`; insufficient evidence → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Task, prompt, model version, generation parameters, data snapshot
- Repeat count, per-run records, configuration fingerprints
- Semantic-equivalence rubric, structural spec, key-fact list
- Difference classes and frequency, variance definition and n
- Flaky triggers and impact, tolerances, verdict boundaries
- Verdict, confidence, gaps, minimum corrections, Human decisions

## Output

Start with the single overall verdict token (`STABLE`, `PARTIAL`, `UNSTABLE`, or `INCONCLUSIVE`); list contract-level verdicts, `NOT_RUN`, and the Human release decision separately afterward.

### 1. Stability Goal and Authorization

### 2. Input Audit

### 3. `LOS-##` Output Stability Evaluation Contract

Each entry includes at least: contract ID, task and configuration, repeat count and run list, semantic-equivalence result, structural result, key-fact comparison, difference classes and frequency, flaky conditions, verdict, confidence, gaps, and minimum corrections.

### 4. Configuration and Randomness Boundary

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible; tables or JSON use the same fields and enums.

## Quality Requirements

- The conclusion answers "with a fixed task and configuration, do repeated outputs agree in semantics, structure, and key facts", not "are they byte-identical".
- Key-fact drift must block the conclusion and cannot be covered by an average or by randomness.
- Repeat count, configuration fingerprints, rubric, and difference classes are reproducible.
- A third party can recompute the conclusion from run → key facts → structure → differences.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare key facts, structure and meaning under fixed tasks and configuration; one output cannot establish stability.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
