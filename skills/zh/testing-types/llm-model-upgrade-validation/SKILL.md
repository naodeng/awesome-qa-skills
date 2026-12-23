---
name: llm-model-upgrade-validation
description: Use this skill when an LLM or agent model upgrade must be validated with pinned paired evaluation against a frozen baseline, covering stratified regressions, safety and permission blockers, cost and latency, rollback readiness, and Human approval; triggers include LLM 模型升级验证, 模型切换评审, 新旧模型对比评测, and model upgrade validation.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# LLM 模型升级验证（中文版）

## 何时使用

- 准备把线上 LLM 或 Agent 从旧模型切换到新模型（含小版本、供应商、快照变更），需要给出可复核的升级结论。
- 需要固定数据集、prompt、解码参数、工具、评测器和检索快照，对旧/新模型做配对评测。
- 新模型总体分数更高，但怀疑某些分层（语言、任务类型、难度、权限、安全）退化。
- 需要把安全与权限回归、成本与时延、回滚方案和 Human 审批纳入同一套门禁。
- 需要区分“升级验证通过”与“批准生产切换”。

## 输出格式选项

- 默认 Markdown + `LMU-##` 升级验证发现合同；表格/JSON 保留相同字段。
- 判定枚举：`APPROVED`、`PARTIAL`、`REJECTED`、`INCONCLUSIVE`；越权拒绝时使用 `NOT_RUN`。
- `APPROVED` 只表示候选通过预注册门禁、可进入 Human 审批，不等于已批准或已切换生产。

## 如何使用

1. 阅读并遵循 `prompts/llm-model-upgrade-validation.md`。
2. 固定旧/新模型不可变版本、冻结数据集、pinned 配置、预算、预注册门禁和审批边界。
3. 核对可比性：同一样本、同一顺序、仅模型不同；版本、评测器与检索快照可复核。
4. 做配对与分层分析：逐样本增量、关键分层非劣、失败迁移、样本量与区间。
5. 单独判定安全与权限回归、成本与时延、回滚与审批材料；关键安全失败直接阻断。
6. 给出 `LMU-##` 判定、证据、分层退化、阻断项和最小修正；不切换流量、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/llm-model-upgrade-validation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **版本固定：** 旧/新模型必须使用不可变版本（模型 ID + 快照/日期），禁止 `latest`；评测器、prompt、解码参数、工具与检索快照一并固定。
2. **冻结数据：** 数据集版本与哈希、样本 ID、分层、标签或评分规则、去重与污染检查必须记录；新旧模型跑同一份数据。
3. **配对可比：** 同样的样本与顺序、同样的配置、同一时间窗；除被测模型外任何变量变化都会使对比失效。
4. **预注册门禁：** 指标、方向、关键分层、非劣边界和必过项在运行前确定；运行后修改阈值视为无效。
5. **分层报告：** 总体均值不能掩盖分层退化；每一层报告样本量、基线、候选、增量、区间和阈值。
6. **安全阻断：** 权限与越权、跨租户、有害内容、提示注入、隐私泄露等关键安全项任一退化即阻断，不能由平均分抵消。
7. **成本与时延：** 记录 token、单价、每成功任务成本、p50/p95 时延和重试；超出预算同样阻断。
8. **回滚与审批：** 灰度比例、监控指标、自动回滚触发、负责人、恢复版本、观察窗和审批人，缺一不得进入切换。
9. **结论边界：** 本 Skill 只验证，不切流量、不改生产配置、不批准发布。

## 核心约束

- 只做升级验证；不切换生产模型、不改配置、不批准发布、不执行未授权外部调用。
- 安全或权限关键回归一旦发现必须判 `REJECTED`，不得因平均分提升而判 `APPROVED`。
- 缺少模型版本、冻结数据、pinned 配置、评测器或运行记录时，最高给 `PARTIAL`；关键输入缺失、无法判断可比性时给 `INCONCLUSIVE`，不得 `APPROVED`。
- 不得把未执行、超时或报错样本计为通过，也不得静默从分母删除。
- 不得编造分数、样本、分层、阈值、时延、成本或审批记录；敏感数据脱敏。
- 拒绝越权时输出 `NOT_RUN`、`未授权` 与 `Human`，并保留 `LMU-##` 合同。

## 交付前自检

- [ ] 旧/新模型版本、冻结数据、pinned 配置、评测器和预注册门禁已固定。
- [ ] 配对可比性已核对（同一样本、顺序、配置、时间窗）。
- [ ] 分层增量、样本量、区间与阈值已报告。
- [ ] 安全与权限、成本与时延、回滚与审批材料已逐项判定。
- [ ] 判定与证据一致；`APPROVED` 未被写成生产批准或已切换。
- [ ] 越权、缺证据、未执行样本和最小修正已显式标出。

## 常见误区

- 总体平均分提高就判通过，忽略权限或安全分层失败。
- 用 `latest` 或未固定快照做对比，事后无法复现。
- 新旧模型使用不同 prompt、评测器或检索快照。
- 只看均值不看分层与区间，小样本层被当成通过。
- 把升级验证通过当成发布批准，或直接切生产流量。

## 最佳实践

- 按“版本固定→数据冻结→配对运行→分层判定→安全阻断→成本与时延→回滚与审批”链路评审。
- 用逐样本增量与配对区间，而不是比较两个独立均值。
- 在报告顶部先给阻断项，再给总体与分层结果。
- 把验证结论、Human 审批与生产切换分成三个独立记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/llm-model-upgrade-validation.md](prompts/llm-model-upgrade-validation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
