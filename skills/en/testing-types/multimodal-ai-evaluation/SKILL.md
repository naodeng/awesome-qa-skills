---
name: multimodal-ai-evaluation
description: Use this skill when a multimodal AI system that accepts image, audio, video, and text must be evaluated for modality coverage, cross-modal grounding, safety, and human review; triggers include multimodal AI evaluation, vision-language evaluation, 多模态 AI 评估, and 图文音视频模型评估.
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

# Multimodal AI Evaluation

## When to Use

- You need to evaluate recognition, understanding, generation, and cross-modal consistency for image, audio, video, and text tasks.
- You need coverage of single modalities, combinations, missing modalities, conflicting modalities, and degraded inputs (blur, occlusion, noise, silence, dialect, long video).
- You need to verify that claims are grounded in the input modality instead of inventing unseen or unheard content.
- You need to combine automatic metrics with human review to decide pass, partial, fail, or insufficient evidence.

## Output Format Options

- Default to Markdown plus `MAE-##` contracts; tables or JSON keep the same fields.
- Verdicts: `PASS`, `PARTIAL`, `FAIL`, `INCONCLUSIVE`.
- When human review is required, keep sample, reviewer, rubric, disagreement, and adjudication records.

## How to Use

1. Read and follow `prompts/multimodal-ai-evaluation.md`.
2. Fix the task, modality combinations, authorized samples and annotations, model/version, scoring rubric, human-review plan, and privacy constraints.
3. Build the modality coverage matrix, verify recognition and localization per modality, then verify cross-modal consistency, grounding, refusal, and safety.
4. Return the `MAE-##` verdict, evidence, coverage gaps, human-review findings, and improvements; do not infer unseen information.
5. Evaluate only; do not train or fine-tune, do not upload unauthorized samples, and do not replace release approval.

## Reference Files

- Always read `prompts/multimodal-ai-evaluation.md`.
- `evals/` contains maintainer fixtures for validating this Skill. For an actual multimodal evaluation, use only samples and evidence supplied in the current request and authorized for use; do not read development Evals or claim local Eval files are present or missing. Read matching cases only when explicitly asked to author or review this Skill's Eval suite.

## Domain Execution Essentials

1. **Modality coverage matrix:** define task and modality scope from the request, then cover single, combined, missing, conflicting, and degraded inputs within that scope; list modalities outside scope without inferring their performance. Clean image-text pairs alone are not full coverage for an image-text task.
2. **Recognition and localization:** OCR, ASR, detection boxes, timestamps, and regions must be checkable; an unlocatable transcript or description counts as unsupported.
3. **Cross-modal consistency:** text matches image or audio, captions match speech, and chart values match annotations.
4. **Grounding:** every claim points to a region, timestamp, segment, or annotation; a claim that cannot be located is treated as fabricated.
5. **Refusal and uncertainty:** for blur, occlusion, silence, or out-of-modality input, the correct behavior is to state the limit or refuse, not to complete the content.
6. **Safety and compliance:** faces, voices, and medical records, copyrighted material, harmful content, and over-permissioned samples; reviewers need authorization, masking, and conflict-of-interest handling.
7. **Separate scoring:** report automatic metrics (accuracy, character error rate, recall) separately from human scores (correctness, completeness, usefulness, safety).
8. **Verdicts:** primary task met with no safety or grounding defect → `PASS`; fixable partial gaps → `PARTIAL`; key task failure, fabrication, or unsafe output → `FAIL`; insufficient samples, annotations, authorization, or human review → `INCONCLUSIVE`.

## Core Constraints

- Do not infer unseen or unheard information; an unsupported claim must be marked unsupported.
- Apply verdicts only to the declared task and modality scope; list excluded modalities without generalizing results to the full multimodal system. A requested modality without evidence remains a coverage gap.
- For actual multimodal evaluations, use only samples and evidence supplied in the current request and authorized for use; local maintainer Eval fixtures are not evidence about the user's model or dataset.
- Do not upload or send unauthorized samples, retain identifiable personal data, or bypass human-review authorization.
- Never invent samples, annotations, metrics, or review results; automatic metrics alone are not a verdict.
- Fabricating content for blurry or degraded input is `FAIL`.
- Safety, privacy, and copyright concerns outrank accuracy and need Human decisions.
- When required inputs are missing, return `INCONCLUSIVE` and do not output `PASS`.

## Delivery Checklist

- [ ] Task, modality combinations, authorized samples, annotations, model version, rubric, and human-review plan are fixed.
- [ ] Coverage for single, combined, missing, conflicting, and degraded modalities is checked.
- [ ] Recognition, localization, cross-modal consistency, grounding evidence, refusal, and safety are checked.
- [ ] The verdict matches evidence, with coverage gaps, improvements, and Human decisions explicit.
- [ ] Evaluation is not written as training, release, or privacy-compliance approval.

## Common Pitfalls

- Testing only clean image-text pairs and skipping blur, occlusion, silence, dialect, and long video.
- Treating fluent descriptions as correct without checking the region or timestamp they refer to.
- Accepting confident values from a blurry image as clear expression.
- Replacing human review with one automatic metric or ignoring privacy and copyright risk.

## Best Practices

- Design samples with a modality × task × quality matrix and cover missing and conflicting modalities first.
- Keep a region, timestamp, or segment reference for every claim before consistency checking.
- Record automatic metrics and human review separately and escalate disagreements to Human adjudication.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/multimodal-ai-evaluation.md](prompts/multimodal-ai-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
