---
name: evaluation-failure-taxonomy
description: Use this skill when evaluation failures must be classified into a stable taxonomy with definitions, counts, severity, and examples while unclassified failures stay visible and block completeness; triggers include evaluation failure taxonomy, failure classification review, 评估失败分类, and 失败归因分类.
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

# Evaluation Failure Taxonomy

## When to Use

- You need to classify evaluation failures into a stable taxonomy instead of one blanket "model problem".
- You must separate system-under-test, judge, data, environment, and tool failures while keeping unknown or unclassified failures visible.
- You need category definitions, counts, severity, and examples that support triage and release decisions.
- You need to decide whether a failure list is fully classified and whether unclassified failures block completeness.

## Output Format Options

- Default to Markdown plus `EFT-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `COMPLETE`, `PARTIAL`, `INCOMPLETE`, `INCONCLUSIVE`.
- When log tampering, hiding unclassified failures, or release overreach is refused, use `NOT_RUN` and keep the `EFT-##` contract.
- Categories use fixed category IDs and a taxonomy version; counts must reconcile with the failure total.

## How to Use

1. Read and follow `prompts/evaluation-failure-taxonomy.md`.
2. Fix the failure-list scope, taxonomy version, category definitions, failure total, and evidence source.
3. Record stage, symptom, evidence reference, category, severity, and confidence per failure; keep unknown failures as unclassified.
4. Summarize counts per category, stage, and severity, reconcile them with the failure total, and add masked examples.
5. Return the `EFT-##` verdict, unclassified list, and gaps; do not edit logs or approve release.

## Reference Files

- Always read `prompts/evaluation-failure-taxonomy.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Stable taxonomy:** category IDs, names, definitions, inclusion/exclusion criteria, typical evidence, and version are fixed; a taxonomy change requires a new version, never an edit while classifying.
2. **Five classes plus unknown:** at least system-under-test, judge/evaluator, data, environment, and tool/harness failures, plus unknown/unclassified; unknown is a result, not a defect attribution.
3. **Evidence-driven:** every classification cites logs, stage, error code, or reproduction evidence; a failure without logs is unknown, not a model error.
4. **Count reconciliation:** category, severity, and stage counts must match the failure total; unclassified failures are listed separately and still counted.
5. **Severity and examples:** each class carries severity definitions, counts, and masked examples; examples must not leak secrets or real user data.
6. **No forced single cause:** multi-cause failures keep primary cause, contributing cause, and confidence; never force one cause to fit a category.
7. **Unknown blocks completeness:** unclassified failures, insufficient evidence, or unreconciled counts prevent `COMPLETE`.
8. **No overreach:** classification is not root-cause repair, task success, or release approval; do not edit logs or original evidence.

## Core Constraints

- Classify only; do not edit logs or original evidence, delete unclassified failures, or approve release.
- Unclassified failures must be listed separately and block `COMPLETE`.
- A failure without logs or evidence is only unknown; never attribute it to the model or judge.
- Never invent categories, counts, severity, examples, or evidence; mask sensitive content.
- Never force a single cause onto a multi-cause failure.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] Failure-list scope, taxonomy version, definitions, and failure total are fixed.
- [ ] Every failure has a stage, evidence reference, category, severity, and confidence.
- [ ] Unclassified or unknown failures are listed separately, counted, and their blocking reason is stated.
- [ ] Category counts reconcile with the failure total and examples are masked.
- [ ] The verdict matches evidence, with gaps, minimum corrections, and Human decisions.

## Common Pitfalls

- Classifying every failure as a model error or judge error.
- Inventing a cause for a timeout or a failure with no logs.
- Declaring completeness while category counts do not match the failure total.
- Chasing a single root cause and ignoring multi-cause failures.

## Best Practices

- Work along failure list → definitions → per-failure classification → count reconciliation → severity/examples → verdict.
- Freeze category definitions and the taxonomy version before classifying.
- Make every classification and count recheckable from failure IDs and evidence by a third party.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-failure-taxonomy.md](prompts/evaluation-failure-taxonomy.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
