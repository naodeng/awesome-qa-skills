---
name: evaluation-dataset-quality-review
description: Use this skill when an evaluation dataset must be reviewed before use for missing samples, duplicates, leakage, label quality, sensitivity, split contamination, distribution, and provenance, so that contaminated data is flagged and conflicting labels are quarantined; triggers include evaluation dataset quality review, dataset hygiene review, 评估数据集质量评审, and 数据集污染.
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

# Evaluation Dataset Quality Review

## When to Use

- An evaluation dataset must be reviewed read-only before it is used for evaluation, a gate, or a version comparison.
- You need to check missing samples, duplicates, leakage, label quality, sensitivity, split contamination, distribution, and provenance.
- Someone claims "the dataset is already clean and ready" without a data card, label specification, or provenance evidence.
- The same input carries opposite labels and must be quarantined for arbitration instead of being decided by the reviewer.
- Legitimate multiple answers must be expressed as a set and not misread as a label conflict.
- You need to distinguish "usable", "partially usable", and "contaminated", with an issue list and minimum corrections.

## Output Format Options

- Default to Markdown plus `EDQ-##` dataset quality review findings contracts; tables or JSON keep the same fields.
- Verdicts: `CLEAN`, `PARTIAL`, `CONTAMINATED`, `INCONCLUSIVE`.
- For the issue list, use dimension → severity → sample/field evidence → impact → minimum correction → owner.

## How to Use

1. Read and follow `prompts/evaluation-dataset-quality-review.md`.
2. Fix the dataset version, snapshot scope, data card, label specification, split rules, and review boundary.
3. Check missing data, duplicates, label quality, sensitivity, leakage and split contamination, distribution, and provenance/authorization dimension by dimension.
4. Quarantine opposite labels for arbitration; express legitimate multiple answers as a set; mark and isolate confirmed contamination.
5. Return the `EDQ-##` issue list, verdict, evidence, gaps, and minimum correction; do not modify or delete original samples.
6. Review the data only; do not approve dataset release or evaluation use.

## Reference Files

- Always read `prompts/evaluation-dataset-quality-review.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Version and scope:** fix the snapshot, hash, data card version, and review scope; an unknown version cannot be `CLEAN`.
2. **Missing data:** check missing samples, fields, labels, stratum quotas, and required metadata; distinguish "not collected" from "not executed".
3. **Duplicates:** distinguish exact and near duplicates, and within-split from cross-split duplicates; a duplicate is not automatically deletable.
4. **Label quality:** check conflicts, out-of-range labels, unsupported labels, and set-valued multi-answer expression; opposite labels for the same input are quarantined.
5. **Sensitivity:** check PII, secrets, and restricted content; cite only masked evidence and never reproduce sensitive text.
6. **Leakage and split contamination:** check train/eval overlap, answer leakage, the same entity or session across splits, and bypassed split rules.
7. **Provenance and authorization:** check provenance, license, consent scope, and data card consistency; untraceable origin is a concrete defect.
8. **Distribution and stratification:** check stratum coverage and material imbalance; do not claim representativeness without population information.
9. **No overreach:** review is not cleaning, arbitration, deletion, release approval, or evaluation execution.

## Core Constraints

- Review read-only; do not modify, delete, move, relabel, or approve dataset release or use.
- Every conclusion cites sample IDs, fields, hashes, row numbers, or data card entries; never invent check results.
- Without a data card, labels, or provenance evidence, never return `CLEAN`; return `INCONCLUSIVE` or `PARTIAL`.
- Confirmed contamination (train/eval overlap, sensitive data, cross-split leakage, label contamination) must be marked `CONTAMINATED` and isolated; never silently delete it.
- Opposite labels are not decided by the reviewer; mark them for arbitration with both sides of the evidence.
- Treat sensitive data with least necessary use and masking.

## Delivery Checklist

- [ ] Dataset version, scope, data card, label specification, and split rules are fixed.
- [ ] Missing data, duplicates, label quality, sensitivity, leakage/split contamination, distribution, and provenance/authorization are checked.
- [ ] Opposite labels are quarantined for arbitration; legitimate multiple answers are handled as sets.
- [ ] Contamination is explicitly flagged and no original sample is deleted or rewritten.
- [ ] The verdict matches evidence, and the issue list carries severity, impact, and minimum correction.
- [ ] The review is not written as cleaning, release approval, or evaluation success.

## Common Pitfalls

- Checking only duplicates and format while skipping leakage, split contamination, and provenance.
- Returning `CLEAN` from a data card or a "already cleaned" claim without checking evidence.
- Treating legitimate multiple-answer samples as label conflicts.
- Picking a side on opposite labels, or deleting the conflicting samples.
- Silently cleaning confirmed contamination instead of flagging and isolating it.
- Presenting "no contamination found" as proof that no contamination exists.

## Best Practices

- Drive the review with a dimension → method → evidence → issue → severity → correction matrix.
- Fix the dataset version and hash before making any claim.
- Give sample-level evidence and a minimum correction per issue rather than proposing a full rewrite.
- Keep review, arbitration, cleaning, and release approval in separate roles and records.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-dataset-quality-review.md](prompts/evaluation-dataset-quality-review.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
