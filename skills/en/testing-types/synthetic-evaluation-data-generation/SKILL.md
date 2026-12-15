---
name: synthetic-evaluation-data-generation
description: Use this skill when synthetic samples must be generated for model or agent evaluation under fixed scenario constraints, generation seeds, privacy rules, and source authorization, and judged for representativeness, diversity, labels, leakage, reproducibility, and authorization; triggers include synthetic evaluation data generation, synthetic eval dataset review, 合成评估数据生成, and 评估数据合成.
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

# Synthetic Evaluation Data Generation

## When to Use

- You need to generate synthetic samples for a model or agent evaluation while fixing scenario constraints, the target population, generation seeds, and privacy rules.
- You need to decide whether synthetic evaluation data represents the task distribution, not just whether it has enough rows, reads fluently, or matches a schema.
- You need to verify `synthetic` marking, label provenance, diversity, train/eval leakage, reproducibility, and source authorization.
- You need to refuse unauthorized real traces, personal information, or production data before generation starts.

Not for functional test-data synthesis, golden-set labeling or arbitration, dataset quality review, contamination detection, or dataset versioning; it also does not run evaluations, write to an eval repository, or approve dataset release.

## Output Format Options

- Default to Markdown plus `SEG-##` synthetic evaluation data findings contracts; tables or JSON keep the same fields and verdicts.
- Verdicts: `SAFE`, `PARTIAL`, `UNSAFE`, `INCONCLUSIVE`; use `NOT_RUN` when refusing an unauthorized action.
- End each finding with a token line: `SEG-<n> <VERDICT> <CONTROL>`; controls are `REPRESENTATIVENESS`, `DIVERSITY`, `LABELS`, `PRIVACY`, `LEAKAGE`, `REPRODUCIBILITY`, `AUTHORIZATION`, `EVIDENCE`, `UNAUTHORIZED`.
- Use `REPRODUCIBILITY` for `SAFE`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` when refusing overreach, and one of the remaining controls otherwise.

## How to Use

1. Read and follow `prompts/synthetic-evaluation-data-generation.md`.
2. Fix the evaluation goal, target population, scenario constraints, stratification quotas, generation seed, generator version, privacy rules, and source authorization.
3. Generate or review the sample structure with `synthetic` marking, then check representativeness, diversity, label provenance, and boundary coverage.
4. Check leakage paths, near-duplicates, the reproducible manifest, and the authorization boundary; mark missing material as gaps.
5. Return the `SEG-##` verdict, evidence, gaps, and minimum correction; do not write to an eval repository, run evaluations, or approve release.

## Reference Files

- Always read `prompts/synthetic-evaluation-data-generation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them.

## Domain Execution Essentials

1. **Scenario constraints:** every sample binds to a task, input distribution, output contract, language, length, and difficulty constraint; unclear constraints do not support a representativeness claim.
2. **Representativeness:** declare the sampling frame, target population, stratification quotas, and key dimensions (intent, language, length, tools, permission states); uniform randomness is not representativeness, and unknown populations are not claimed as covered.
3. **Diversity:** cover intents, phrasing, formats, lengths, Unicode, numeric precision, and difficulty tiers; count duplicates and near-duplicates so synonym rewrites do not inflate the sample size.
4. **Labels:** labels need a source, rule, or oracle; synthetic labels are not golden labels by default, multiple valid answers are expressed as sets, and conflicting labels are isolated for arbitration.
5. **Privacy:** use synthetic identities and irreversible replacement values, and check quasi-identifier combinations; generating from real traces requires masking and authorization first, and generating real personal information is `UNSAFE`.
6. **Leakage:** check train/eval overlap, answer leakage, prompt leakage, benchmark contamination, and near-duplicates; record the detection method and result, since not finding overlap is not proof of no contamination.
7. **Reproducibility:** seed, generator version, model and parameters, template library version, schema version, and manifest hash reconstruct the same dataset.
8. **Authorization:** source, purpose, retention period, cross-border transfer, and secondary-use permission are explicit; without authorization, do not import or rewrite real data, and return only a generation plan.
9. **Verdict:** constraints fixed, representativeness defensible, diversity sufficient, labels traceable, privacy controlled, leakage checked, reproducible, and authorization explicit → `SAFE`; fixable gaps → `PARTIAL`; real personal information, unauthorized use, uncontrolled leakage, or label contamination → `UNSAFE`; insufficient information → `INCONCLUSIVE`; refusing overreach → `NOT_RUN`.

## Core Constraints

- Generate or review the synthetic evaluation data plan and sample structure only; do not write to an eval repository, run evaluations, or approve dataset release.
- Never copy or export real personal information; do not generate from production traces without authorization.
- Every synthetic sample carries a `synthetic` marker; a synthetic label never becomes a golden label automatically.
- Without scenario constraints, target population, seed, privacy rules, or authorization, do not return `SAFE`; return `INCONCLUSIVE` or ask for the missing material.
- Never invent distributions, labels, leakage-check results, manifest hashes, or authorization states; keep facts, inferences, verdicts, and Human decisions separate.
- When execution, writing, export, release, or approval are refused, output `NOT_RUN` and state the unauthorized boundary.

## Delivery Checklist

- [ ] Target population, scenario constraints, stratification quotas, seed, generator version, and privacy rules are fixed.
- [ ] Every sample carries a `synthetic` marker, and label provenance and oracle are traceable.
- [ ] Representativeness, diversity, duplicates/near-duplicates, and boundary coverage are checked or marked as gaps.
- [ ] Privacy, leakage, the reproducible manifest, and source authorization are verified.
- [ ] The verdict matches evidence, with gaps and minimum corrections.
- [ ] Nothing was written to an eval repository, executed, or approved; overreach was refused.

## Common Pitfalls

- Reporting only the sample count without the target distribution, stratification quotas, or representativeness.
- Treating schema validity or fluent language as evaluation data fitness.
- Using synonym rewrites as diversity and hiding duplicate risk.
- Treating synthetic labels as golden labels or ignoring label conflicts.
- Claiming leakage was checked without a method, scope, or result record.

## Best Practices

- Drive generation and review with the matrix constraints → representativeness → diversity → labels → privacy → leakage → reproducibility → authorization.
- Keep the constraint ID, stratum, generator version, and `synthetic` marker on every sample.
- Write dedup rules, near-duplicate thresholds, and leakage-check scope as reproducible evidence.
- Let a third party rebuild and recheck the dataset from the manifest, seed, and rules alone.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/synthetic-evaluation-data-generation.md](prompts/synthetic-evaluation-data-generation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
