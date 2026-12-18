<div align="right"><a href="./JUDGE_CALIBRATION.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Judge Calibration

1. Freeze the initial rubric and acceptable output range.
2. Select human-reviewed positive, negative, near-miss and paraphrase examples. Record their sources.
3. Run the Judge independently. Record labels, false positives, false negatives and repeat consistency.
4. Record disagreements between people and the Judge with reasons. Ask a domain reviewer to resolve critical disagreements.
5. Version the revised rubric, check it on a holdout set and retain earlier labels.

Report sample size, Judge model and version, rubric version, confusion counts and unresolved disagreements. Report only the calibration smoke scope when samples are limited. Prefer deterministic rules when they can reliably judge the requirement.

Use the [Judge Calibration template](../templates/JUDGE_CALIBRATION_TEMPLATE.md). Track it separately from the [Benchmark plan](./BENCHMARK_DESIGN_EN.md).
