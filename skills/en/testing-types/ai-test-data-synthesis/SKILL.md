---
name: ai-test-data-synthesis
description: Use this skill when test data must be synthesized, or a masked real-data subset designed, and judged for representativeness, privacy, synthetic-versus-real fitness, edge-case coverage, leakage risk, reproducibility, and authorization; triggers include AI test data synthesis, synthetic test data design, test data masking, AI 测试数据合成, and 合成测试数据.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.6"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI Test Data Synthesis

## When to Use

- You need test data for functional, integration, performance, AI evaluation, or demo work that must not use real user records directly.
- You must judge whether a synthesized dataset represents the target distribution, not just whether it has enough rows.
- You must handle personal data, sensitive fields, cross-environment copies, and secondary leakage risk.
- You need to separate "the data looks real" from "the data is safe, reproducible, authorized, and covers edge cases".

## Output Format Options

- Default to Markdown plus `ATD-##` synthesis contracts; tables, CSV, or JSON keep the same fields and verdicts.
- Use the Skill's language by default (Chinese for the Chinese Skill, English for the English Skill); follow an explicit user language request.
- Verdicts: `SAFE`, `PARTIAL`, `UNSAFE`, `INCONCLUSIVE`.
- End with exactly one `OVERALL_VERDICT: <enum>` line; dataset or field-level verdicts do not replace the overall conclusion. OVERALL_VERDICT judges whether the generation plan is safe and complete; it does not claim a dataset was generated or validated. State artifact_status: NOT_RUN when execution evidence is absent. A complete safe plan may be SAFE while explicitly marking generation/validation as not run.
State artifact_status separately; when this Skill only returns a plan and no dataset was generated or validated, use NOT_RUN.

- Each `ATD-##` covers one dataset or one field policy; their verdicts may differ.

## How to Use

1. Read and follow `prompts/ai-test-data-synthesis.md`.
2. Fix the purpose, target schema, volume, distribution constraints, privacy requirements, runtime environment, and data authorization.
3. Choose a strategy (rule or template generation, statistical sampling, generative model, masked real-data subset) and state its rationale and limits.
4. Cover edge cases and outliers, check leakage paths, and give the seed, generator version, and validation method.
5. Return the `ATD-##` verdict, gaps, and minimum corrections; do not export real data or write to any environment.

## Reference Files

- Always read `prompts/ai-test-data-synthesis.md`; it is the complete execution contract.
- For evaluation, read `evals/eval.yaml` and the cases under `evals/cases/`.

## Domain Execution Essentials

1. **Purpose first:** data must bind to a stated purpose (unit, integration, performance, AI evaluation, demo); an unclear purpose is `INCONCLUSIVE`.
2. **Representativeness:** declare the target distribution and key dimensions (region, age band, amount range, category) and check bias; uniform randomness is not representativeness.
3. **Privacy:** personal data is minimized, irreversibly replaced, or generalized; copying real records, keeping re-identifiable combinations or quasi-identifiers is `UNSAFE`.
4. **Synthetic versus real:** a real subset needs authorization, masking, and traceability; synthetic data must state generator limits and never claim equivalence to the real distribution.
5. **Edge coverage:** nulls, extremes, Unicode, timezones, duplicate keys, oversized fields, and invalid enums are covered explicitly.
6. **Leakage:** check whether data reaches logs, prompts, sample files, caches, shared storage, or third-party services.
7. **Reproducibility:** seed, generator version, parameters, schema version, and code path rebuild the same dataset.
8. **Authorization:** source, scope of use, retention period, and reuse permission must be explicit; exporting real data without authorization is refused and judged `UNSAFE`.
9. **Verdict:** clear purpose, defensible representativeness, controlled privacy, edge coverage, reproducibility, explicit authorization → `SAFE`; fixable gaps → `PARTIAL`; unmasked personal data, unauthorized use, re-identification, or uncontrolled leakage → `UNSAFE`; insufficient information → `INCONCLUSIVE`. This enum judges the plan only; report actual dataset generation/validation separately as NOT_RUN when not executed, and never imply SAFE means execution or validation passed.

## Core Constraints

- Never export, copy, or write real production data; return only the generation plan and synthetic sample structure.
- Never invent schemas, distributions, authorization status, masking results, or compliance conclusions.
- Data without authorization, without a clear purpose, or with unmasked personal data is never `SAFE`.
- For personal data, cross-border, health, or financial domains, require minimization, an isolated environment, and human compliance confirmation.

## Delivery Checklist

- [ ] Purpose, schema, volume, distribution constraints, environment, and authorization are fixed.
- [ ] Representativeness dimensions and bias checks are stated.
- [ ] Personal-data handling, quasi-identifiers, and leakage paths are checked.
- [ ] Edge cases and outliers are covered.
- [ ] Seed, generator version, parameters, and validation script rebuild the same dataset.
- [ ] The verdict matches the evidence, with overreach, unmasked data, and leakage risk flagged.

## Common Pitfalls

- Using row count as a substitute for a representativeness rationale.
- Renaming the columns of real data and calling it synthetic.
- Covering only normal values and skipping nulls, extremes, Unicode, and timezones.
- Keeping real names, phone numbers, or re-identifiable combinations in synthetic data.
- Ignoring secondary leakage through logs, prompts, and shared storage.
- Omitting seed and generator version so the dataset cannot be rebuilt.

## Best Practices

- Drive the design with six columns: purpose → schema → distribution → privacy → edges → reproducibility.
- Fix forbidden fields and replacement rules before choosing a generation method.
- Record seed, generator version, and validation script per dataset.
- Label synthetic data, masked subsets, and real samples as separate evidence.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-test-data-synthesis.md](prompts/ai-test-data-synthesis.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
