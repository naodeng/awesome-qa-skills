<div align="right"><a href="./README.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Skill Quality Evidence

This directory stores reviewed or runner-generated Skill quality guidance and report assets. Each report must state its own runtime scope, models, versions, unrun checks, and supported claims; one Pilot cannot establish repository-wide acceptance.

## Evidence index

- [Resource migration](2026-12-22-content-migration.json), [workflow coverage](workflow-template-coverage.json) and [historical echo regression](2026-12-22-ev01-final.json) record the scope of deterministic checks.
- [Selected business cases](2026-12-20-v22-business-batches/luna-max/index.json) and [artifact validation](artifact-cost-batch1/validation.json) distinguish historical model results from local checks. Preserve the original failures, package hashes and limitations.
- [October experiments and reruns](https://github.com/naodeng/awesome-qa-skills/tree/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/evidence/skill-quality) remain in Git. All ten language packages across five Skills had changed by the [snapshot review](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs/skill-quality-engineering/CURRENT_EVIDENCE_REVIEW_EN.md). Repeated sampling of three Chinese tasks cannot establish current behavior or statistical uplift.

Keep raw outputs, run logs and repeated samples locally or in CI artifacts. Commit only referenced findings, necessary inputs and failure evidence.

## Minimum record fields

Reviewable evidence should record at least:

- Skill commit or version;
- Eval version and case id;
- engine, provider, and requested/observed model;
- judge type and judge model, when applicable;
- environment and timestamp;
- result, failure classification, and trace/artifact locations;
- limitations;
- the quality claims the evidence does and does not support.

Use `unknown` for unavailable values; do not guess. Do not write credentials, cookies, Bearer tokens, or unnecessary sensitive content into evidence.

## Evidence states and claim boundary

Evidence reports should use the repository's existing `PASS`, `FAIL`, `BLOCKED`, `NOT_RUN`, `NOT_SCORED`, `UNASSESSED`, and `INSUFFICIENT_EVIDENCE` semantics. Without real Agent, target-environment, cross-model, or business-acceptance evidence, keep the result at `NOT_RUN`, `BLOCKED`, or `INSUFFICIENT_EVIDENCE`; static gates and `skill-up validate` cannot be promoted to runtime-quality, compatibility, business-effectiveness, or release-approval claims.

Evidence may support only quality claims proportionate to its level:

```text
Quality Claim <= Available Evidence
```

See [SQET](../../docs/skill-quality-engineering/README_EN.md) for methodology and [Skill Evaluation Contract](../../docs/governance/SKILL_EVALUATION_CONTRACT_EN.md) for states and report structure.
