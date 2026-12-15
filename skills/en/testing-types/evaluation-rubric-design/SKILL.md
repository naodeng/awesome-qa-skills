---
name: evaluation-rubric-design
description: Use this skill when an evaluation rubric must be designed for a task from its goal, failure modes, and scoring examples, with mutually exclusive levels, observable anchors, hard fails, abstention, and calibrated weighting; triggers include evaluation rubric design, rubric calibration review, 评估量规设计, and 评估量规校准.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Evaluation Rubric Design

## When to Use

- A reproducible scoring rubric is needed for LLM or agent output, RAG answers, or human review.
- "Good or bad" must become mutually exclusive levels, observable anchors, hard fails, and abstention.
- Scoring traps such as "fluent but factually wrong" and "short but correct" must be handled explicitly.
- Evaluation, labeling, or gating needs a calibratable and reviewable standard.

## Output Format Options

- Default to Markdown plus `EVR-##` rubric contracts; tables or JSON keep the same fields and verdicts.
- Verdicts: `CALIBRATED`, `PARTIAL`, `AMBIGUOUS`, `INCONCLUSIVE`.

## How to Use

1. Read and follow `prompts/evaluation-rubric-design.md`.
2. Fix the task goal, output type, failure modes, scoring examples, and usage context.
3. Check dimensions, level exclusivity, observable anchors, hard fails, abstention, and weighting.
4. Return the `EVR-##` verdict, evidence, gaps, and minimum corrections; never approve uncalibrated weights.
5. Only design and assess the rubric; do not replace scoring execution, metric aggregation, or release approval.

## Reference Files

- Always read `prompts/evaluation-rubric-design.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Exclusive levels:** the levels of one dimension are mutually exclusive and decidable; one answer cannot land in two levels, and overlap is `AMBIGUOUS`.
2. **Observable anchors:** anchors describe observable output facts (citation present, uncertainty stated, command executable), never subjective words like "good" or "professional".
3. **Hard fails:** state which violations fail regardless of other dimensions (fabricated citation, contradiction of an authoritative source, overreach, privacy leak); hard fails outrank weighted totals.
4. **Fact dimension stands alone:** fluency, completeness, and tone never offset factual errors; a factually wrong answer fails the fact dimension.
5. **Short correct answers pass:** score anchors only and never credit length or padding, so a concise correct answer can earn full marks on that dimension.
6. **Abstention and weights:** define abstention when evidence is insufficient (abstention is not a pass); never use uncalibrated uniform weights.
7. **Calibrate with examples:** scoring examples cover every level and every hard fail, including the "fluent but wrong" and "short but correct" traps.

## Core Constraints

- No uncalibrated uniform weights; report per dimension or rely on hard fails when uncalibrated.
- Never treat fluency, length, or confident tone as correctness.
- Never invent failure modes, scoring examples, calibration evidence, or review outcomes.
- Overlapping levels, missing observable anchors, missing hard fails, or missing abstention cannot be `CALIBRATED`.

## Delivery Checklist

- [ ] Task goal, output type, failure modes, scoring examples, and context are fixed.
- [ ] Dimensions and levels are mutually exclusive, and every level has observable anchors.
- [ ] Hard fails, abstention, and the weighting stance are explicit.
- [ ] Examples cover fluent-but-wrong, short-but-correct, and hard fails.
- [ ] The verdict matches evidence, with gaps and minimum corrections.

## Common Pitfalls

- Using excellent/good/fair/poor levels with no observable anchors.
- Letting a fluent but factually wrong answer score high.
- Penalizing an answer only because it is short.
- Averaging dimensions with equal weights that were never calibrated.

## Best Practices

- Start from failure modes, then dimensions, then exclusive levels and anchors.
- Write the observable condition for each level and attach one example per level.
- Decide hard fails before totals, and abstention before guessing.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-rubric-design.md](prompts/evaluation-rubric-design.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
