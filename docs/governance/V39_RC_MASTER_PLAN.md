<div align="right"><strong>🇨🇳 中文</strong> | <a href="./V39_RC_MASTER_PLAN_EN.md">🇬🇧 English</a></div>

# v3.9-RC 总体计划

**2026-12-15 · 暂缓发布。** [PR #54](https://github.com/naodeng/awesome-qa-skills/pull/54) 从 `explore` 指向 `main`。本期范围见[收口清单](V39_RC_NEXT_ROUND_PLAN.md)，剩余工作见[后续一期计划](V39_RC_FOLLOWUP_PLAN.md)。

**12 月 15 日 W1 更新。** v1.0.4 双语成功用例均缺判定与控制令牌。离线用例现明确指定 Skill 和输出格式，未提供答案。Codex（`gpt-6-luna`）在 v1.0.5 中英文各单轮通过 4/4，成功用例的完整判定行已核实。当前 W1 全套覆盖 2/262 个目标、8/812 例，其余 260 个目标仍缺当前全套证据。[范围审计](data/v39-w1-scope-audit.json)核对了 262 个目标的 264 份历史清单，含 QA-076 每种语言的两次分批运行。新增 6 个用例 ID，无移除。W3 仍暂停。

## 范围与决策

[Registry](skill-governance-registry.yaml) 收录 307 个 canonical Skill，其中测试类型 286 个，共 614 个语言包。Registry 的 289 条候选记录与[来源对账](data/v39-candidate-reconciliation.json)的 341 个候选统计范围不同。12 月 7 日名称复核得到 266 个精确匹配、35 个别名和 40 个 UNKNOWN。名称匹配不能替代语义评审。扩展范围前先核对已有能力，记录决策后再实施。

| 里程碑 | 状态 | 证据或退出条件 |
| --- | --- | --- |
| M0 治理与对账 | 部分完成 | M0-01/02/04/05/06/07 已记录，M0-03 仍开放。见 [M0 证据补充](../reviews/2026-12-15-v39-m0-evidence-followup.md)。 |
| M1–M4 能力交付 | 完成 | 首批测试能力、证据与修复链、评估工程、Agent/LLM/RAG 包及 Eval 已交付。见[版本历史](SKILL_VERSION_HISTORY.md)。 |
| M5 候选收敛与 W1 | 部分完成 | P1 新增 48/83，QA-115 [并入现有能力](../reviews/2026-12-07-v39-qa115-dependency-eval.md)。[剩余 34 项](../reviews/2026-12-05-v39-rc-p1-unknown-semantic-review.md)已判定为 14 MATCH、8 MERGE、12 DEFER。W1 仍缺当前包证据。 |
| M6 质量校准 | 进行中 | 已记录静态评分和人工自述校准结果，当前包运行覆盖不足。 |
| M7 发布 | 待执行 | 核对最新提交的 CI 和审查结果，再记录合并、发布说明与回滚点。 |

## 如何解读证据

- **设计质量。** 307 项取 EN/ZH 较低静态总分，范围为 80–95。全部保留 `PARTIALLY_SCORED`，未赋正式等级。见[评分契约](QUALITY_SCORE_EVAL_CONTRACT.md)、[全量评分](../reviews/2026-12-14-v39-quality-score-final.md)和[最后 5 对修复记录](../reviews/2026-12-15-v39-canonical-score-followup.md)。
- **历史运行。** [W1 readiness](data/v39-eval-readiness.json) 的 806 例有 804 PASS、2 FAIL。独立统计的 [W3 审计](../reviews/2026-12-07-v39-w3-stability-sampling.md)有 692 个仅 PASS、113 个仅 FAIL、1 个冲突。EN `production-trace-to-eval/basic-success` 的两条结果输入指纹不同，均保留。
- **当前包。** 修改后 262 个 readiness 哈希均已失效。相同目录现声明 812 个用例，差额来自 3 对双语包新增的 6 例。10 个[定向检查](../reviews/2026-12-15-v39-canonical-focused-eval.json)各通过一次，不能证明全套覆盖或稳定性。
- **人工校准。** [署名提交](../reviews/2026-12-15-v39-judge-human-submission.md)按自述达标，60 个 case ID 共 61 条输出，一致 57/61、κ 0.8691、边界一致 20/20。判定及理由与此前 Agent 表全部相同，初始盲审时序未经独立核实。统计仅适用于冻结样本。

## 历史记录

按日期追溯决策可查看[整理前的总体计划](https://github.com/naodeng/awesome-qa-skills/blob/e06bb96a4a1b006914c824195385940f3ff47fc0/docs/governance/V39_RC_MASTER_PLAN.md)。逐次运行见 [W3 日志](../reviews/2026-12-07-v39-w3-stability-sampling.md)。双轮统计仅作历史参考，每个用例有一次有效终态即可计入覆盖。
