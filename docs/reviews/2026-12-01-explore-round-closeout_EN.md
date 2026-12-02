<div align="right"><a href="./2026-12-01-explore-round-closeout.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC Explore Round Closeout (2026-12-01)

## 1. Conclusion

This round completed the P0 Skills and their evaluation. P1 has three skill waves added, but only wave 1 has been evaluated. The remaining P1 Skills and 192 pending cases move to the next round.

| Item | Result |
| --- | ---: |
| P0 candidates | 64 / 64 added |
| P0 evaluation | 166 / 166 targets, 518 / 518 cases PASS |
| P1 additions | 48 / 83 (3 waves x 16) |
| P1 evaluated | 16 Skills / 96 cases PASS |
| P1 pending evaluation | 192 cases (wave 2: 96, wave 3: 96) |
| P1 not added | 35 UNKNOWN |

## 2. Current Scale

| Metric | Value |
| --- | ---: |
| Logical Skills | 306 |
| Testing types | 285 |
| Directories | 612 |
| Registry candidates | 254 |
| `discover-testing` | 306, version `2.2.0` |

## 3. Evaluation Evidence

- Unified result: [v3.9-RC Eval Results](2026-11-30-v3.9-rc-eval-results_EN.md)
- Evidence status: [Eval Evidence Readiness](2026-11-30-v3.9-rc-evidence-readiness_EN.md)
- Machine-readable: [v39-eval-readiness.json](../governance/data/v39-eval-readiness.json)
- Raw runs: `.skill-up-workspaces/<skill>/runs/<run_id>/` (gitignored)

Readiness is `PASS_WITH_PENDING`: 198 targets / 614 cases executed and passing, with 192 cases pending.

## 4. Blockers and Limits

1. **Provider rate limit**: P1 wave 2 (96 cases) hit HTTP 429 at both 8 and 4 concurrency. The batches were stopped and ERRORs were not counted as PASS.
2. **Single run**: every PASS is a single run; a few cases passed on focused reruns.
3. **Rule-based judge**: case-sensitive token matching can still misjudge; stable tokens and fixture revisions reduced it.
4. **Batch-added quality**: the 48 P1 packages were generated in parallel and have not been reviewed item by item; every `quality_score` remains `NOT_SCORED`.
5. **35 P1 Skills remain**: not added and not registered.

## 5. Commits

- `585edbd0` — complete the 518-case P0 evaluation
- `5e2e4b5c` — P1 wave 1 (16 Skills)
- `46700e08` — P1 wave 2 (16 Skills)
- `8dd4de47` — P1 wave 1, 96 cases PASS
- `d06a136e` — P1 wave 3 (16 Skills)

## 6. Suggested Next Round

The full plan is in [v3.9-RC Next-Round Work Plan](../governance/V39_RC_NEXT_ROUND_PLAN_EN.md).

1. After quota recovers, run P1 wave 2's 96 cases sequentially at low concurrency.
2. Run P1 wave 3's 96 cases.
3. Add the remaining 35 P1 Skills with item-level semantic review.
4. Repeat the 806 cases and calibrate judges before upgrading `quality_score`.

## 7. Boundary Statement

This report records what was executed. It does not present unrun cases, rate-limit ERRORs, or batch-generated packages as validated quality. P0/P1 PASS results are single runs on revised cases, not business correctness or production reliability.
