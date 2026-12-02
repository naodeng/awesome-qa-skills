<div align="right"><strong>🇨🇳 中文</strong> | <a href="./V39_RC_NEXT_ROUND_PLAN_EN.md">🇬🇧 English</a></div>

# v3.9-RC 下一轮工作计划（2026-12-02）

## 1. 当前基线

> 总体阶段与决策规则见 [v3.9-RC 总体计划](V39_RC_MASTER_PLAN.md)。

| 项目 | 状态 |
| --- | ---: |
| 逻辑 Skill / 测试类型 / 目录 | 307 / 286 / 614 |
| Registry 候选 | 254 |
| P0 | 64 / 64 新增，518 / 518 用例 PASS |
| P1 新增 | 48 / 83 |
| P1 已评测 | 16 Skill / 96 用例 PASS |
| P1 待评测 | 192 用例（第二波 96 + 第三波 96） |
| P1 未新增 | 35 个 UNKNOWN |
| `quality_score` | 全部 `NOT_SCORED` |
| PR #54 | 冲突已解决，CI 待完成 |

## 2. 工作流与优先级

### W1（P0）评测收尾：192 个待跑用例

**入口条件**

- Provider 配额恢复；单次只跑 1 个 Skill 的中/英两个目标，串行执行。
- 先确认 `429` 不再连续出现。

**步骤**

1. 跑 P1 第二波 16 个 Skill × 中英 × 3 例 = 96 例：
   `test-environment-readiness-review`、`ai-test-generation-benchmarking`、`agent-human-handoff-testing`、`agent-environment-grounding-evaluation`、`agent-delegation-evaluation`、`multi-agent-coordination-testing`、`multi-agent-conflict-detection`、`multi-agent-state-consistency-testing`、`multi-agent-error-propagation-testing`、`multi-agent-responsibility-tracing`、`evaluation-dataset-contamination-detection`、`evaluation-dataset-versioning`、`synthetic-evaluation-data-generation`、`evaluation-edge-case-discovery`、`human-judge-agreement-analysis`、`multi-judge-evaluation`。
2. 跑 P1 第三波 16 个 Skill × 中英 × 3 例 = 96 例。
3. 每个 Skill 用：
   `bash scripts/run_skill_eval.sh skills/<lang>/testing-types/<slug>/evals/eval.yaml`
4. 失败处理：
   - `429`：指数退避后重试，不把 ERROR 写成 PASS。
   - token/大小写误判：先修 fixture 或 token，再重跑。
   - 真实行为缺陷：记录 Skill 缺陷，不以改用例掩盖。
5. 回填 `docs/governance/data/v39-eval-readiness.json` 与 Registry；只有 `execution=PASS` 的 Skill 才能标 `PASS`。

**退出条件**

- 262 个目标 / 806 个用例全部有明确结果（PASS 或已记录的缺陷）。
- `docs/reviews/2026-11-30-v3.9-rc-eval-results*` 与 readiness 数字一致。
- `check_skills_quality.sh` 通过。

### W2（P1）剩余 35 个 P1 新增

按主题分 3 批，每批先做 MATCH/NEW 语义评审，再决定新增或增强：

1. **AI 代码与发布（13）**：依赖审查、重构验证、CI 审查、文档验证、仓库上下文、指令质量、红队、风险、审计、供应链、Provider 回退、生产失败、在线评估。
2. **发布与可靠性（9）**：Shadow、Canary、延迟/成本权衡、模型路由、服务可靠性、事件驱动、消息语义、最终一致性、消息 schema 演进。
3. **数据与移动（13）**：移动生命周期/网络/升级/深链、K8s 发布、基础设施变更、配置漂移、Service Mesh、Agent 委派测试、Text-to-SQL 等。

**退出条件**

- 83 / 83 P1 有最终结论（NEW / ENHANCE / MERGE / REJECT），不是全部新建。
- 新增包全部登记 Registry、Catalog、版本历史，`eval_execution=NOT_RUN` 直到实际跑过。
- 门禁通过。

### W3（P1）质量校准

1. 对已 PASS 的 614 例重复运行 2 次，输出 flaky 清单。
2. 对 judge 的否定、大小写、长输出做人工抽检，记录误判率。
3. 对 P1 批量新增包逐项语义评审，清除重复能力。
4. 满足九维评分证据后，才把 `quality_score` 从 `NOT_SCORED` 升级。

**退出条件**

- 重复运行有稳定性报告，不以单次 PASS 作为质量结论。
- judge 校准有抽样与一致性数据。
- `quality_score` 有可追溯的九维证据。

### W4 PR 与发布

1. 等 PR #54 的 quality/plugin CI 完成。
2. 处理 Codex 或人工 review 的新 finding。
3. 合并到 `main`，更新 release notes。
4. 不合入未评测的 PASS 声明。

## 3. 依赖与风险

| 风险 | 影响 | 处理 |
| --- | --- | --- |
| Provider rate limit | 评测中断、结果不完整 | 串行/低并发、退避重试、不伪造 PASS |
| 批量新增质量 | 重复能力、浅层内容 | W2 先语义评审，W3 逐项抽检 |
| 规则 judge 误判 | 假阴性/假阳性 | 稳定 token + fixture + 人工校准 |
| PR 体积大 | review 困难 | 按 W1–W3 分批说明，保留 evidence 文档 |

## 4. 证据入口

- 收尾报告：[2026-12-01-explore-round-closeout](../reviews/2026-12-01-explore-round-closeout.md)
- 评测结果：[2026-11-30-v3.9-rc-eval-results](../reviews/2026-11-30-v3.9-rc-eval-results.md)
- 机器可读：[v39-eval-readiness.json](data/v39-eval-readiness.json)
- 候选对账：[v39-candidate-reconciliation.json](data/v39-candidate-reconciliation.json)
- PR：https://github.com/naodeng/awesome-qa-skills/pull/54

## 5. 建议执行顺序

`W1 评测收尾` → `W2 P1 剩余 35` → `W3 质量校准` → `W4 合并发布`。

W1 是当前唯一阻塞“评测结论可信”的事项；W2 不应在 W1 完成前继续扩大 PASS 声明。
