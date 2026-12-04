<div align="right"><strong>🇨🇳 中文</strong> | <a href="./V39_RC_MASTER_PLAN_EN.md">🇬🇧 English</a></div>

# v3.9-RC 总体计划（2026-12-04）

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
| 已匹配（exact + alias） | 279（exact 266 + alias 13；仅结构证据，不等同语义结论） |
| UNKNOWN | 62（P1 34 / P2 16 / Unassigned 12） |
| 当前工作树复核 | 2026-12-02：341 候选；P0 UNKNOWN 为 0；P1 UNKNOWN 为 34 |
| 逻辑 Skill / 测试类型 / 目录 | 307 / 286 / 614 |
| Registry 候选 | 255 |
| P0 | 64 / 64 新增，518 / 518 用例 PASS |
| P1 新增 | 48 / 83 |
| P1 已评测 | 42 Skill / 252 用例 PASS |
| P1 待评测 | 36 用例 |
| P2 | 0 新增 |
| `quality_score` | 全部 `NOT_SCORED` |
| PR #54 | Open / mergeable；当前 CI 状态未核实 |

## 3. 阶段计划

| 阶段 | 目标 | 状态 | 退出条件 |
| --- | --- | --- | --- |
| M0 治理与对账 | 341 候选结构对账、DAG、审批记录 | 部分完成 | M0-01/02/04/06/07 已记录；M0-03/05 仍开放 |
| M1 首批能力 | 需求/测试义务/Oracle/假测试等 | 完成 | 首批 Skill + Eval |
| M2 证据与修复链 | 执行证据、来源、完整性、分诊、修复 | 完成 | 修复链 Skill + Eval |
| M3 评估工程 | 策略、数据集、Judge、Harness、基线 | 完成 | 14 个评估工程 Skill |
| M4 Agent / LLM / RAG | Agent 评估、LLM 质量、RAG 评估 | 完成 | 对应 Skill 与 Eval |
| M5 P1 候选收敛 | 剩余 34 个 UNKNOWN P1 候选与 36 个待评测用例 | 进行中 | P1 83/83 有逐项结论；806 用例有明确结果 |
| M6 质量校准 | 重复运行、judge 校准、九维评分 | 未开始 | 稳定性报告 + 评分证据 |
| M7 发布 | 合并、release notes、回滚 | 未开始 | PR 合并 + 发布记录 |

## 4. 四条工作流

### W1 评测收尾（P0）

- 串行/低并发跑 P1 第二波 96 例、第三波 96 例。
- 429 退避重试；ERROR 不计 PASS。
- 回填 readiness 与 Registry。
- 退出：262 目标 / 806 用例全部有明确结果。

### W2 剩余 34 个 UNKNOWN P1 候选（不等于新增 34 个 Skill）

- 每个候选先与现有 Skill 做 MATCH / ENHANCE / MERGE / REJECT / DEFER 语义评审；若结论为 NEW，须对该候选单独确认范围。UNKNOWN 只表示当前没有匹配证据，不自动成为新增批准。
- 本轮已将 QA-115 `ai-generated-dependency-review` 逐项评为 ENHANCE，并增强现有双语 `ai-generated-code-review`（1.1.0），避免重叠目录；`bash scripts/check_skills_quality.sh` PASS（421 个单测通过），模型 Eval 仍为 NOT_RUN。
- 候选按容量分组：AI 代码与发布 12、发布与可靠性 10、数据与移动 12；分组不是批准优先级。
- 退出：83/83 有逐项结论；新增或增强仅在对应范围获准后实施；新增包登记完整，`eval_execution=NOT_RUN` 直到实际评测。

### W3 质量校准（P1）

- 614 个已 PASS 用例重复 2 次，输出 flaky 清单。
- Judge 否定/大小写/长输出人工抽检。
- P1 批量包逐项语义评审，清理重复能力。
- 退出：稳定性报告、judge 一致性数据、九维评分证据。

### W4 PR 与发布（P0）

- 等 CI，处理 review，合并 `main`。
- 发布说明写清已评测/未评测边界。
- 退出：PR 合并、发布记录、回滚方案。
- 本轮工作继续在 `explore`；合并与发布仍属于后续阶段。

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
- 候选状态：[v39-candidate-reconciliation.json](data/v39-candidate-reconciliation.json)（2026-11-30 快照；需用当前树重跑才是实时匹配状态）
- PR：https://github.com/naodeng/awesome-qa-skills/pull/54

## 8. 建议执行顺序

`W1 评测收尾` → `W2 剩余 34 个 UNKNOWN P1 候选逐项决策` → `W3 质量校准` → `W4 合并发布`。

W1 是当前唯一阻塞“评测结论可信”的事项；在 W1 完成前，不应继续扩大 PASS 声明。

当前匹配状态可在仓库根目录用 `python3 scripts/reconcile_v39_candidates.py --output /tmp/v39-candidate-reconciliation-current.json` 重算。该输出只证明文件结构与名称匹配，不形成语义结论或候选批准。
