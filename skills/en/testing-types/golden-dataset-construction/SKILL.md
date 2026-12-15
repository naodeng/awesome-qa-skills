---
name: golden-dataset-construction
description: Use this skill when a golden dataset must be built from candidate samples with an authoritative basis and labeling rules, through double independent labeling, adjudication, and frozen answers with provenance; triggers include golden dataset construction, golden dataset review, 黄金数据集构建, and 黄金集冻结.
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

# Golden Dataset Construction

## When to Use

- Candidate samples (QA pairs, tasks, trajectories, judgment samples) must become a reusable golden dataset.
- You must decide which labels can be frozen as truth, which need adjudication, and which must be excluded.
- You need to separate "several people or models agree" from "an authoritative basis exists".
- Evaluation, regression, or benchmarking needs frozen answers with provenance and versions.

## Output Format Options

- Default to Markdown plus `GDC-##` construction contracts; tables or JSON keep the same fields and verdicts.
- Verdicts: `FROZEN`, `PARTIAL`, `DISPUTED`, `INCONCLUSIVE`.

## How to Use

1. Read and follow `prompts/golden-dataset-construction.md`.
2. Fix candidate samples, authoritative basis, labeling rules, labeler identity, and freeze version.
3. Check double independent labeling, agreement, adjudication, frozen answers, and sources.
4. Return the `GDC-##` verdict, evidence, exclusions, and minimum corrections; never write unadjudicated or unsupported answers.
5. Only build and freeze the dataset; do not replace evaluation design, metric computation, or release approval.

## Reference Files

- Always read `prompts/golden-dataset-construction.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Authoritative basis first:** every frozen answer cites a traceable source (policy document version, section, ticket, specification); an answer without a traceable source cannot be frozen.
2. **Double independent labeling:** two labelers label without seeing each other's work, recording labeler ID, time, and rule version; one person labeling twice or mutually visible labeling is not independent.
3. **Adjudicate before entry:** conflicts are adjudicated with adjudicator, rationale, and basis; unadjudicated conflicts never enter the golden set.
4. **Frozen snapshots:** record dataset and sample version, answer, source, freeze time, and freezer; any change needs a new version and fresh adjudication.
5. **Model consensus is not truth:** agreement across models is a candidate signal only; it never replaces human labeling and authoritative basis.
6. **Auditable exclusions:** `DISPUTED`, basis-missing, and unauthorized samples need a written exclusion reason; never drop them silently.

## Core Constraints

- Never treat model consensus, majority vote, or labeler confidence as truth.
- Never invent samples, labelers, sources, authorization, or adjudication outcomes.
- Unadjudicated conflicts, missing basis, and unauthorized sources cannot be `FROZEN`.
- For privacy, licensing, or compliance samples, minimize and mask data.

## Delivery Checklist

- [ ] Candidate samples, authoritative basis, labeling rules, labelers, and version are fixed.
- [ ] Double independent labeling and agreement are checked; conflicts are adjudicated or marked `DISPUTED`.
- [ ] Every frozen answer has a traceable source and a freeze record.
- [ ] Exclusions, gaps, and minimum corrections are explicit and match the verdict.
- [ ] Model consensus, majority vote, or plausibility is not written as truth.

## Common Pitfalls

- Treating agreement across model outputs as a gold label.
- Freezing after a single labeling pass.
- Letting conflicted samples in "to adjudicate later".
- Editing a frozen answer in place without a new version or provenance.

## Best Practices

- Drive construction with sample → double label → agreement → adjudication → source → freeze.
- Name an adjudicator and a deadline for each conflict class.
- Store an immutable snapshot with source citations and add new versions instead of editing.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/golden-dataset-construction.md](prompts/golden-dataset-construction.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
