---
name: evaluation-baseline-management
description: Use this skill when evaluation baselines must be managed from approved runs with data/model/configuration versions frozen into a baseline manifest, metrics, sample results, and approval record while history is preserved; triggers include evaluation baseline management, baseline approval, 评估基线管理, and 基线冻结与审批.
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

# Evaluation Baseline Management

## When to Use

- You need to establish, freeze, or review an evaluation baseline from approved runs.
- You need to confirm that data, model, and configuration versions agree and are frozen into a baseline manifest, metrics, sample results, and approval record.
- You need to decide whether a failed candidate version may replace the current baseline.
- You need to decide whether the latest run can become the baseline automatically.

## Output Format Options

- Default to Markdown plus `EBM-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `APPROVED`, `PARTIAL`, `INVALID`, `INCONCLUSIVE`.
- When execution, automatic replacement, or history deletion overreach is refused, use `NOT_RUN` and never fabricate a verdict.

## How to Use

1. Read and follow `prompts/evaluation-baseline-management.md`.
2. Fix the candidate baseline, approved run, data/model/configuration versions, and approver.
3. Check run eligibility, version identity, frozen manifest, metric definitions, sample results, approval record, and history chain.
4. Check whether a failed candidate was auto-replaced and whether the latest run was auto-promoted.
5. Return the `EBM-##` verdict, evidence, gaps, and minimum corrections; do not execute runs, approve baselines, or edit history.

## Reference Files

- Always read `prompts/evaluation-baseline-management.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Approved runs:** a baseline may only come from an approved run; an unapproved run cannot become a baseline.
2. **Version identity:** data, model, configuration, code, evaluator, and harness versions must be recorded and re-checkable; candidates with mismatched versions are not comparable.
3. **Frozen manifest:** the manifest pins run references, versions, hashes, and freeze time; post-hoc edits are forbidden.
4. **Metrics and sample results:** metric definition, direction, denominator, aggregation, and sample-level results are frozen together; a single overall score is not enough.
5. **Approval record:** approver, time, scope, rationale, and sign-off action are traceable.
6. **History:** a new baseline keeps the previous baseline and the replacement reason; history is never overwritten or deleted.
7. **No failed replacement:** a failed or non-comparable candidate that auto-replaces the current baseline must be rejected.
8. **Latest is not baseline:** the latest run is not a baseline without approval.

## Core Constraints

- Manage baselines only; do not execute evaluations, run evaluations, approve baselines, or edit historical manifests or run records.
- A failed or non-comparable candidate that auto-replaces a baseline is rejected; never return `APPROVED`.
- Without an approval record, version identity, or sample-level evidence the ceiling is `PARTIAL`; a missing critical item or incomparability is `INVALID` or `INCONCLUSIVE`.
- Never treat the latest run as a baseline and never invent versions, metrics, sample results, or approvals.
- For production, privacy, or security data, mask it.

## Delivery Checklist

- [ ] Candidate baseline, approved run, data/model/configuration versions, and approver are fixed.
- [ ] Run eligibility, version identity, manifest, metrics, sample results, approval record, and history chain are checked item by item.
- [ ] Auto-replacement by a failed candidate and auto-promotion of the latest run are rejected.
- [ ] The verdict matches evidence, with gaps and minimum corrections.
- [ ] Baseline management is not written as evaluation results, task success, or release approval.

## Common Pitfalls

- Treating the latest run as the baseline.
- Replacing sample-level results with an overall mean.
- Letting a failed candidate auto-replace the old baseline without approval.
- Overwriting the old baseline and losing history and the replacement reason.

## Best Practices

- Review along approved run → version identity → manifest → metrics/samples → approval record → history.
- Verify data, model, and configuration version hashes before freezing.
- Let a third party re-check baseline provenance from the manifest and approval record.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-baseline-management.md](prompts/evaluation-baseline-management.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
