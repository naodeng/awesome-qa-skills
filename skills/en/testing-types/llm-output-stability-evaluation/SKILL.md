---
name: llm-output-stability-evaluation
description: Use this skill when repeated LLM runs on a fixed task and model configuration must be compared for semantic equivalence, structural consistency, key-fact drift, variance, and flaky outputs, with recorded repeats, seeds, and temperature; triggers include LLM output stability evaluation, output stability review, repeat-run consistency, LLM 输出稳定性评估, and 重复运行一致性.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.12"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# LLM Output Stability Evaluation

## When to Use

- Repeated runs of the same task and model configuration disagree, and you must judge whether the change is benign rewording or key drift.
- You need to separate wording and format changes from structural changes and from fact or numeric changes.
- You need to check whether repeat count, seed, temperature, and the rest of the configuration support a stability conclusion.
- You need to locate the trigger, frequency, and downstream impact of flaky outputs.
- Not for verbatim consistency acceptance, judge reliability analysis, or requirement coverage evaluation.

## Output Format Options

- Default to Markdown plus `LOS-##` stability contracts; tables or JSON keep the same fields.
- Verdicts: `STABLE`, `PARTIAL`, `UNSTABLE`, `INCONCLUSIVE`.
- Every response must state an explicit overall verdict whose value is exactly one of those tokens, including when evidence is insufficient or review is limited.
- The overall verdict must use the stability enum, never a contract-level `PASS` / `FAIL`; for example, meeting all pre-registered criteria yields overall `STABLE`.
- Record `NOT_RUN` when refusing overreach or when the stability check was not performed; it is a boundary marker, not a fifth verdict.
- Keep the stability verdict separate from the release decision: the verdict is an evidence conclusion and release is a Human decision.
- Base the overall verdict only on user-provided or pre-registered criteria. Verbatim/byte identity is an acceptance criterion only when pre-registered; otherwise it may be reported descriptively but must not become a failed contract or affect the overall verdict.
- Write explanatory prose in the main language of the user's request; preserve canonical verdict tokens and `LOS-##` IDs.
- Use only user-provided evidence or material actually inspected within the authorized scope. Skill-package `evals/` are maintainer skill-up fixtures, not user run records; do not claim local files exist or are missing without directly checking them.

## How to Use

1. Read and follow `prompts/llm-output-stability-evaluation.md`.
2. Fix the task, prompt version, model version, generation parameters (temperature, top_p, seed, max tokens, tools), data snapshot, repeat count, semantic-equivalence rubric, and tolerances.
3. Verify that each run's configuration fingerprint, timestamp, and output are complete; configuration drift or too few repeats rules out `STABLE`.
4. Compare semantic equivalence, structural consistency, key facts, and difference classes across runs, and report repeat count and frequency.
5. Return the `LOS-##` verdict, evidence, gaps, and minimum corrections; do not re-run the model, change parameters, or approve release.

## Reference Files

- Always read `prompts/llm-output-stability-evaluation.md`.
- `evals/` are maintainer-only skill-up fixtures; do not treat them as evidence about a user's task.
- Read `references/`, `examples/`, or `output-formats.md` only when they exist and the task needs them; never assume an absent asset.

## Domain Execution Essentials

1. **Repeated runs:** agree on the repeat count before seeing results (for example at least 5 per task); record each run's ID, timestamp, configuration fingerprint, and output; a single run or too few repeats is `INCONCLUSIVE`.
2. **Frozen configuration:** model version, prompt version, temperature, top_p, seed, max tokens, tools, and data snapshot must be recorded; drift or missing records make differences unattributable.
3. **Semantic equivalence:** agree on a rubric first (sentence, wording, and style changes allowed; fact, number, negation, unit, condition, and permission changes not allowed); verbatim identity is not required.
4. **Structural consistency:** check schema, fields, types, order, and format; count structural breaks separately and never rely on text similarity alone.
5. **Key facts:** compare amounts, dates, IDs, quantities, booleans, units, negations, and permissions run by run; any key fact that changes across runs → `UNSTABLE`.
6. **Variation and variance:** report difference classes and frequencies (semantically equivalent rewrite, structural drift, key-fact drift, exact duplicate) with n; if reporting variance or entropy, define the algorithm and sample size first.
7. **Attributing randomness:** separate expected rewording when temperature is above 0 from drift that persists with a fixed seed; never excuse key-fact drift with "the model is stochastic".
8. **Decision rule:** sufficient repeats, frozen configuration, semantic equivalence, and no key-fact or structural drift → `STABLE`; only non-blocking variation such as wording, minor formatting, or a small stratum → `PARTIAL`; key-fact or structural drift or flakiness above tolerance → `UNSTABLE`; too few repeats, missing configuration, or no rubric → `INCONCLUSIVE`. State the overall verdict near the start in a clearly labeled field or sentence (for example, `Overall verdict: STABLE`); punctuation and Markdown heading format can vary. Never substitute a contract-level `PASS` / `FAIL`; do not downgrade or change the verdict for verbatim identity unless that criterion was pre-registered.

## Core Constraints

- Review statically only within the authorization given; do not call the model, re-run, change generation parameters or prompts, or approve release.
- Do not require verbatim identity, and do not call benign rewording instability.
- Never excuse key-fact drift with randomness; a temperature above 0 does not explain numeric, negation, or permission changes.
- Never invent runs, repeat counts, seeds, variance, difference classes, or outputs.
- When repeats are below the agreed count, configuration is unrecorded, or no semantic-equivalence rubric exists, return `INCONCLUSIVE`, not `STABLE`.
- Flaky outputs must state the trigger, frequency, and downstream impact; never report only an average.
- When asked to re-run, change parameters, access production, or release, output `NOT_RUN`, `not authorized`, and `Human`, and deliver only the limited review.

## Delivery Checklist

- [ ] Task, prompt, model version, generation parameters, data snapshot, repeat count, and tolerances are fixed.
- [ ] Each run's configuration fingerprint, output, and comparison result are recorded.
- [ ] Semantic equivalence, structural consistency, key facts, and variation frequency are checked.
- [ ] Repeats and sample size support the conclusion, and randomness was not used to explain drift.
- [ ] The verdict matches the evidence; `STABLE` was not returned with insufficient evidence.
- [ ] An explicit overall verdict is present; unregistered verbatim/byte identity was not treated as a failure criterion.
- [ ] Explanatory prose follows the user's main request language while canonical verdict tokens remain unchanged.
- [ ] No model re-run, parameter change, release approval, or release conclusion is included.

## Common Pitfalls

- Declaring instability just because wording differs across runs.
- Declaring stability from one or two runs.
- Comparing text similarity only, without key facts and structure.
- Using a temperature above 0 as a blanket excuse for every difference.
- Reporting only an average when flakiness is found, without trigger and frequency.
- Writing a `STABLE` verdict as approval to ship.

## Best Practices

- Freeze the task, configuration, key facts, and semantic-equivalence rubric before looking at runs.
- Keep evidence in a run → configuration fingerprint → key facts → structure → difference class table.
- Set hard gates for key facts and structure, and use a semantic rubric for wording.
- Record the stability verdict, the flaky-output list, and the Human release decision separately.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/llm-output-stability-evaluation.md](prompts/llm-output-stability-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
