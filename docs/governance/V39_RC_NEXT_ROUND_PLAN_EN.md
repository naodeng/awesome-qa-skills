<div align="right"><a href="./V39_RC_NEXT_ROUND_PLAN.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC Next-Round Work Plan (2026-12-02)

## 1. Current Baseline

> Overall stages and decision rules: [v3.9-RC Master Plan](V39_RC_MASTER_PLAN_EN.md).

| Item | Status |
| --- | ---: |
| Logical Skills / testing types / directories | 307 / 286 / 614 |
| Registry candidates | 254 |
| P0 | 64 / 64 added, 518 / 518 cases PASS |
| P1 added | 48 / 83 |
| P1 evaluated | 16 Skills / 96 cases PASS |
| P1 pending evaluation | 192 cases (wave 2: 96, wave 3: 96) |
| P1 not added | 35 UNKNOWN |
| `quality_score` | all `NOT_SCORED` |
| PR #54 | conflicts resolved, CI pending |

## 2. Workstreams and Priority

### W1 (P0) Finish evaluation: 192 pending cases

**Entry criteria**

- Provider quota recovered; run one Skill's zh/en targets at a time, sequentially.
- Confirm `429` no longer occurs repeatedly.

**Steps**

1. Run P1 wave 2: 16 Skills x zh/en x 3 cases = 96 cases.
2. Run P1 wave 3: 16 Skills x zh/en x 3 cases = 96 cases.
3. Command per Skill:
   `bash scripts/run_skill_eval.sh skills/<lang>/testing-types/<slug>/evals/eval.yaml`
4. Failure handling:
   - `429`: retry with backoff; never count ERROR as PASS.
   - token/case-sensitivity mismatches: fix fixture or tokens, then rerun.
   - real behavior defects: record the Skill defect; do not hide it by relaxing the case.
5. Backfill `docs/governance/data/v39-eval-readiness.json` and the Registry; only `execution=PASS` Skills may be marked `PASS`.

**Exit criteria**

- All 262 targets / 806 cases have an explicit result (PASS or recorded defect).
- Results doc and readiness numbers agree.
- `check_skills_quality.sh` passes.

### W2 (P1) Add the remaining 35 P1 Skills

Do a MATCH/NEW semantic review first, then add or enhance, in three groups:

1. **AI code and release (13)**: dependency review, refactoring verification, CI review, documentation validation, repository context, instruction quality, red teaming, risk, audit, supply chain, provider fallback, production failure, online evaluation.
2. **Release and reliability (9)**: shadow, canary, latency/cost tradeoff, model routing, service reliability, event-driven testing, message semantics, eventual consistency, message schema evolution.
3. **Data and mobile (13)**: mobile lifecycle/network/upgrade/deeplink, Kubernetes release, infrastructure change, configuration drift, service mesh, delegation testing, Text-to-SQL, etc.

**Exit criteria**

- All 83 P1 have a final decision (NEW / ENHANCE / MERGE / REJECT), not all new.
- Every new package is registered; `eval_execution=NOT_RUN` until actually run.
- Gate passes.

### W3 (P1) Quality Calibration

1. Repeat the 614 passing cases twice and publish a flaky list.
2. Manually sample judge negations, casing, and long outputs; record misjudgment rates.
3. Review batch-added P1 packages item by item for duplicate capabilities.
4. Upgrade `quality_score` from `NOT_SCORED` only when nine-dimension evidence exists.

**Exit criteria**

- A repeat-run stability report exists; a single PASS is not a quality conclusion.
- Judge calibration has sampling and agreement data.
- `quality_score` has traceable nine-dimension evidence.

### W4 PR and Release

1. Wait for PR #54 quality/plugin CI.
2. Address new Codex or human review findings.
3. Merge to `main` and update release notes.
4. Do not merge unevaluated PASS claims.

## 3. Dependencies and Risks

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Provider rate limit | interrupted evaluation, incomplete results | sequential/low concurrency, backoff retry, no fake PASS |
| Batch-added quality | duplicate capabilities, shallow content | semantic review in W2, sampling in W3 |
| Rule-based judge | false positives/negatives | stable tokens + fixtures + calibration |
| Large PR | hard review | explain by W1-W3 batches, keep evidence docs |

## 4. Evidence Entry Points

- Closeout: [2026-12-01-explore-round-closeout](../reviews/2026-12-01-explore-round-closeout_EN.md)
- Results: [2026-11-30-v3.9-rc-eval-results](../reviews/2026-11-30-v3.9-rc-eval-results_EN.md)
- Machine-readable: [v39-eval-readiness.json](data/v39-eval-readiness.json)
- Candidate reconciliation: [v39-candidate-reconciliation.json](data/v39-candidate-reconciliation.json)
- PR: https://github.com/naodeng/awesome-qa-skills/pull/54

## 5. Recommended Order

`W1 finish evaluation` -> `W2 remaining 35 P1` -> `W3 quality calibration` -> `W4 merge/release`.

W1 is the only current blocker to trustworthy evaluation conclusions; W2 should not expand PASS claims before W1 is done.
