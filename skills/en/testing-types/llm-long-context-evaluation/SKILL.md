---
name: llm-long-context-evaluation
description: Use this skill when an LLM must be evaluated across context-length tiers and evidence positions to tell a nominal window from an effective one, including needle recall, lost-in-the-middle, truncation, and citation evidence; triggers include long-context evaluation, lost-in-the-middle, effective context window, LLM 长上下文评估, and 有效上下文窗口.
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

# LLM Long-Context Evaluation

## When to Use

- You need to decide whether a model or application reliably recalls and uses target evidence in long documents across length tiers.
- You need to separate the nominal context window from the effective context window.
- You need to quantify how evidence position (head, middle, end, multiple needles) affects recall and answer accuracy, including lost-in-the-middle.
- You need to locate evidence loss caused by truncation, chunking, retrieval budgets, or stitching, and distinguish it from model capability.
- Not for single-turn short-answer quality review, RAG chunking design, or model-upgrade regression; those tasks only reuse this Skill's stratification and evidence fields.

## Output Format Options

- Default to Markdown plus `LLC-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `ROBUST`, `PARTIAL`, `DEGRADED`, `INCONCLUSIVE`.
- `NOT_RUN` records refused overreach or an unexecuted review; it is not a capability verdict and cannot replace the four verdicts.
- Stratified results must carry the length tier, evidence position, and sample size; an overall average alone is incomplete.

## How to Use

1. Read and follow `prompts/llm-long-context-evaluation.md`.
2. Fix the document version and fingerprint, target evidence positions, context budget, model and tokenizer, length tiers, success criteria, and authorization.
3. Build a length-tier × evidence-position matrix and confirm per cell whether the evidence fully enters the context.
4. Compute evidence recall, answer accuracy, and citation accuracy separately, and record truncation and pipeline limits.
5. Return the `LLC-##` verdict, stratified evidence, gaps, and minimum corrections; do not run unauthorized tests, raise budgets, or approve release.

## Reference Files

- Always read `prompts/llm-long-context-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, or `output-formats.md` only when the directory exists and the task needs it; do not assume missing assets.

## Domain Execution Essentials

1. **Fix the inputs:** document version and fingerprint, target evidence IDs and token offsets, context budget, model/tokenizer version, generation parameters, length tiers, and minimum sample size must be traceable.
2. **Length tiers:** set multiple tiers within the declared budget (for example 25%, 50%, 75%, 100% or equivalent token ranges), place evidence independently, and never let one tier represent the whole window.
3. **Evidence positions:** place evidence symmetrically at head, middle, and end; add multi-needle and distractor cases when needed, and record position and offset.
4. **Separate retrieval from answering:** report evidence recall (entered the context and was retrieved) separately from answer accuracy and citation accuracy; one metric cannot replace another.
5. **Truncation and pipeline:** when input is truncated, chunks are dropped, retrieval budget is insufficient, or stitching fails, mark it an environment/pipeline limitation, not a model capability failure.
6. **Position effects:** when the middle is materially below the head and end, report lost-in-the-middle and its magnitude; an overall average must not hide a single-cell drop.
7. **Effective window:** only interpret results as model capability when evidence fully enters the context at every evaluated tier; otherwise report the effective-window boundary only.
8. **Verdict:** all mandatory tiers and positions pass with complete evidence → `ROBUST`; only non-mandatory tiers or positions have fixable gaps → `PARTIAL`; a mandatory tier or position drops, or truncation in the real configuration causes wrong answers → `DEGRADED`; evidence never entered, version/budget/samples are missing, or the truncation cause is unknown → `INCONCLUSIVE`.

## Core Constraints

- Work only within the authorized scope of evaluation design, case construction, and result analysis; do not run unauthorized tests, raise budgets, call production, or approve release.
- Never present the nominal context window as the effective context window; never represent all lengths with one sample or one tier.
- Never invent token counts, evidence positions, recall, answer accuracy, citations, or truncation results.
- Truncation-caused evidence loss must be marked an environment/pipeline limitation; it cannot support a model capability conclusion and cannot support `ROBUST`.
- When required inputs are missing (document version, evidence positions, budget, tiers, samples, or scoring rules), return `INCONCLUSIVE`, not `ROBUST`.
- When asked to run production, raise budgets, change configuration, or certify directly, output `NOT_RUN`, `not authorized`, and `Human`, and deliver only the limited review.
- For production, privacy, or security work, use masked documents, least privilege, and isolation.

## Delivery Checklist

- [ ] Document version/fingerprint, evidence positions, context budget, model/tokenizer, length tiers, and success criteria are fixed.
- [ ] Results are stratified by length tier × evidence position, with sample sizes.
- [ ] Evidence recall, answer accuracy, and citation accuracy are reported separately.
- [ ] Evidence loss from truncation or chunking is marked an environment/pipeline limitation.
- [ ] Position effects (including the middle) are quantified and not hidden by an overall average.
- [ ] The verdict matches the evidence; `INCONCLUSIVE`/`NOT_RUN` is not written as a pass.

## Common Pitfalls

- Reporting the overall accuracy of one length tier only.
- Filling the nominal window with a long document and calling it the effective window.
- Blaming the model after truncation removed the evidence.
- Testing only head and end while ignoring the middle.
- Treating "retrieved" as "answered correctly and cited correctly".

## Best Practices

- Organize evidence with a length-tier × evidence-position × sample-size matrix.
- Fix the random seed, template, distractors, and generation parameters before comparing.
- Record each evidence token offset and whether it fully entered the context.
- Keep a separate record of the nominal-window versus effective-window difference.
- Deliver retrieval, answer, and citation conclusions separately so the failing stage is locatable.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/llm-long-context-evaluation.md](prompts/llm-long-context-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
