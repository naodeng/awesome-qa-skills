<div align="right"><a href="./RISK_BASED_EVALUATION.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Risk-Based Evaluation

Rate the seven risk dimensions, then translate them into checks, rationale, ownership and budget. Review unknown risk instead of treating it as low.

| Risk signal | Required or preferred checks |
|---|---|
| High reasoning complexity | Multi-step, incomplete-input and conflicting-input cases, semantic review |
| High trigger ambiguity | Natural positive and negative requests, adjacent Skill comparison, selection trace |
| High side effects | Permission boundaries, operation trace, artifact and before/after state checks |
| High tool dependency | Missing tools, failure handling, real runtime and artifact checks |
| High impact | Critical behavior regression, independent oracle, domain review |
| High model sensitivity | Repeat critical behaviors and sample representative models |
| Hard-to-detect failures | Independent oracle, counterexamples and human review |

Combination rules include checking authorization and state restoration when impact and side effects are high, comparing adjacent capabilities when trigger ambiguity is high, and repeating runs with model sampling when reasoning complexity and model sensitivity are both high. Record required Evals, rationale, exclusions, owner and budget for each risk assessment.

Use the [Risk Profile template](../templates/SKILL_RISK_PROFILE_TEMPLATE.md). See the [model's risk dimensions](../SKILL_QUALITY_EVALUATION_MODEL_EN.md#7-risk-profile).
