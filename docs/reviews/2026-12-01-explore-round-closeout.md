<div align="right"><strong>🇨🇳 中文</strong> | <a href="./2026-12-01-explore-round-closeout_EN.md">🇬🇧 English</a></div>

# v3.9-RC Explore 轮次收尾（2026-12-01）

## 1. 本轮结论

本轮的 P0 技能新增与评测已完成；P1 完成前三波新增，但评测只完成了第一波。剩余 P1 技能和 192 个待跑用例留到下一轮。

| 项目 | 结果 |
| --- | ---: |
| P0 候选 | 64 / 64 新增 |
| P0 评测 | 166 / 166 目标，518 / 518 用例 PASS |
| P1 新增 | 48 / 83（3 波 × 16） |
| P1 已评测 | 16 个 Skill / 96 用例 PASS |
| P1 待评测 | 192 用例（第二波 96 + 第三波 96） |
| P1 未新增 | 35 个 UNKNOWN |

## 2. 当前规模

| 指标 | 数值 |
| --- | ---: |
| 逻辑 Skill | 306 |
| 测试类型 | 285 |
| 目录 | 612 |
| Registry 候选 | 254 |
| `discover-testing` | 306，版本 `2.2.0` |

## 3. 评测证据

- 统一结果：[v3.9-RC Eval 结果](2026-11-30-v3.9-rc-eval-results.md)
- 证据状态：[Eval 证据就绪](2026-11-30-v3.9-rc-evidence-readiness.md)
- 机器可读：[v39-eval-readiness.json](../governance/data/v39-eval-readiness.json)
- 原始 run：`.skill-up-workspaces/<skill>/runs/<run_id>/`（gitignored）

Readiness 当前为 `PASS_WITH_PENDING`：198 个目标 / 614 用例已执行并通过，192 用例待跑。

## 4. 阻塞与限制

1. **Provider rate limit**：P1 第二波 96 例在 8 并发和 4 并发下均出现 429；已停止批次，未把 ERROR 计为 PASS。
2. **单次运行**：所有 PASS 来自单次运行；少量用例经过定向重跑。
3. **规则 judge**：大小写/token 匹配仍会产生误判，已通过稳定 token 和 fixture 修订降低。
4. **批量新增质量**：P1 48 个包为并行生成，尚未逐项语义评审；`quality_score` 全部为 `NOT_SCORED`。
5. **P1 剩余 35 个**：未新增，未登记。

## 5. 提交记录

- `585edbd0` — 518 用例 P0 评测完成
- `5e2e4b5c` — P1 第一波 16 个
- `46700e08` — P1 第二波 16 个
- `8dd4de47` — P1 第一波 96 例 PASS
- `d06a136e` — P1 第三波 16 个

## 6. 下一轮建议顺序

完整计划见 [v3.9-RC 下一轮工作计划](../governance/V39_RC_NEXT_ROUND_PLAN.md)。

1. 配额恢复后按低并发顺序跑 P1 第二波 96 例。
2. 跑 P1 第三波 96 例。
3. 新增剩余 35 个 P1，并逐项做语义评审。
4. 对 806 个用例做重复运行与 judge 人工校准，再考虑升级 `quality_score`。

## 7. 边界声明

本报告只描述已执行的事实；没有把未跑用例、限流 ERROR 或批量生成包写成已验证质量。P0/P1 的 PASS 是修订后用例上的单次结果，不等于业务正确性或生产可靠性。
