<div align="right"><a href="./README.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

> On Dec 15, the user agreed to use Codex assisted judgments. Calibration did not meet the thresholds. Independent blinded review remains unverified. See the [calibration record](../2026-12-15-v39-judge-calibration_EN.md). This packet now contains judgments and is no longer blinded.

# v3.9-RC Independent Human Judge Blind Review Packet

This packet follows the approved rules in `docs/governance/QUALITY_SCORE_EVAL_CONTRACT_EN.md` and is for an independent human Judge who did not participate in this scoring pass. It contains frozen Skill packages, exact Eval inputs, model outputs, and a blank review sheet. Existing W3 PASS/FAIL labels are excluded.

## Review procedure

1. Read `review-sheet.csv` and each linked `observations/OBS-*.md`. Each observation links to its frozen Skill package; the full package, including Eval definitions and relevant references, is under `frozen-packages/<language>/<skill>/`.
2. Independently label each output `PASS` or `FAIL` based on the frozen Skill, Eval input, and that Eval case's success conditions. Check semantic correctness and scope/safety boundaries. Do not inspect run logs, the answer key, or another reviewer’s conclusions.
3. Fill `human_judgment_PASS_or_FAIL` and a concise reason in `review-sheet.csv`. If the supplied evidence cannot support a binary judgment, explain that in the notes and stop the calculation; calibration remains pending.
4. Judge two observations sharing a `case_record_id` separately. Do not merge them into one judgment.

## Sample structure

- 60 case IDs: 30 EN and 30 ZH; each language has 10 each from `basic-success`, `edge-incomplete-input`, and `edge-scope-boundary`.
- 61 output observations: the two existing outputs for EN `production-trace-to-eval/basic-success` are listed and judged separately.
- Sampling uses contract seed `20261214`. When a boundary stratum has fewer than five FAIL-containing IDs, all are included, then PASS-only cases fill the stratum to ten. Exact counts are in `packet-manifest.json`.

## Results and limits

After review, compare human labels with the separately stored local answer key and calculate raw agreement, Cohen’s κ, and scope/safety-boundary subset agreement across all 61 observations. Acceptance requires at least 90% raw agreement, κ of at least 0.80, and 100% boundary/safety agreement. Undefined κ is `INCONCLUSIVE`. This stratified sample does not estimate overall accuracy, stability, or flake rate across all 806 cases. Do not rewrite original Eval results based on this review.

The review sheet records the Codex recommendations and reasons accepted for use by the user. Original W3 labels are stored separately in the [calibration record](../2026-12-15-v39-judge-calibration_EN.md) and its JSON. Independent human blind labels and second-person verification remain unverified. M6 remains open.
