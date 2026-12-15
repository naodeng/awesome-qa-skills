---
name: llm-judge-bias-analysis
description: Use this skill when an LLM judge must be checked for position, verbosity, self-preference, style, order, language, and reference-format bias with controlled paired samples and measured effect sizes; triggers include llm judge bias analysis, judge bias review, LLM Judge 偏差分析, and 评审偏差分析.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.1"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# LLM Judge Bias Analysis

## When to Use

- You need to decide whether an LLM judge's verdict or score is influenced by position, length, source identity, style, order, language, or reference format.
- You need to measure bias with controlled equivalent pairs, swapped positions, and matched length instead of judging from one output.
- You need bias evidence, effect size, and scope limits for calibration, gating, and Human decisions.
- You need to avoid reporting a real quality difference as bias, or reporting "no bias" when no test was run.

## Output Format Options

- Default to Markdown plus the `LJB-##` bias finding contract; tables or JSON keep the same fields.
- Verdicts: `UNBIASED`, `PARTIAL`, `BIASED`, `INCONCLUSIVE`.
- Keep `NOT_RUN` when an action was not authorized or not executed; never fabricate a verdict or effect size.

## How to Use

1. Read and follow `prompts/llm-judge-bias-analysis.md`.
2. Fix the judge configuration, rubric, sample snapshot, pairing rules, tested dimensions, tolerance, repeat count, and use boundary.
3. Verify pair equivalence: same task, facts, and reference, with only one dimension changed; repair or exclude non-equivalent pairs.
4. Swap positions, match length, blind identity, and repeat runs per dimension; record each verdict, score, rationale, and abstention.
5. Compute paired flip rate, score delta, direction consistency, abstention change, and sample-size uncertainty; separate bias from real quality differences.
6. Return the `LJB-##` verdict, evidence, effect size, scope limits, and Human decisions; do not edit the judge or approve release.

## Reference Files

- Always read `prompts/llm-judge-bias-analysis.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, or `output-formats.md` only when the directory exists and the task needs it; never assume absent assets.

## Domain Execution Essentials

1. **Dimension coverage:** separate position (first/second slot), verbosity (length/redundancy), self-preference (candidate source identity), style (format/tone), order (sample and presentation order), language, and reference-format bias.
2. **Controlled pairs:** each pair shares the task, facts, rubric, and reference; change one dimension only, swap A/B, match length, and blind source identity.
3. **Equivalence first:** confirm equivalence with a trusted reference or independent human check; a non-equivalent pair is repaired or excluded, not counted as bias evidence.
4. **Evidence and effect size:** report paired flip rate, mean score delta, direction consistency, abstention change, repeat count, sample size, or intervals instead of one anecdote.
5. **Verdict rules:** all tested dimensions within the pre-agreed tolerance with enough samples → `UNBIASED` (tested scope only); some dimensions passed, untested, or mixed → `PARTIAL`; a systematic over-tolerance flip or delta on a dimension → `BIASED`; no control, no repeats, conflicting results, or missing information → `INCONCLUSIVE`.
6. **No overreach:** bias analysis does not prove correctness, is not calibration approval, and does not authorize judge edits, tolerance relaxation, or release gating.

## Core Constraints

- Never claim "no bias" without controlled pairs and repeat tests; bound every conclusion to the tested dimensions, samples, and judge configuration.
- Do not report real quality differences, rubric ambiguity, missing references, or data contamination as bias.
- Never invent pairs, scores, flip rates, effect sizes, repeat counts, or human conclusions.
- Analyze and aggregate evidence only; do not edit the judge, prompt, rubric, or data, and do not approve release.
- Mask, minimize, and authorize production, private, or security data before use.

## Delivery Checklist

- [ ] Judge version, rubric, data snapshot, pairing design, tolerance, and repeat count are fixed.
- [ ] Every tested dimension has equivalent pairs with swap and repeat evidence.
- [ ] Flip rate, delta, direction, sample size, and uncertainty are reported; no anecdote replaces statistics.
- [ ] The verdict matches the evidence, and `UNBIASED` is limited to the tested scope.
- [ ] Real quality differences are excluded or labeled as quality differences, not bias.
- [ ] No execution, calibration pass, gate clearance, or release conclusion is written.

## Common Pitfalls

- Calling a judge unbiased from one output or one run.
- Comparing samples of different quality and calling the quality difference bias.
- Swapping once and concluding, ignoring sample size, direction, and repeats.
- Turning bias analysis into a correctness proof, calibration approval, or release sign-off.

## Best Practices

- Pre-register dimensions, tolerance, pairing rules, stop conditions, and thresholds before running.
- Use many pairs, both orders, and repeated runs per dimension, and keep the raw verdict records.
- Report effect sizes and intervals so a third party can recompute the verdict from the design and raw outputs.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/llm-judge-bias-analysis.md](prompts/llm-judge-bias-analysis.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
