<div align="right"><a href="./SKILLEVALUATOR_INTEGRATION.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# NVIDIA SkillEvaluator integration and scoring migration

Owner: repository governance maintainers. New static quality scores use [NVIDIA SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator/tree/v1.5.0) `quality-check`, pinned to **1.5.0**, with upstream default rules. Do not maintain another custom score or weighting system. The repository adapter selects packages, invokes the native CLI, checks evidence and summarizes results.

## Responsibilities and replacement scope

| Work | Current policy |
| --- | --- |
| Static Skill package scoring | Use native totals, four dimensions, grades and findings; stop assigning legacy nine-dimensional manual scores for new tasks |
| Legacy nine-dimensional scores, Registry and reports | Retain as history; do not convert, calculate deltas or mix rankings with new scores; legacy fields do not gate new static scoring tasks |
| Bilingual parity, independent installation, versions and repository structure | Keep deterministic project checks; these enforce project contracts without adding another score |
| Actual output correctness, artifact content, scope/safety boundaries and host routing | Keep skill-up, executable graders and semantic Judges where necessary |
| Judge disagreements, human calibration, historical failures, business acceptance and release decisions | Keep the tasks and independent evidence; a static score cannot complete them |

Upstream dimensions are Correctness (35%), Discoverability (25%), Reliability (25%) and Efficiency (15%). These use structure, text and code rules; the names do not establish runtime correctness or reliability. Rules support Chinese terms, but headings, wording and organization can still influence scores. Review findings rather than add headings or change business rules merely to gain points.

This integration changes no Skill packages or Skill-local `eval.yaml` / `cases/`. It does not enable full Tier 1 security scanning, Tier 2 semantic deduplication or Tier 3 agent runs. Upstream capabilities are not evidence that this project has validated them. Establish a new baseline after evaluator, default-rule or threshold changes before comparing scores.

## Local execution

Use Python 3.12–3.14 in an isolated environment. This optional repository development dependency is not installed with Skills. No model API key, GPU or Docker is required.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-skillevaluator.txt

# Keep language identity for same-name packages.
python scripts/run_skillevaluator.py \
  --skill skills/en/testing-types/functional-testing \
  --skill skills/zh/testing-types/functional-testing

# Committed changes: BASE...HEAD; excludes uncommitted files and does not expand language pairs.
python scripts/run_skillevaluator.py --base origin/develop

# Full catalog; default 70 is a static quality threshold only.
python scripts/run_skillevaluator.py --all

# Adjust concurrency; default is 4, maximum is 8.
python scripts/run_skillevaluator.py --all --workers 4
```

Reports default to a new temporary directory; use `--output-dir <new-directory>` to choose another. Nonempty directories and output inside `skills/` are rejected to prevent stale evidence or package pollution. Selection scans only canonical `skills/{en,zh}/{category}/{name}/SKILL.md`, excluding frozen history. Fully removed packages are not evaluated; any change inside a surviving package selects it. Changes to the evaluator adapter, dependency file or Workflow select the full catalog.

## Artifacts and states

- `summary.json` / `summary.md`: timestamp, selection, version, threshold, status, package-content SHA-256 and native report locations.
- `skills/{lang}/{category}/{name}/skillevaluator-quality.{json,md}`: unmodified native dimensions, totals, grades, findings, rule provenance and publication evidence.
- Per-package `runner.log`: native CLI logs; every selected package is attempted even if another fails.

The runner checks up to 4 packages concurrently by default; `--workers` accepts 1–8. Each package has an isolated report directory and log. Summaries remain sorted by stable package path while the console reports completions as they happen. Higher concurrency uses more CPU and disk bandwidth.

`PASS` / `FAIL` describe only this static check. Timeout, version mismatch, missing reports or contradictory CLI/report verdicts are `BLOCKED`; empty selection is `SKIPPED`. Exit codes are 0 for PASS/SKIPPED, 1 for FAIL and 2 for BLOCKED. `--advisory` makes score failures exit 0 while retaining FAIL in reports; BLOCKED still exits 2. Security, Tier 2 and Tier 3 remain `NOT_RUN`; publication evidence remains `INCOMPLETE`.

Display raw EN/ZH scores separately. Do not infer a canonical total if a language or current-package report is missing. The current adapter generates no new canonical ranking and does not convert upstream A–F grades to legacy Stable/Beta bands.

## CI and follow-up tasks

`.github/workflows/skillevaluator.yml` checks changed packages on PRs and the full bilingual catalog on relevant main/develop pushes or manual dispatch. Actions summaries and report artifacts are retained for 14 days. Permissions are read-only; no models, hosted sites or PR comments are used. Initial CI is advisory to establish a baseline: score failures remain visible, execution/evidence failures still block. Review catalog findings and false positives before adopting strict score enforcement.

R03 becomes upstream static baseline and change-report review, dropping duplicate nine-dimensional point assignment. E06 retains current-package execution-evidence inventory. R02, R05, E03/E04 and EV-03 retain semantic, failure-attribution and artifact acceptance requirements. This integration does not mark those tasks complete. Registry `quality_score` remains historical nine-dimensional evidence; native reports are the source for new scores. Any future Registry display migration must update consumers explicitly rather than put four-dimensional data into the legacy nine-dimensional schema.

References: [scoring contract](../governance/QUALITY_SCORE_EVAL_CONTRACT_EN.md), [evaluation contract](../governance/SKILL_EVALUATION_CONTRACT_EN.md), [upstream scoring implementation](https://github.com/NVIDIA/SkillEvaluator/blob/v1.5.0/src/skillevaluator/validators/quality_score.py), [upstream defaults](https://github.com/NVIDIA/SkillEvaluator/blob/v1.5.0/src/skillevaluator/config/quality-default.yaml).
