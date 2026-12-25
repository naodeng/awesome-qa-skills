<div align="right"><strong>🇨🇳 中文</strong> | <a href="./QUALITY_SCORE_EVAL_CONTRACT_EN.md">🇬🇧 English</a></div>

# Quality Score 与最低 Eval 契约

历史背景：本契约曾规定九维 Quality Score 与 Eval 的最低工件要求；新静态评分以以下当前策略为准。Quality Score 衡量 Skill 包的设计质量，不代表运行效果、业务验收或发布批准。v3.9-RC 允许基于可复核的 Skill、Prompt、Eval 和文档证据做静态评分；缺少当前包运行证据时，`eval_execution` 仍保持 `NOT_RUN`，`quality_score` 最多为 `PARTIALLY_SCORED`，不得据此声称运行有效。

## 当前静态评分策略（2026-12-25）

新任务统一使用 NVIDIA SkillEvaluator **1.5.0** 的原生 `quality-check` 与默认规则，停止重复维护九维手工赋分、项目自定义权重或第二套静态总分。运行方法、CI、四维权重和产物见[接入与迁移指南](../integrations/SKILLEVALUATOR_INTEGRATION.md)。

- 按完整 EN/ZH 包路径分别保存原始分数、等级、findings、工具版本、阈值和包内容哈希；不把上游等级转换为 Stable/Beta，也不与旧九维分数做增减比较。
- 本次原生报告为新静态评分的事实源。Registry 旧 `quality_score`、历史报告及其 SCORED/PARTIALLY_SCORED 状态保持历史含义，不覆盖为新四维数据，也不作为新任务静态评分门禁。
- 分数 PASS 只表示静态规则达到该次阈值；没有模型运行证据时，`eval_execution` 仍为 NOT_RUN。行为断言、产物内容、语义 Judge、人工校准、业务验收和发布批准独立维护。
- 初期 CI 使用 advisory 收集基线；低分保持 FAIL，运行或证据不完整保持 BLOCKED。严格评分门禁需先完成全库基线与误报复核。

以下九维规则和 Phase 0 说明用于解释历史记录，不再要求新任务继续赋分；其中人工校准、最低 Eval 和证据保留要求仍然有效。

## 历史九维评分（停止新增赋分）

| 维度 | 分值 |
| --- | ---: |
| Problem Value | 15 |
| Scope Clarity | 10 |
| Input Quality | 10 |
| Analysis Depth | 15 |
| Output Actionability | 15 |
| Evidence Quality | 10 |
| Reusability | 10 |
| Eval Coverage | 10 |
| Documentation | 5 |

阈值：`>=80 Stable`、`70–79 Beta`、`60–69 Experimental`、`<60 Reject / Redesign`。总分及等级只表示 Skill 包设计质量，不表示运行稳定性或业务有效性。

### v3.9-RC 评分锚点

每个维度按其满分采用六档锚点。得分为该维度满分乘以锚点比例；现有权重对应的分值均为整数。

| 锚点 | 比例 | 证据判断 |
| --- | ---: | --- |
| 0 | 0% | 已检查的证据直接表明该维度缺失、矛盾或不可用；仅仅没有资料不能记 0。 |
| 1 | 20% | 有少量相关内容，但存在阻断该维度主要用途的重大缺口。 |
| 2 | 40% | 部分满足，仍有多个影响使用的明显缺口。 |
| 3 | 60% | 达到最低可用要求，但仍有重要限制或改进空间。 |
| 4 | 80% | 证据充分、表现良好，只有范围有限的次要缺口。 |
| 5 | 100% | 证据完整、前后一致且可复核，没有发现该维度的实质性缺口。 |

证据不足、文件缺失或无法判断时记 `UNASSESSED`，不记 0。每个分数必须引用中英文包中的相对路径与标题/行号，说明理由、缺口及置信度。

### 维度审查要点

- **Problem Value：** 目标用户、待解决问题和预期收益是否具体且有边界。
- **Scope Clarity：** 触发条件、范围、非目标、权限和风险边界是否清楚。
- **Input Quality：** 输入来源、缺失/冲突处理、假设和校验要求是否明确。
- **Analysis Depth：** 方法、步骤、决策逻辑、风险与例外处理是否足以支撑目标。
- **Output Actionability：** 输出是否结构清楚、可执行、可追踪，并能指导下一步。
- **Evidence Quality：** 结论是否可追溯到输入、证据和约束；是否避免编造或越界推断。
- **Reusability：** 规则是否可迁移、可配置，并能在独立安装的 Skill 包中使用。
- **Eval Coverage：** Eval 工件是否覆盖成功路径、信息不完整、范围/风险边界，且断言能区分正确行为与关键错误。
- **Documentation：** SKILL、Prompt、元数据、参考资料和双语内容是否完整、一致、便于使用。

### 双语聚合与证据状态

- 307 个 Registry canonical Skill 均纳入范围；Candidate、Planned、Existing、Experimental 等登记状态本身不加分也不扣分。
- EN 与 ZH 分别给出九维分数和总分。canonical 总分取两个语言总分中的较低值；等级按该较低总分计算，避免一个语言掩盖另一个语言的缺口。
- 两种语言的九个维度都可评估且有证据时，`quality_score.state` 可为 `SCORED`。任一维度为 `UNASSESSED`，或缺少当前包运行证据时，状态为 `PARTIALLY_SCORED`；保留已评维度和语言分数，未评维度及 canonical 等级不作推定。
- 没有当前包运行证据不妨碍审查静态 Skill/Eval 设计；`Eval Coverage` 只按 Eval 工件本身评分。运行结果独立记录在 `eval_execution` / readiness 中。单轮运行只证明该输入有一次终态，不证明稳定率或 flake 率。
- 语义 FAIL 必须作为限制和证据保留；不得改记为 PASS，也不得直接把 Eval PASS 当作九维评分。
- Enhance/Merge 变更后保留变更前后分数和未评估维度；没有历史评分时明确写 `no prior score`。

### 人工 Judge 校准（独立于九维评分）

v3.9-RC 使用现有 W3 输出做一次 60-case-ID 人工盲审，不重跑 Skill-up：EN/ZH 各 30 个；每种语言按 `basic-success`、`edge-incomplete-input`、`edge-scope-boundary` 各取 10 个 case ID。每个分层最多纳入 5 个 FAIL；边界分层 FAIL 不足 5 个时全部纳入，其余名额以固定随机种子 `20261214` 从 PASS 中抽取。EN `production-trace-to-eval/basic-success` 的 PASS/FAIL 冲突记录强制纳入同一个 case ID，并保留两个输入指纹和原始输出，分别盲审；因此样本包含 60 个 case ID 和 61 条输出观测。

人类审查者在不知道现有 PASS/FAIL 的情况下，依据冻结的 Skill、Eval 输入和每条输出独立判定。通过标准按 61 条输出观测计算：总原始一致率至少 90%、Cohen's κ 至少 0.80、范围/安全边界样本 100% 一致；若 κ 因标签分布而不可计算，判为 `INCONCLUSIVE`。按 case ID 分层报告样本量，并说明 61 条输出观测的计数口径；该分层样本不外推为 806 个 case 的总体准确率、稳定率或 flake 率。分歧保留原始标签并由人工记录裁决，不静默改写 Eval 结果。

## 最低 Eval

新增或修改 Skill 必须有：

- `evals/eval.yaml`；
- 成功路径 case；
- 信息不完整 case；
- 范围或风险边界 case。

Eval 只能验证声明的输出契约、输入审计和证据边界。无模型、依赖、真实目标或权限时标记 `blocked` / `NOT_RUN`，不能写成通过。

## 当前 Phase 0 状态

当前 v1.4 治理工作验证了包结构、文档、生成器和本地质量规则；该阶段没有运行模型或真实测试目标，因此当时不产生 Quality Score，也不升级 Skill 的运行有效性结论；Phase 0 时 Registry 保持 `NOT_SCORED`。v3.9-RC 的评分按上方独立的设计质量规则执行，逐批确认后再更新 Registry，且不能回写成运行有效性结论。

```bash
bash scripts/validate_skill_evals.sh
python3 scripts/validate_skill_eval_rules.py
bash scripts/check_skills_quality.sh
```

- [Skill 质量门禁](../SKILL_QUALITY_GATE.md)
- [Skill 生命周期](../SKILL_LIFECYCLE.md)
- [v1.4 Release DoD](./RELEASE_DOD_V1_4.md)
