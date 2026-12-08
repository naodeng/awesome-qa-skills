<div align="right"><strong>🇨🇳 中文</strong> | <a href="./V39_RC_MASTER_PLAN_EN.md">🇬🇧 English</a></div>

# v3.9-RC 总体计划（2026-12-08）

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
| 已匹配（exact + alias） | 301（exact 266 + alias 35；结构对账仍不等于语义批准） |
| UNKNOWN | 40（P1 12 / P2 16 / Unassigned 12） |
| 当前工作树复核 | 2026-12-07：341 候选；P0 UNKNOWN 为 0；P1 UNKNOWN 12 均已记录为 DEFER |
| 逻辑 Skill / 测试类型 / 目录 | 307 / 286 / 614 |
| Registry 候选 | 289 |
| P0 Eval 当前包证据 | 164 / 164 targets、508 / 508 cases PASS |
| P1 新增 | 48 / 83 |
| P1 Eval 当前包证据 | 96 / 96 targets、288 / 288 cases PASS |
| P1 候选语义决策 | 34 / 34 完成：MATCH 14 / MERGE 8 / DEFER 12 |
| P1 待重跑 | 0 targets / 0 cases |
| P2 | 0 新增 |
| P2 Eval 当前包证据 | 2 / 2 targets、10 / 10 cases PASS |
| `quality_score` | 全部 `NOT_SCORED` |
| PR #54 | Open / mergeable；远端 head `20bb654b` 的 5 项 checks 均成功（2026-12-08）；本地仍有未推送提交，不在这些 checks 覆盖范围内 |

## 3. 阶段计划

| 阶段 | 目标 | 状态 | 退出条件 |
| --- | --- | --- | --- |
| M0 治理与对账 | 341 候选结构对账、DAG、审批记录 | 部分完成 | M0-01/02/04/06/07 已记录；M0-03/05 仍开放 |
| M1 首批能力 | 需求/测试义务/Oracle/假测试等 | 完成 | 首批 Skill + Eval |
| M2 证据与修复链 | 执行证据、来源、完整性、分诊、修复 | 完成 | 修复链 Skill + Eval |
| M3 评估工程 | 策略、数据集、Judge、Harness、基线 | 完成 | 14 个评估工程 Skill |
| M4 Agent / LLM / RAG | Agent 评估、LLM 质量、RAG 评估 | 完成 | 对应 Skill 与 Eval |
| M5 P1 候选收敛 | W1 当前包审计 262 / 262 targets PASS；W2 34 / 34 项决策完成；QA-115 v1.1.4 双语完整套件结果仍不完整 | 进行中 | 在 v1.1.4 当前包哈希上完成双语完整套件并分别记录两侧结果 |
| M6 质量校准 | 重复运行、judge 校准、九维评分 | 进行中（W3 两轮重复未完成） | 完成两轮稳定性报告、人工 judge 校准 + 评分证据 |
| M7 发布 | 合并、release notes、回滚 | 未开始 | PR 合并 + 发布记录 |

## 4. 四条工作流

### W1 评测收尾（P0）

- 串行/低并发跑 P1 第二波 96 例、第三波 96 例。
- 429 退避重试；ERROR 不计 PASS。
- 回填 readiness 与 Registry。
- 2026-12-08 严格当前包审计：262/262 targets、806/806 cases 有效 PASS；P0 164/164 targets、508/508 cases，P1 96/96 targets、288/288 cases，P2 2/2 targets、10/10 cases 均通过。此次重验 5 个双语 P0 Skill（10 个 targets / 36 个 cases），均通过当前包哈希、完整 case ID、前后指纹和 raw report 校验。
- 只有 `skill_package_sha256`、完整 case ID 集合及前后指纹都匹配的 manifest 才计入当前 PASS；旧包 PASS 不再计入。

### W2 剩余 34 个 UNKNOWN P1 候选（不等于新增 34 个 Skill）

- 每个候选先与现有 Skill 做 MATCH / ENHANCE / MERGE / REJECT / DEFER 语义评审；若结论为 NEW，须对该候选单独确认范围。UNKNOWN 只表示当前没有匹配证据，不自动成为新增批准。
- 本轮将 QA-115 `ai-generated-dependency-review` 评为 ENHANCE，并增强现有双语 `ai-generated-code-review`（当前 1.1.4），避免重叠目录。v1.1.2 双语完整套件 with-skill 各 6/8 PASS；v1.1.3 双语全套分别为 EN 7 PASS/1 ERROR、ZH 5 PASS/1 字面 gate FAIL/2 ERROR，原因包括 Codex 后端超时。修正成功用例断言后，v1.1.4 双语 `basic-success` 定向运行中 with-skill 和 no-skill 各 1/1 PASS。随后基于当前包哈希尝试双语八例全套：EN 目标 7 PASS/1 ERROR、对照 2 PASS/6 FAIL；ZH 目标 4 PASS/4 ERROR、对照 1 PASS/2 FAIL/5 ERROR，两个 manifest 均为 ERROR。12-08 两次英文 `edge-risk-boundary` 当前哈希 180 秒重跑两臂均 ERROR；随后一次 `basic-success` with-skill PASS、no-skill judge ERROR。临时 300 秒 with-skill 实验保存了 edge-risk 答案且静态 gate 通过，但 case 用时 245,441 ms、judge 54,327 ms 后仍耗尽 deadline，无语义评分。此证据说明该 workload 超过 180 秒，并非 Codex 完全没有输出；仍不能区分任务耗时与服务延迟。该运行使用内置 `codex`，不证明或复现 #263 的 custom-engine 问题。EN 6 个、ZH 2 个 no-skill FAIL 均由 `expect.must_contain` 静态 gate 阻断，semantic judge 未运行；不代表语义 FAIL 或目标 Skill 失败。Registry 保持 `INSUFFICIENT_EVIDENCE`；稳定后仅重跑其余 ERROR arms，并给该 case 留出足够 judge 时间。详见[QA-115 Eval 报告](../reviews/2026-12-07-v39-qa115-dependency-eval.md)。
- 候选按容量分组：AI 代码与发布 12、发布与可靠性 10、数据与移动 12；分组不是批准优先级。
- 2026-12-05 已完成这 34 项：MATCH 14、MERGE 8、DEFER 12；无候选达到 NEW/ENHANCE 门槛。12 个 DEFER 是已记录的设计缺口决策，不是未评审项。详见[逐项语义复核报告](../reviews/2026-12-05-v39-rc-p1-unknown-semantic-review.md)。
- 退出：83/83 有逐项结论；新增或增强仅在对应范围获准后实施；新增包登记完整，`eval_execution=NOT_RUN` 直到实际评测。

### W3 质量校准（P1）

- W1 在 2026-12-08 再次恢复到当前包 806/806 PASS。W3 两轮复跑仍未完成，原始统计和 10 个观察 FAIL 见[稳定性抽样记录](../reviews/2026-12-07-v39-w3-stability-sampling.md)。那 10 个 FAIL 与本次更新的 5 个双语 P0 Skill 属于旧包哈希；本次 36 个当前包用例全 PASS，但只是新包基线，不是 W3 重复。此前唯一完整的英文 `test-result-provenance-review` 重复也因包哈希更新失效；当前没有目标完成两轮当前哈希重复。
- Judge 否定/大小写/长输出人工抽检。
- P1 批量包逐项语义评审，清理重复能力。
- 已完成：48 个 P1 Skill 能力边界复核，没有需要合并或删除的重复项；这不是运行效果或九维评分结论，详见[复核报告](../reviews/2026-12-06-v39-p1-capability-overlap-review.md)。
- 已完成：三组双语总体判定脚本 grader 共 48 次确定性探针，0 次偏差；不代表模型语义误判率，详见[校准报告](../reviews/2026-12-06-v39-script-grader-calibration.md)。
- W3 尚未退出：全量稳定性抽样、judge 人工一致性数据和九维评分证据仍缺。
- QA-115 的三例定向 Eval 与 W3 证据分开统计，不计入 W1 262 targets / 806 cases。

### W4 PR 与发布（P0）

- 等 CI，处理 review，合并 `main`。
- 发布说明写清已评测/未评测边界。
- 退出：PR 合并、发布记录、回滚方案。
- 2026-12-08 核对：PR #54 无未解决 inline review threads；5 项成功 checks 只对应远端 head `20bb654b`，不覆盖本地未推送提交。本轮工作继续在 `explore`；推送、合并与发布仍属于后续阶段。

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
- QA-115 定向 Eval：[2026-12-07-v39-qa115-dependency-eval](../reviews/2026-12-07-v39-qa115-dependency-eval.md)
- 下一轮执行计划：[V39_RC_NEXT_ROUND_PLAN](V39_RC_NEXT_ROUND_PLAN.md)
- 机器可读：[v39-eval-readiness.json](data/v39-eval-readiness.json)
- 候选状态：[v39-candidate-reconciliation.json](data/v39-candidate-reconciliation.json)（2026-12-05 对账，包含 34 项 W2 决策）
- PR：https://github.com/naodeng/awesome-qa-skills/pull/54

## 8. 建议执行顺序

`W1 当前包 Eval 证据修复（已完成）` → `W2 34 项语义决策（已完成）` → `QA-115 v1.1.4 双语全套已尝试（ERROR arms 待重跑；对照 FAIL 为静态 gate 短路）` → `W3 质量校准（进行中；当前哈希重复与 judge 校准待完成）` → `W4 PR 准备`。

W1 的 262 个 targets、806 个 cases 于 2026-12-08 通过严格当前包审计，其中 5 个双语 P0 Skill 的 10 个目标 / 36 个用例已按新哈希全量复跑。W2 的 34 项语义决策已完成。QA-115 v1.1.4 当前哈希双语全套均已尝试，EN manifest 为 9 PASS/6 FAIL/1 ERROR、ZH 为 5 PASS/2 FAIL/9 ERROR；全套均为 ERROR。12-08 英文 `edge-risk-boundary` 两次 180 秒重跑双臂均 ERROR；短 `basic-success` 仅 with-skill PASS，no-skill judge 超时；临时 300 秒 with-skill edge-risk 实验已保存答案，但 judge 用尽 deadline，没有语义评分。此结果说明 case 流程耗时超过 180 秒，但不判定是服务延迟还是任务耗时，也不支持把内置 Codex 归因于 #263 的 custom-engine 缺陷。EN 6 个、ZH 2 个 no-skill FAIL 均为静态 gate 短路，语义 judge 未运行。Registry 保持 `INSUFFICIENT_EVIDENCE`；稳定后只重跑剩余 ERROR arms，并为该 case 留足 judge 时间。W3 首轮原始复跑包含 10 个 FAIL 和 753 个 ERROR，第二轮有 3 个 PASS、425 个 ERROR、378 个无结果（含 12 个无 case 输出的 `RUNNING` manifest）；这两轮的 10 个旧包 FAIL 不能作为 5 个更新后 Skill 的当前重复证据。旧的英文 `test-result-provenance-review` 3/3 重复也已被新包哈希取代；两轮 W3 重复、人工 judge 校准及九维评分仍未完成。未复核的 DEFER 不构成新增批准，且不提升 `quality_score`。

当前匹配状态可在仓库根目录用 `python3 scripts/reconcile_v39_candidates.py --output /tmp/v39-candidate-reconciliation-current.json` 重算。该输出只证明文件结构与名称匹配，不形成语义结论或候选批准。
