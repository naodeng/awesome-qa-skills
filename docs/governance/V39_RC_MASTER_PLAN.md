<div align="right"><strong>🇨🇳 中文</strong> | <a href="./V39_RC_MASTER_PLAN_EN.md">🇬🇧 English</a></div>

# v3.9-RC 总体计划（2026-12-02）

## 1. 总目标

把 341 个候选按“先对账、再评审、再新增/增强、再评测、最后评分发布”的顺序收敛为可发布的质量能力，而不是继续无边界扩充 Skill 数量。

完成定义：

1. 341 个候选都有最终结论：EXACT / ALIAS / NEW / ENHANCE / MERGE / REJECT / DEFER。
2. 所有新增或增强的 Skill 有可执行 Eval、登记与版本记录。
3. 评测结果与 `v39-eval-readiness.json` 一致；未执行不得标 PASS。
4. `quality_score` 有九维证据，不再是 `NOT_SCORED`。
5. PR 合并、发布说明与回滚边界明确。

## 2. 当前基线

| 项目 | 状态 |
| --- | ---: |
| 候选总数 | 341 |
| 已匹配（exact + alias） | 278 |
| UNKNOWN | 63（P1 35 / P2 16 / Unassigned 12） |
| 逻辑 Skill / 测试类型 / 目录 | 307 / 286 / 614 |
| Registry 候选 | 254 |
| P0 | 64 / 64 新增，518 / 518 用例 PASS |
| P1 新增 | 48 / 83 |
| P1 已评测 | 16 Skill / 96 用例 PASS |
| P1 待评测 | 192 用例 |
| P2 | 0 新增 |
| `quality_score` | 全部 `NOT_SCORED` |
| PR #54 | 冲突已解决，CI 待完成 |

## 3. 阶段计划

| 阶段 | 目标 | 状态 | 退出条件 |
| --- | --- | --- | --- |
| M0 治理与对账 | 341 候选六维对账、DAG、审批 | 完成 | 对账文档、M0 closeout、无环 DAG |
| M1 首批能力 | 需求/测试义务/Oracle/假测试等 | 完成 | 首批 Skill + Eval |
| M2 证据与修复链 | 执行证据、来源、完整性、分诊、修复 | 完成 | 修复链 Skill + Eval |
| M3 评估工程 | 策略、数据集、Judge、Harness、基线 | 完成 | 14 个评估工程 Skill |
| M4 Agent / LLM / RAG | Agent 评估、LLM 质量、RAG 评估 | 完成 | 对应 Skill 与 Eval |
| M5 P1 扩展 | 剩余 35 个 P1 与 192 个待评测用例 | 进行中 | P1 83/83 有结论；806 用例有结果 |
| M6 质量校准 | 重复运行、judge 校准、九维评分 | 未开始 | 稳定性报告 + 评分证据 |
| M7 发布 | 合并、release notes、回滚 | 未开始 | PR 合并 + 发布记录 |

## 4. 四条工作流

### W1 评测收尾（P0）

- 串行/低并发跑 P1 第二波 96 例、第三波 96 例。
- 429 退避重试；ERROR 不计 PASS。
- 回填 readiness 与 Registry。
- 退出：262 目标 / 806 用例全部有明确结果。

### W2 P1 剩余 35 个（P1）

- 先 MATCH/NEW 语义评审，再新增或增强。
- 分三组：AI 代码与发布 13、发布与可靠性 9、数据与移动 13。
- 退出：83/83 有最终决策；新增包全部登记；`eval_execution=NOT_RUN` 直到实际跑过。

### W3 质量校准（P1）

- 614 个已 PASS 用例重复 2 次，输出 flaky 清单。
- Judge 否定/大小写/长输出人工抽检。
- P1 批量包逐项语义评审，清理重复能力。
- 退出：稳定性报告、judge 一致性数据、九维评分证据。

### W4 PR 与发布（P0）

- 等 CI，处理 review，合并 `main`。
- 发布说明写清已评测/未评测边界。
- 退出：PR 合并、发布记录、回滚方案。

## 5. 决策规则

1. **MATCH-first**：先查现有 Skill，只有明确新增价值才建新目录。
2. **无证据不 PASS**：不在 readiness 里的 Skill 不得写 `eval_execution=PASS`。
3. **批量不等于完成**：并行生成的 P1 包必须逐项语义评审。
4. **单次不等于稳定**：重复运行与 judge 校准前，不升级 `quality_score`。
5. **范围冻结**：M5 完成前不再无评审地扩大新增范围。

## 6. 依赖与风险

| 风险 | 影响 | 处理 |
| --- | --- | --- |
| Provider rate limit | 评测中断 | 串行/低并发、退避、保留 ERROR 记录 |
| 批量新增质量 | 重复与浅层内容 | W2 评审、W3 抽检 |
| 规则 judge 误判 | 假阳性/假阴性 | 稳定 token + fixture + 人工校准 |
| PR 体积大 | review 困难 | 按 W1–W4 分批说明与证据链接 |
| 评分证据不足 | 无法发布 | 九维评分未达标不合并 |

## 7. 证据入口

- 总收尾：[2026-12-01-explore-round-closeout](../reviews/2026-12-01-explore-round-closeout.md)
- 候选对账：[2026-11-30-v3.9-rc-candidate-reconciliation](../reviews/2026-11-30-v3.9-rc-candidate-reconciliation.md)
- M0 关闭：[2026-11-30-v3.9-rc-m0-closeout](../reviews/2026-11-30-v3.9-rc-m0-closeout.md)
- 评测结果：[2026-11-30-v3.9-rc-eval-results](../reviews/2026-11-30-v3.9-rc-eval-results.md)
- 下一轮执行计划：[V39_RC_NEXT_ROUND_PLAN](V39_RC_NEXT_ROUND_PLAN.md)
- 机器可读：[v39-eval-readiness.json](data/v39-eval-readiness.json)
- 候选状态：[v39-candidate-reconciliation.json](data/v39-candidate-reconciliation.json)
- PR：https://github.com/naodeng/awesome-qa-skills/pull/54

## 8. 建议执行顺序

`W1 评测收尾` → `W2 剩余 35 个 P1` → `W3 质量校准` → `W4 合并发布`。

W1 是当前唯一阻塞“评测结论可信”的事项；在 W1 完成前，不应继续扩大 PASS 声明。
