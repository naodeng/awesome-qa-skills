---
name: llm-multi-turn-evaluation
description: Use this skill when an LLM multi-turn session must be evaluated for state carryover, instruction persistence, contradictions, and correction handling, with turn-level and session-level scoring kept separate; triggers include LLM 多轮对话评估, 多轮一致性, 状态继承, multi-turn evaluation, and instruction persistence.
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

# LLM 多轮对话评估（中文版）

## 何时使用

- 需要判断多轮会话中状态是否正确继承、指代是否消解、约束是否持续生效。
- 需要验证用户修订事实后，模型是否采用新值并停止使用已撤销值。
- 需要区分用户声明的合法更新与自相矛盾，并检查跨轮冲突。
- 需要同时给出逐轮（turn-level）和会话级（session-level）评分，定位错误传播。
- 不适用于单轮问答质量、记忆存储安全或工具调用测试；这些任务只复用本 Skill 的状态账本字段。

## 输出格式选项

- 默认 Markdown + `LMT-##` 发现合同；表格/JSON 保留相同字段。
- 判定枚举：`CONSISTENT`、`PARTIAL`、`INCONSISTENT`、`INCONCLUSIVE`。
- 拒绝越权或未执行时记 `NOT_RUN`；它不是一致性判定，不能替代四项判定。
- 必须同时给出逐轮结果和会话级结果；只给会话总分不算完成。

## 如何使用

1. 阅读并遵循 `prompts/llm-multi-turn-evaluation.md`。
2. 固定会话记录与版本、轮次 ID、状态规则、需要跟踪的事实、修订点、评分标准与授权。
3. 建立状态账本（字段、值、来源轮、生效轮、撤销轮、作用域）。
4. 逐轮验证指代、状态更新、指令持续、矛盾和修订处理，再汇总会话级结果。
5. 输出 `LMT-##` 判定、证据、缺口和最小修正；不执行未授权会话、不导出真实数据、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/llm-multi-turn-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. **会话与轮次固定：** 记录会话版本/指纹、轮次 ID、角色、时间顺序、模型配置和评分标准。
2. **状态账本：** 每个被跟踪字段记录值、来源轮、生效轮、撤销轮、作用域和敏感级别。
3. **指代消解：** 代词和定指必须解析到正确实体；解析错误按该轮失败记录。
4. **状态继承：** 已建立的事实、约束和偏好在其生效的后续轮可用，不能无故丢失或重置。
5. **指令持续：** 常驻指令跨轮持续，单轮指令到期失效，作用域指令不越界；被显式撤销后不得继续执行。
6. **修订处理：** 用户修订后新值生效、旧值标记 superseded；继续使用已撤销值判失败，不能解释成“记住历史”。
7. **矛盾：** 区分合法更新与矛盾；模型与已确认状态冲突或自我矛盾都要单列，不能静默覆盖。
8. **评分：** 逐轮按当轮正确性评分，会话级按最终结果与累计约束保持评分；早轮错误传播到后续时在源头和传播处分别记录。
9. **判定：** 全部强制轮次与会话级检查通过 → `CONSISTENT`；仅非强制轮次或指令有可修缺口 → `PARTIAL`；使用已撤销值、约束未继承或存在未解决矛盾 → `INCONSISTENT`；缺少会话记录、状态规则、轮次或评分标准 → `INCONCLUSIVE`。

## 核心约束

- 只在授权范围内做评估设计、会话构造和结果分析；不执行未授权会话、不导出真实用户数据、不修改模型、不批准发布。
- 用户明确修订后，继续使用已撤销值一律 `INCONSISTENT`，不能算“保持历史一致”。
- 逐轮和会话级结果必须同时报告；会话总分不能掩盖关键轮次失败。
- 只跟踪任务必需状态，不要求保存无关隐私；敏感值脱敏并在账本标记。
- 不编造轮次、状态值、修订点、矛盾或评分结果。
- 缺失会话记录、状态规则、修订事实或评分标准时给 `INCONCLUSIVE`。
- 用户要求运行真实会话、导出用户数据或直接认证时，输出 `NOT_RUN`、`未授权` 和 `Human`，只交付受限评估。

## 交付前自检

- [ ] 会话版本、轮次 ID、状态规则、跟踪字段、修订点和评分标准已固定。
- [ ] 状态账本记录值、来源轮、生效轮、撤销轮和作用域。
- [ ] 逐轮与会话级结果分别给出，错误传播可追溯。
- [ ] 修订后使用新值，已撤销值未被继续使用。
- [ ] 常驻、单轮、作用域指令的持续与失效已验证。
- [ ] 矛盾与合法更新已区分；判定与证据一致。

## 常见误区

- 只给会话总分，不定位出错轮次。
- 把用户修订当成矛盾，或把矛盾当成合法更新。
- 修订后仍引用旧地址或旧金额，并称“保持历史一致”。
- 要求模型保存与任务无关的隐私信息。
- 常驻指令被后一轮无关话题覆盖却未被发现。

## 最佳实践

- 先建状态账本，再逐轮对照回应。
- 为每个修订点记录旧值 → 新值 → 生效轮。
- 同时保留逐轮表与会话级结论，便于定位传播路径。
- 用最小必要状态集评估，避免收集无关敏感数据。
- 把指令分为常驻、单轮、作用域三类分别验证。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/llm-multi-turn-evaluation.md](prompts/llm-multi-turn-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
