<div align="right"><a href="./CLAIM_EVIDENCE_MAPPING.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Claim-to-Evidence Mapping

Bind every PASS claim to the package version, reviewed source and required check in the same scope. Automated validation covers identity, hashes, references and states. Reviewers still confirm that source artifacts support the conclusion.

| Claim | Minimum evidence |
|---|---|
| Specification conformance | Static specification and package checks |
| Behavior on a stated task | Actual output and an appropriate independent oracle |
| Correct natural selection | Natural request without a named Skill and supported structured selection trace |
| Support for a stated host or model | Runtime run for that configuration |
| Incremental value | Controlled with-Skill / without-Skill comparison on the same task |
| Stable behavior | Repeated runs with valid samples, failures and interruptions reported |
| Project acceptance | Authorized project evidence and owner acceptance |

| Quality domain | Required review check |
|---|---|
| Q1 | specification |
| Q2 | design_review |
| Q3 | package |
| Q4 | behavior_observed |
| Q5 | controlled_uplift |
| Q6 | runtime_compatibility |
| Q7 | evidence_traceability |

Record evidence level by claim and scope. Static validation, Eval configuration validation, executed Evals, host traces and real-project evidence support different conclusions. References use repository-relative paths and source hashes. Reassess evidence applicability after a package change.

See the [Evidence Report template](../templates/SKILL_EVIDENCE_REPORT_TEMPLATE.md) and the [Quality Claim Gate](../SKILL_QUALITY_EVALUATION_MODEL_EN.md#13-quality-claim-gate).
