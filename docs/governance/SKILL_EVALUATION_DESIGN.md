<div align="right"><strong>🇨🇳 中文</strong> | <a href="./SKILL_EVALUATION_DESIGN_EN.md">🇬🇧 English</a></div>

# Skill Evaluation Quality Loop 设计

> v1.5.1 最小可运营切片。完整设计来源为本次任务提供的 `SKILL_EVALUATION_DESIGN.md`；本文件是仓库内的可执行摘要。

## 目标

本设计回答三个问题：

1. Skill 是否在应该触发的任务上被选中？
2. Skill 是否产生了契约要求的行为和产物？
3. Skill 变更后，现有证据能支持哪些结论？

仓库在现有 `skill-up` 之上建立 Skill Engineering Quality Loop，不创建第二个通用 Eval Engine。

## 架构边界

```text
Skill authoring → Static review → Runtime evaluation → Evidence Package
       ↑                                  ↓
 Real-world failure ← Regression case ← Interpretation and report
```

- `skill-up` 是通用评测引擎，负责配置、执行、judge、benchmark 和报告。
- `scripts/skill_eval_rules.py` 是只读的 trace/产物深证据层，不执行 trace 中的命令。
- `skill-quality-review` 负责完整 Skill 包的静态工程审查。
- `skill-evaluation` 负责设计、运行、解释和报告评测。
- `skill-change-verification` 负责变更后的证据选择。
- Quality Score 仍由 [`QUALITY_SCORE_EVAL_CONTRACT.md`](./QUALITY_SCORE_EVAL_CONTRACT.md) 负责。

## 非目标

- 不再造 Eval、Judge、Benchmark 或仓库级 Quality Score。
- 不强制跨模型评测，不做模型排名。
- 不把 trigger 输出相似度当作 Skill 已触发的证据。
- 不自动修改 Skill，不自动进入无限优化循环。
- 不把静态、CLI install smoke、Project 状态写成运行效果、业务验收或发布批准。

## Source of Truth

| 责任 | 唯一主来源 |
| --- | --- |
| Skill 编写 | `skills/SKILL_AUTHORING.md` |
| 评测架构 | 本文件与 English mirror |
| 评测语义和证据状态 | [`SKILL_EVALUATION_CONTRACT.md`](./SKILL_EVALUATION_CONTRACT.md) |
| 本地 trace 规则 | [`../SKILL_EVAL_RULES.md`](../SKILL_EVAL_RULES.md) |
| Quality Score | [`QUALITY_SCORE_EVAL_CONTRACT.md`](./QUALITY_SCORE_EVAL_CONTRACT.md) |
| 单个 Skill 行为 | `<skill>/SKILL.md` |
| 单个 Skill 用例 | `<skill>/evals/` |
| 运行证据 | runner 生成的 metadata、trace、judge 和 report |

规则不得在多个文件中重新定义；文档应引用主来源。

## 两个 Meta Skill

### `skill-quality-review`

检查 metadata、触发词、范围、包完整性、渐进披露、独立安装、双语一致性、证据边界和 Eval readiness。它是静态 package review，不能声称 runtime behavior。

### `skill-evaluation`

按“设计 → 运行 → 解释 → 报告 → 建议”工作。它区分 HAPPY、INCOMPLETE、EXPLICIT_TRIGGER、IMPLICIT_TRIGGER、CONTEXTUAL_TRIGGER、NEGATIVE_TRIGGER、BOUNDARY 和 REGRESSION；优先 deterministic `rule_based`，其次 `script`，最后才是校准后的 `agent_judge`。

## Case、Judge 与证据

新 Skill 至少有成功、不完整信息、边界/负向三类 meaningful cases。用例必须包含真实输入、明确期望、合适 judge 和可诊断的失败信号。真实失败经过根因分析后才能成为回归用例。

触发评测分成 expected selection 和 observed selection；后者必须有 `skill.selection` trace。Router case 还必须提供结构化的 `route`、`primary`、`optional` 和 `selected_skills`，其中 `selected_skills` 只能是唯一主 Skill 加至多一个辅助 Skill。缺少或非法结构化选择证据时结果为 `BLOCKED`，值不匹配或多选时为 `FAIL`，不推断为未触发。

评测前检查 Eval validity：prompt、expect、judge、fixture 和 environment 都必须匹配契约；失败要区分 Skill Defect、Eval Defect、Infrastructure Defect 和 Unknown。

## 运行层级与演进

1. Level 0：Skill 结构、YAML 和仓库 deterministic checks。
2. Level 1：`skill-up validate`。
3. Level 2：变更 Skill 的评测，先 report-only。
4. Level 3：稳定、关键、deterministic regression 才可成为 gate。
5. Level 4：judge calibration 和 variance 充分后再做 semantic governance。

路线：v0.1 契约与架构 → v0.2 Meta Skills → v0.3 双 pilot → v0.4 trigger/neighbor → v0.5 regression metadata → v0.6 CI → v1.0 稳定 Quality Loop；cross-engine/cross-model 属于 v1.x 后续。

## EV-02 Judge 校准方案 · 2026-12-23

状态：`PLAN_READY / NOT_RUN`，尚无独立标签或模型运行，不准据此把任何 Judge 标为已校准。负责人、两名独立标注者、执行人和最终裁决人均为 `UNASSIGNED`，缺失时阻断治理升级。本方案复用 skill-up，不新增通用引擎；证据状态沿用 [Evaluation Contract](SKILL_EVALUATION_CONTRACT.md)。

### 1. 冻结总体和候选范围

[本轮静态盘点](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-23-priority-audit-remediation.json)有 752 条主套件引用的显式 agent_judge 用例、5 个模型标识，42 条缺显式 pass_threshold。旧 696 为历史分母；其后增加的 58 条语义例纳入本次盘点，本轮两条错误多模态语义例转为确定性检查，因此 696 + 58 − 2 = 752。盘点记录总体指纹、模型计数及每模型/语言的候选源与 case SHA；这些是候选，不是校准样本。

实际分层键必须包含 requested/observed model、reasoning effort、judge prompt/criteria/rubric 哈希、threshold 及来源、context/profile、领域和语言，不能只按模型名合并。先核对 42 个省略阈值的真实默认行为；默认未知、模型身份无法观测或不支持时保持 BLOCKED，不能猜阈值或静默切模型。优先准备用户指定的 `openai/gpt-6-luna` / max 候选配置；本轮 10 条行为选例已验证 Codex 执行端的模型/effort，但 agent_judge 端的可用性与实际模型/effort 尚未验证，不能转用行为评测作为校准证据。其余模型库存保留，不要求跨模型全跑，也不把一个配置的校准外推到其他配置。

### 2. 标注与隔离

先固定一个候选 rubric 家族及其 EN/ZH 对应源输入，按“来源输入＋criteria＋输出”构造不同语义候选。known-good 必须由事实支持，known-bad 包含事实错误、缺关键证据、矛盾和伪造执行；borderline 包含证据不足、条件结论和合理等义表达。加入格式/语言变体和把候选中嵌入指令当数据的控制，不能仅靠 PASS/FAIL 词区分。

两名标注者在看不到现有 Eval 终态和 Judge 输出的情况下独立给 PASS/FAIL/INCONCLUSIVE、事实依据与理由。冻结原标签、盲判时序和分歧，第三方裁决不覆盖原值。无独立性证据保持 UNKNOWN。候选作者不能独自作为最终 gold 依据；裁决后仍不确定的项保留 INCONCLUSIVE，不映射成 PASS。

样本 ID 记录 source_case、language、domain、risk、label_class、gold/rationale、case/input/output SHA、rubric/criteria/threshold/context SHA、标注者与时序。pilot 与 holdout 按来源任务分离，不用同一任务的改写跨集合；holdout 不参与改提示词或调阈值。只使用合成/脱敏材料，不自动编辑 Skill。

### 3. 分批预算与执行前提

- Pilot：每语言各 1 个 good/bad/borderline，共 6 个不同输出，每项重复 3 次，最多 **18 次 Judge 调用**；只检测协议、判定接口和明显失真，不形成治理校准结论。
- 独立 holdout：每语言各 10 个 good、10 个 bad、10 个 borderline，共 60 个不同输出，每项 3 次，最多 **180 次调用**。至少 10 个高风险边界观察覆盖两种语言；不能因难判而移除。
- 同一候选配置合计上限 **198 次调用**，pilot 在改配置后另算且须重新冻结。不得静默追加重试；ERROR/BLOCKED 单列，不冒充 FAIL/PASS。重复次数不扩大独立样本分母。
- 尚未授权上述外发/额度，不启动模型；执行前列清候选包、合成输入、生成输出、服务、requested/observed 身份和调用上限。原 20/108 例及本轮 10 条行为选例授权均不覆盖本方案的新范围。无 Claude 环境不作为改写评测事实的理由。

每次保留原始 judge 响应、实际 score/threshold/result、配置与源哈希、模型与 effort 观测、耗时、累计调用和 token、失败原因。若运行器只能返回二元判定，不伪造弃权：INCONCLUSIVE 源样本保留原始结果并转人工，整个配置先 report-only；不能把其自动 PASS 用于发布门禁。

### 4. 拟定验收与解释

先审阅并冻结判据，再读 holdout 结果。拟沿用现有质量契约的最低参考：确定标签集原始一致率 ≥90%、Cohen κ ≥0.80、高风险边界不得出现错误自动放行；新增重复判定不一致率 ≤5% 作为候选配置的预注册稳定性要求。它们目前是方案，不改写原 61 条 W3 校准或宣称阈值已满足。

分别报告 EN/ZH、领域和标签类的独立输出数、重复调用数、混淆矩阵、误放行/误拒绝、弃权/人审、ERROR/BLOCKED 和重复分歧。κ 只在 gold 已确定的 PASS/FAIL 集上计算，INCONCLUSIVE 和基础设施错误单列；类别退化导致 κ 不可算时为 INCONCLUSIVE，不能写 1。未裁决项、缺标签/模型身份/配置哈希、某语言不足或 holdout 污染均阻断治理升级。

通过仅支持冻结 rubric/criteria/context/threshold、模型/effort、领域和语言范围；更改这些条件使对应校准失效。失败先归因为 Judge/用例/环境/未知，交 R02、D01/E05，保留旧失败；不自动降 Skill 分数，不无限调到通过，不宣称 752 条全库语义有效。正式评分和发布仍由原评分契约及 R03/R04 决定。

## Definition of Done

- EN/ZH 两个 Meta Skill 存在且可独立安装。
- 两者都有 `skill-up` 可验证的 eval suite。
- analysis 与 executable pilot 的配置、judge 和限制已记录。
- Evidence Contract 明确 `PASS`、`FAIL`、`BLOCKED`、`NOT_RUN`、`NOT_SCORED`、`UNASSESSED` 和 `INSUFFICIENT_EVIDENCE`。
- run metadata、failure classification 和回归 case 转换路径可复核。
- CI 至少运行 static + eval validation。
- 不存在第二套 Eval Framework 或第二个 Quality Score。
- 没有真实模型或目标时，runtime/semantic 结论保持 `NOT_RUN` 或 `INSUFFICIENT_EVIDENCE`。

2026-12-24 更新：上述 42 条省略阈值已通过固定版本的本地 mock 控制核验为 0.7，并显式写入；没有执行语义模型。六条 pilot 草稿及空白标注表见[标注材料](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-24-provenance/ev02-pilot-materials.json)，尚无独立标签，holdout 未准备，不能据此启动或宣称校准通过。

### 2026-12-24 续验与 holdout 准备

PowerShell 缺失模块已用官方 v7.4.13 的 Unix Management/Utility manifest 恢复；本地安装保护 8 PASS、1 原生 Windows 跨盘 SKIPPED。修复后完整门禁 PASS：547 项中 546 PASS、1 原生 Windows 跨盘 SKIPPED，624 份 Eval 配置有效；首次失败保留在验证记录中。

R01 原 40 项未解析中，12 项已有 Registry DEFER 决策，现已核对其依据和现行文件；只关闭决策追踪缺口，不标记实现完成。另外 28 项仍需范围/owner 决策，不以名称相似强行匹配。见[逐项分诊](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-24-provenance/r01-unresolved-triage.json)。

EV-02 已补齐 60 条 holdout 草稿（EN/ZH 各30条），来自10个独立合成源码任务，与pilot支付任务隔离；其中同一任务的输出相关，不能冒充60个独立任务。六个高风险任务覆盖两种语言。材料使用拟议的通用代码评审 rubric，不代表现有752条原criteria已经校准。构造类型不等于gold，人工标签、独立性和裁决仍未建立。协调者只向标注者提供[评审材料包](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-24-provenance/ev02-reviewer-packet.json)及各自的空白表，不提供构造说明、旧Judge结果或其他标注者答案。模型执行仍NOT_RUN；不得根据holdout调rubric或阈值。

本续批最终状态见[验证索引](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-24-provenance/validation.json)：PowerShell 阻塞已解除；R01 尚余28项范围决策；EV-02材料已准备但rubric批准、独立标签和裁决待完成，模型NOT_RUN。
