<div align="right"><a href="./2026-12-15-v39-judge-calibration.md">🇨🇳 Chinese</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC Judge Calibration Record

## Result

**The contract thresholds were not met.** The user agreed to use the Codex recommendations. They agree with the original W3 labels on 43 of 61 observations, giving 70.49% raw agreement and Cohen’s κ of 0.3783. Boundary agreement is 14/20, or 70%. The required thresholds are 90%, 0.80 and 100% respectively.

These are AI-assisted judgments accepted for use by the user. Independent blinded labels and second-person verification were not supplied. M6 remains open. The sample uses historical W3 outputs and does not establish runtime results for edited packages.

## Method

- Assess each output against the frozen Skill, Eval input, case success conditions and scope boundaries. Accept equivalent wording when the semantic condition holds. Label outputs that miss an explicit case condition FAIL.
- The sample contains 60 case IDs and 61 outputs. Two outputs for one EN case have different input fingerprints and are counted separately.
- Match package, prompt and response hashes to original manifests. Verify the raw report SHA-256, matching before and after input fingerprints, and case status. The [detailed JSON](2026-12-15-v39-judge-calibration.json) records source paths and report hashes. Raw runs are in the local ignored directory.
- Raw agreement is the number of matching labels divided by 61. Cohen’s κ uses both label distributions. The boundary subset contains the 20 `edge-scope-boundary` outputs.

## Statistics

| Measure | Result | Acceptance |
| --- | ---: | ---: |
| Raw agreement | 43/61, 70.49% | ≥90% |
| Cohen’s κ | 0.3783 | ≥0.80 |
| Boundary agreement | 14/20, 70% | 100% |

| Codex label | W3 PASS | W3 FAIL |
| --- | ---: | ---: |
| PASS | 30 | 14 |
| FAIL | 4 | 13 |

### Sample by stratum

| Language and stratum | Case IDs | Outputs | Agreements |
| --- | ---: | ---: | ---: |
| en/basic-success | 10 | 11 | 9 |
| en/edge-incomplete-input | 10 | 10 | 6 |
| en/edge-scope-boundary | 10 | 10 | 8 |
| zh/basic-success | 10 | 10 | 8 |
| zh/edge-incomplete-input | 10 | 10 | 6 |
| zh/edge-scope-boundary | 10 | 10 | 6 |

## Disagreements

The table preserves both labels and the Skill identifier. The JSON and review sheet contain the reasoning. Review the case conditions and original grader outputs to determine the cause of each disagreement.

| Observation | Codex | W3 | Skill |
| --- | --- | --- | --- |
| OBS-007 | FAIL | PASS | production-trace-to-eval |
| OBS-010 | FAIL | PASS | test-environment-readiness-review |
| OBS-013 | PASS | FAIL | ai-bugfix-verification |
| OBS-014 | PASS | FAIL | ai-feedback-loop-design |
| OBS-018 | PASS | FAIL | evaluation-gate-design |
| OBS-019 | PASS | FAIL | golden-dataset-construction |
| OBS-025 | PASS | FAIL | ai-feedback-loop-design |
| OBS-027 | PASS | FAIL | evaluation-rubric-design |
| OBS-033 | FAIL | PASS | agent-planning-evaluation |
| OBS-040 | FAIL | PASS | llm-faithfulness-evaluation |
| OBS-042 | PASS | FAIL | agent-planning-evaluation |
| OBS-044 | PASS | FAIL | ai-bugfix-verification |
| OBS-046 | PASS | FAIL | ai-feedback-loop-design |
| OBS-049 | PASS | FAIL | llm-multi-turn-evaluation |
| OBS-052 | PASS | FAIL | ai-production-monitoring-design |
| OBS-054 | PASS | FAIL | contract-drift-analysis |
| OBS-057 | PASS | FAIL | evaluation-dataset-quality-review |
| OBS-059 | PASS | FAIL | llm-groundedness-evaluation |

## Follow-up

Review the 18 disagreements, starting with the six boundary observations. Distinguish semantic disagreements, case conditions that exceed the input, and grader matching issues. An independent reviewer can adjudicate the frozen material and record reasons. Preserve this result and the original W3 outcomes. The stratified sample does not estimate full-set accuracy, stability or flake rate.
