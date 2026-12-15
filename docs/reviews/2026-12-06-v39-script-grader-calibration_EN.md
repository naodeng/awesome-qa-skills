<div align="right"><a href="./2026-12-06-v39-script-grader-calibration.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC Script Judge Calibration Probes

**Date:** 2026-12-06
**Scope:** The Chinese and English exact overall-verdict graders for `ai-integration-test-generation`, `ai-test-data-synthesis`, and `ai-test-scenario-generation` (six scripts total).

## Method

Each grader was invoked with `EVAL_FINAL_MESSAGE` and `EVAL_EXIT_CODE` for eight deterministic probes:

| Probe | Expected |
| --- | --- |
| One standalone correct overall verdict with the corresponding AIG/ATD/ASG ID | Accept |
| Correct overall verdict after a 120 KiB body prefix | Accept |
| Correct verdict word in negated prose, with final verdict PARTIAL | Reject |
| Correct verdict quoted locally in the body, with final verdict PARTIAL | Reject |
| Two overall-verdict lines | Reject |
| Wrong verdict casing | Reject |
| Missing finding/scenario ID | Reject |
| Non-zero exit code | Reject |

## Results

- 6 graders × 8 probes = 48 checks.
- Positive probes: 12/12 accepted; negative probes: 36/36 rejected; mismatches: 0.
- This scope is limited to deterministic script-contract probes. It is not a sample of model outputs, a human-agreement study, or an estimate of real-world misjudgment rates.

## Limitations

The probes check deterministic handling of negation, local mentions, duplicate verdicts, casing, long inputs, missing IDs, and failed runs. They do not establish the reliability of a model's natural-language semantic judgment and do not support the nine-dimension `quality_score`; that field remains `NOT_SCORED`.
