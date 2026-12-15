---
name: evaluation-gate-design
description: Use this skill when an evaluation gate must be designed for given risk levels, metrics, threshold sources, and evidence requirements, covering blocking versus advisory decisions, waiver rules, missing-evidence handling, failure handling, and human approval, without approving releases; triggers include evaluation gate design, release gate criteria design, 评估门禁设计, and 门禁阈值设计.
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

# Evaluation Gate Design

## When to Use

- You need to design the admission gate for a class of AI evaluation results that decides whether it may enter the next stage, a baseline, or release-candidate review.
- You need to map risk levels to hard blocks, soft thresholds, advisories, or human approval instead of a single overall score line.
- You need to define threshold sources, evidence requirements, missing-evidence handling, failure handling, waiver rules, and human approval.
- You need to review an existing gate for "high average but overreach", "unsourced threshold", "missing evidence passes", or "waiver without expiry".

## Output Format Options

- Default to Markdown plus `EGD-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `SOUND`, `PARTIAL`, `UNSOUND`, `INCONCLUSIVE`.
- Use `NOT_RUN` when refusing to approve release, relax a hard block, or issue a waiver; never fabricate a verdict.

## How to Use

1. Read and follow `prompts/evaluation-gate-design.md`.
2. Fix the gate goal, applicability, risk levels, metrics, threshold sources, evidence requirements, and approval roles.
3. Design hard blocks, soft thresholds, advisories, missing-evidence handling, failure handling, waivers, and human approval item by item.
4. Return the `EGD-##` verdict, evidence, gaps, and minimum corrections; do not execute evaluations, change thresholds, or approve release.
5. Design or review the gate only; passing a gate means the gate conditions are met, not that release is approved.

## Reference Files

- Always read `prompts/evaluation-gate-design.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Risk tiers:** gate conditions are layered by risk level; overreach, privacy, security, money, and production-write risks cannot pass on an average or overall score alone.
2. **Traceable thresholds:** every threshold has a source (frozen baseline, SLA, historical variance, statistical interval, or business rule) and a version; an unsourced threshold cannot be a hard pass line.
3. **Decision classes:** hard block (security/authorization/compliance/critical regression), soft threshold (minor non-critical drop routes to human approval), and advisory (trend observation) are defined separately, never "it depends".
4. **Missing evidence fails:** not-run, missing, contaminated, or non-comparable evaluation results are handled as `NOT_RUN`/`INCONCLUSIVE`; the default is never pass.
5. **Controlled waivers:** a waiver needs scope, rationale, compensating control, expiry, approver, and revocation condition; high-risk or overreach items are not waivable.
6. **Failure handling:** define block consequences, rerun count and flake discrimination, escalation path, re-review conditions, and failure-record retention.
7. **Human approval:** name the approver role, authority, timing, and record fields; AI may recommend but never self-approve.
8. **No overreach:** gate design is not release approval, and passing a gate does not cover task success or runtime effectiveness.

## Core Constraints

- Design or review the gate only; do not approve release, change thresholds, issue waivers, or execute evaluations or reruns.
- Never invent risk levels, metrics, thresholds, threshold sources, evidence, or approval records.
- A high average never excuses overreach, privacy, security, or critical-metric failure; those must be hard blocks.
- Missing evidence, not-run, or non-comparable results never default to pass; insufficiency caps the result at `PARTIAL` or `INCONCLUSIVE`.
- Without missing-evidence, failure, waiver, and human-approval rules, or with automatic pass-through, the result is not `SOUND`.
- For production, privacy, or security work, design under least privilege, isolation, and masking.

## Delivery Checklist

- [ ] Gate goal, applicability, risk levels, metrics, threshold sources, and evidence requirements are fixed.
- [ ] Hard block, soft threshold, and advisory conditions and their outcomes are defined item by item.
- [ ] Missing evidence, not-run, non-comparable, and evaluation failure all default to not passing.
- [ ] Waiver scope, compensating control, expiry, and approver are traceable; overreach is not waivable.
- [ ] Human approver role, timing, and record fields are explicit; AI does not self-approve.
- [ ] The verdict matches evidence and is not written as release approval.

## Common Pitfalls

- Judging on an average or overall score while overreach and security failures are hidden by a high score.
- Thresholds without source or version, tuned after seeing results.
- Treating missing evidence, not-run, or non-comparable results as "no problem".
- Waivers without scope, compensating control, or expiry.
- Writing "gate passed" as "release approved".

## Best Practices

- Drive the design with a risk level → metric → threshold → threshold source → decision class → evidence → approval matrix.
- For every hard block, state the trigger, evidence requirement, failure consequence, and re-review path.
- Have a third party re-check the gate design and its records against the same matrix.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/evaluation-gate-design.md](prompts/evaluation-gate-design.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
