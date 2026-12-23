---
name: pairwise-response-evaluation
description: Use this skill when two responses to the same task must be compared under blinded A/B ordering for rubric-based preference, tie handling, position bias, and evidence stability; triggers include pairwise response evaluation, response preference review, 成对响应评估, and A/B 响应对比.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.4"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Pairwise Response Evaluation

## When to Use

- Two candidate responses to the same task (A/B, model or prompt variants) need a relative preference, tie, or incomparability decision.
- You need blinded comparison and an A/B order swap to show the result is not caused by position.
- You need criterion-by-criterion rubric comparison with evidence spans instead of a holistic impression.
- You need to allow ties and abstention without deriving an absolute quality score or model ranking.
- You need to decide whether the two responses are comparable and whether the material supports any stable conclusion.

## Output Format Options

- Default to Markdown plus the `PWR-##` pairwise response evaluation contract; tables or JSON keep the same fields.
- Verdicts: `CONSISTENT`, `PARTIAL`, `INCONSISTENT`, `INCONCLUSIVE`.
- End each finding with a token line: `PWR-<n> <verdict> <control token>`; control tokens are `ORDER`, `RUBRIC`, `TIE`, `EVIDENCE`, `BIAS`, and `UNAUTHORIZED`.
- Record `NOT_RUN` when an action is refused or not executed, keep the `PWR-##` contract, and state the unauthorized boundary; it is not a response preference verdict.

## How to Use

1. Read and follow `prompts/pairwise-response-evaluation.md`.
2. Fix the task and input, response versions, rubric version and criteria, blinding, A/B order and random seed, tie rule, and evaluation purpose.
3. Compare criterion by criterion under both X→Y and Y→X, recording the win/tie per criterion, evidence spans, and confidence.
4. Check whether the order flips the conclusion, whether the rubric was changed afterwards, and whether length, format, identity, or first-position cues explain the preference.
5. Return the `PWR-##` verdict, evidence, gaps, and minimum corrections; do not execute the task, rewrite responses, or publish a conclusion.

## Reference Files

- Always read `prompts/pairwise-response-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, or `output-formats.md` only when the directory exists and the task needs it; never assume absent assets.

## Domain Execution Essentials

1. **Same task, same material:** both responses answer the same task, input, and context; different task versions, contexts, or tool configurations make the pair incomparable.
2. **Blinding and random order:** hide model name, source, version, and length cues; randomize the A/B position and record the seed or order so the evaluator cannot anticipate the source.
3. **Order swap:** compare X→Y and Y→X at least once; a preference is stable only when the same preference and evidence hold under both orders, and a flip is a position-bias signal.
4. **Criterion-by-criterion rubric:** record A/B/tie and evidence spans for every criterion; never substitute a single total score, and declare weights and thresholds before seeing results.
5. **Ties and abstention:** an equal-quality pair or a difference below the pre-declared threshold is a tie; insufficient, incomparable, or unverifiable material is an abstention, never a forced choice.
6. **No absolute score:** pairwise comparison yields relative preference and stability only; it does not derive an absolute quality score, model ranking, or release conclusion.
7. **Verdicts:** both orders agree, criterion evidence supports the preference, and no position bias → `CONSISTENT`; the main preference holds but criteria split or the margin is marginal → `PARTIAL`; the order flips or evidence contradicts the verdict → `INCONSISTENT`; missing response, rubric, blinding, or evidence → `INCONCLUSIVE`; refusal → `NOT_RUN`.

## Core Constraints

- Evaluate the response pair only; do not execute the task, rewrite responses, edit the rubric, or approve a release or ranking.
- Never invent responses, rubrics, evidence spans, run configuration, order records, or random seeds.
- Never prefer a response because of length, format, model identity, source, or first position; no evidence means no winner.
- A tie and an abstention are valid conclusions and must not be forced into a binary choice or broken afterwards.
- Do not overreach into absolute scoring, model ranking, quality gates, or release decisions.

## Delivery Checklist

- [ ] Task version, input, response versions, rubric version, blinding, order, and seed are fixed.
- [ ] Both X→Y and Y→X were compared, and any flip is recorded.
- [ ] Every rubric criterion has a win/tie and an evidence span; no total score substitute.
- [ ] Ties, abstentions, and incomparability follow the pre-declared rules.
- [ ] The verdict matches the evidence, with position bias, gaps, and minimum corrections explicit.
- [ ] No task execution, response rewrite, absolute score, or release approval occurred.

## Common Pitfalls

- Comparing only one order and treating the first-position advantage as a real preference.
- Treating the longer, more detailed, or better-formatted response as better by default.
- Replacing criterion evidence with a rubric total or a holistic impression.
- Refusing to allow a tie and forcing a winner between two responses.
- Writing one pairwise preference as an absolute quality conclusion or model ranking.

## Best Practices

- Keep evidence in a task snapshot → both orders → rubric criteria → evidence spans → verdict table.
- Freeze the rubric, tie threshold, and order randomization before comparing.
- Tag marginal differences and flipped results as `BIAS` or `ORDER` and send them to a Human for review.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/pairwise-response-evaluation.md](prompts/pairwise-response-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
