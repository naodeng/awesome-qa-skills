---
name: evaluation-dataset-design
description: Use this skill when you must design an evaluation dataset from a declared target population, task strata, and authorized sources into a sampling frame, quotas, dev/holdout split, and data card; triggers include evaluation dataset design, evaluation sampling frame design, 评估数据集设计, and 数据集采样设计.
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

# Evaluation Dataset Design

## When to Use

- You must turn a target population, task strata, and source authorization into an executable sampling frame, stratified quotas, dev/holdout split, and data card.
- You need to build an evaluation dataset from logs, tickets, conversations, or documents and make provenance, coverage, and splits reviewable.
- You need to handle leakage when the same user, session, or document spans multiple sets.
- You need a separate stratum for rare high-risk scenarios so proportional sampling does not wash them out.
- You need to decide whether the sample can represent the target population or must be declared non-representative because the population is unknown.

## Output Format Options

- Default to Markdown plus `EVD-##` evaluation dataset findings contracts; tables or JSON keep the same fields.
- Verdicts: `REPRESENTATIVE`, `PARTIAL`, `BIASED`, `INCONCLUSIVE`.
- For layer-by-layer presentation, use a stratum → quota → sampling frame → split grouping key → data card field table.

## How to Use

1. Read and follow `prompts/evaluation-dataset-design.md`.
2. Fix the target population, task strata, source authorization, data card version, and split goal.
3. Define the sampling frame, inclusion/exclusion rules, stratified quotas, dev/holdout split, and grouping keys.
4. Return the `EVD-##` contract, data card, gaps, and minimum corrections; do not collect unauthorized data, edit source data, or publish the dataset.
5. Design the dataset only; do not replace data authorization, privacy review, or release approval.

## Reference Files

- Always read `prompts/evaluation-dataset-design.md`.
- For evaluation examples, read `evals/eval.yaml` and the cases under `evals/cases/`.

## Domain Execution Essentials

1. **Population before frame:** state the objects, time window, channel, inclusion/exclusion rules, and unreachable part; the sampling frame must explain how it covers the population.
2. **Convenience is not population:** when only existing logs, customer lists, or public data are available, label the convenience sample and its limits; never claim it represents an unknown population.
3. **Task strata and quotas:** stratify by intent, difficulty, risk, language, or channel; give a quota and rationale per stratum; strata must be mutually exclusive and decidable.
4. **Source authorization:** record source, authorization basis, retention period, masking rules, and personal-data handling; unauthorized sources never enter the dataset.
5. **Group-aware splits:** group by user, session, tenant, or document, then split; verify no group crosses dev/holdout; an existing cross-set leak requires regrouping and re-splitting.
6. **Rare high risk gets its own stratum:** do not rely on proportional sampling; set a minimum quota or full inclusion, and state oversampling, weights, or per-stratum reporting.
7. **Reviewable data card:** name/version, target population, strata and quotas, sampling frame and method, split rule and grouping keys, sample counts, source and authorization, masking, known bias, limitations, date, and owner.
8. **No overreach:** dataset design is not data collection authorization, privacy approval, or dataset release approval.

## Core Constraints

- Do not collect unauthorized data, edit source data, publish the dataset, or approve data use or risk acceptance.
- The same user, session, or document must not cross dev and holdout sets; an untreated leak is `BIASED`.
- Rare high-risk scenarios must be a separate stratum; if proportional sampling dilutes them without disclosure, the verdict is `BIASED`.
- Never invent the target population, sampling frame, quotas, sample counts, authorization basis, or data card content.
- Missing target population, task strata, or source authorization is `INCONCLUSIVE`.
- For personal data, design for minimization, isolation, and masking; never put sensitive fields into examples.

## Delivery Checklist

- [ ] Target population, time window, channel, inclusion/exclusion rules, and unreachable part are stated.
- [ ] The frame-to-population mapping, coverage gaps, and convenience-sample limits are declared.
- [ ] Task strata are mutually exclusive and decidable; quotas and rationale are complete; rare high risk has a minimum quota or full inclusion.
- [ ] Source authorization, retention period, and masking rules are recorded; unauthorized sources are excluded.
- [ ] Dev/holdout split uses grouping keys and verifies no group crosses sets.
- [ ] Data card fields are complete and known bias and limitations are reviewable.
- [ ] The verdict matches the evidence and makes no representativeness claim about an unknown population.

## Common Pitfalls

- Collecting data first and inventing the target population afterwards, passing a convenience sample off as representative.
- Splitting rows at random so one session appears in both dev and holdout.
- Handling rare high-risk scenarios with proportional sampling, leaving almost none in the evaluation set.
- Having a source with no authorization basis, or treating masking as authorization.
- A data card that states only sample counts and omits the frame, quotas, grouping keys, and known bias.

## Best Practices

- Drive the design with the chain population → strata → quotas → grouping keys → split → data card.
- Freeze grouping keys and the split seed before splitting, then report a zero cross-set group count.
- Use full inclusion or a minimum quota for rare high-risk scenarios, and state how oversampling is reported.
- Record source authorization, masking rules, and data card version in the contract for replay and audit.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-dataset-design.md](prompts/evaluation-dataset-design.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
