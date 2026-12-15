<div align="right"><a href="./2026-12-15-v39-judge-human-submission.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC human blind-review calibration

**Calibration passes on the reviewer’s self-attestation and submitted table.** `naodeng` states that all 61 judgments were independently made before unblinding. All IDs, languages, Skills, cases and reasons were checked and metrics recalculated. See the [submitted observations](2026-12-15-v39-judge-human-submission.json).

| Metric | Submitted results | Threshold |
| --- | ---: | ---: |
| Agreement | 57/61, 93.44% | ≥90% |
| Cohen κ | 0.8691 | ≥0.80 |
| Boundary agreement | 20/20, 100% | 100% |

## Evidence scope

The declaration states that comparison with the answer key occurred after initial blind judgments. The current local human-review flag is true and the no-prior-access flag is false. The latter does not distinguish initial review from later comparison. The original local sheet still identifies the Agent, and all submitted judgments and reasons match that sheet.

This result uses the user-supplied signed declaration and per-observation table as self-attested human evidence. The timing of independent review has not been independently verified. The original Agent sheet and W3 labels remain unchanged. Calibration covers historical frozen outputs only.

The human-calibration condition for M6 is met on self-attestation. Current-package execution evidence needs separate assessment. The Registry remains `PARTIALLY_SCORED`.

Recalculate from the separate human submission record.

```bash
python3 scripts/v39_independent_judge_review.py score-submission
```
