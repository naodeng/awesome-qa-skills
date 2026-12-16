<div align="right"><a href="./LEVEL_ACCEPTANCE.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Level Acceptance

Levels accumulate from L1 through L4. Record the Skill package hash, language, claim scope and evidence sources. The target level is the evaluation plan. The attained level is the level accepted by review.

| Required check | L1 | L2 | L3 | L4 |
|---|---|---|---|---|
| Specification and package integrity | Required | Inherited | Inherited | Inherited |
| Design review and behavior contract | — | Required | Inherited | Inherited |
| Positive and incomplete-input behavior | — | Required | Inherited | Inherited |
| Negative and boundary behavior | — | Required when applicable | Inherited | Inherited |
| Known-failure regression | — | When failures exist | Critical suite | Historical evidence |
| Runtime and repeated critical behavior | — | Scoped | Required | Inherited |
| Benchmark and compatibility | — | — | Required for related claims | Inherited |
| Multiple environments and project acceptance | — | — | — | Required |
| Longitudinal evidence | — | — | — | Required |

An applicable required FAIL, BLOCKED or NOT_RUN prevents attainment of that level. For an inapplicable check, use `status: NOT_RUN`, `applicability: not_applicable` and a `reason`; for an applicable check, use `applicability: required` and provide passing evidence. Retain a lower level or mark UNASSESSED when evidence is insufficient. A level is not release approval.

```yaml
negative:
  status: NOT_RUN
  applicability: not_applicable
  reason: "No adjacent capability or negative-trigger risk in this scope"
  evidence_ids: []
```

In the review record, use `requirements` to link each check to its status and evidence IDs. The validator checks cumulative requirements, package identity, scope and references. Passing static checks does not prove Agent behavior.

See [level and evidence definitions in the model](../SKILL_QUALITY_EVALUATION_MODEL_EN.md#5-skill-test-levels) and the [Quality Profile template](../templates/SKILL_QUALITY_PROFILE_TEMPLATE.md).
