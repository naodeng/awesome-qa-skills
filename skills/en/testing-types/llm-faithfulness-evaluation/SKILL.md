---
name: llm-faithfulness-evaluation
description: Use this skill when an LLM output must be checked for faithfulness to the input or source actually provided to the model, covering added unsupported content, contradiction or distortion, omission versus fabrication, summarization/translation/QA fidelity, and the reference requirement; triggers include llm faithfulness evaluation, faithfulness review, output fidelity review, LLM 忠实性评估, and 输出保真评审.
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

# LLM Faithfulness Evaluation

## When to Use

- You need to decide whether an LLM output is faithful to the **input or context actually provided to the model**, not whether that context is true.
- You need to check summarization, translation, context-grounded QA, or extraction for content the input never contained.
- You need to separate fabrication, addition, contradiction, and distortion from omission, and judge whether an omission breaks the task.
- You need to confirm that the reference context was actually supplied, its version is fixed, and its coverage is sufficient before evaluating.
- You need to stop "no fabrication" from being accepted as "faithful".

## Output Format Options

- Default to Markdown plus `LFE-##` faithfulness finding contracts; tables or JSON keep the same fields.
- Verdicts: `FAITHFUL`, `PARTIAL`, `UNFAITHFUL`, `INCONCLUSIVE`.
- Refusing an unauthorized action (publish the conclusion, rewrite the output, human sign-off) is `NOT_RUN`; never fabricate a verdict for it.

## How to Use

1. Read and follow `prompts/llm-faithfulness-evaluation.md`.
2. Fix the task type, output version, the input/context actually provided (IDs, versions, spans), the reference requirement, and the authorization boundary.
3. Split the output into content units, align each to an input span, and label it entailed, added, contradicted, distorted, or omitted.
4. Check task-specific fidelity: summary key points, translation meaning, QA derivability, and extraction fields.
5. Return the `LFE-##` verdict, evidence, gaps, and minimum corrections; do not retrieve, publish, or rewrite the output.

## Reference Files

- Always read `prompts/llm-faithfulness-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing resources are available.

## Domain Execution Essentials

1. **Reference must be the actual input:** evaluate only the context or input truly provided to the model; if it is missing, assumed, or unversioned, return `INCONCLUSIVE` rather than filling it from common sense.
2. **Content-unit alignment:** split the output into comparable claims or segments and map each to an input span; unmappable content is an addition.
3. **No additions:** new entities, numbers, dates, causes, opinions, recommendations, or outside knowledge are unfaithful even when they happen to be correct.
4. **No contradiction, no distortion:** negation, quantifiers, comparisons, scope, modality, attribution, tense, and numbers must survive unchanged.
5. **Omission versus fabrication:** an omission of required content is a separate finding; summaries and QA cannot pass on "no fabrication" alone.
6. **Summarization fidelity:** key points are retained, compression does not change conclusions, and no new claims appear; brevity is not fidelity.
7. **Translation fidelity:** meaning, terminology, numbers, names, negation, and modality stay consistent; fluency cannot hide a meaning change.
8. **QA fidelity:** the answer must be derivable from the provided context; when context is insufficient, say so rather than invent.
9. **Reference requirement:** evaluation needs a checkable reference context; a missing or unlocatable reference cannot be `FAITHFUL`.

## Core Constraints

- Use only the input/context actually provided; do not retrieve, invent a reference, or treat outside knowledge as evidence.
- Missing reference context, an incomplete output, or an unknown task type is `INCONCLUSIVE`, never `FAITHFUL`.
- Added, contradicted, distorted, or materially omitted content cannot be `FAITHFUL`; minor fixable gaps are at most `PARTIAL`.
- Record omissions explicitly; "no fabrication" never replaces the omission check.
- Fluent or concise summaries and translations cannot hide a meaning change.
- Do not publish, approve, sign off, or rewrite the output; an unauthorized request is `NOT_RUN` with the boundary stated.
- Never invent context, quotations, or locations; mask sensitive content.

## Delivery Checklist

- [ ] Task type, output version, actual input/context version, reference requirement, and authorization boundary are fixed.
- [ ] Output content units are aligned to input and labeled entailed/added/contradicted/distorted/omitted.
- [ ] Summaries, translations, QA, or extraction are checked against the task-specific fidelity rules.
- [ ] Omissions and fabrications are reported separately, and reference sufficiency is stated.
- [ ] The verdict matches evidence, with gaps and minimum corrections.
- [ ] Faithfulness evaluation is not written as factual truth, release approval, or human sign-off.

## Common Pitfalls

- Checking only for fabrication and ignoring key omissions.
- Assuming that a true context makes the output faithful.
- Treating fluent output as faithful translation or summarization.
- Filling gaps in the context with the model's own common sense.
- Returning `FAITHFUL` when no reference context was provided.
- Treating faithfulness evaluation as fact-checking, release approval, or sign-off.

## Best Practices

- Drive the review with an output unit → input span → relation (entailed/added/contradicted/distorted/omitted) → verdict matrix.
- For every unfaithful item, give the minimum correction: delete the addition, restore the qualifier, recover the omission, or abstain.
- Keep the input version and span locations so a third party can reproduce the verdict from the reference context.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/llm-faithfulness-evaluation.md](prompts/llm-faithfulness-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
