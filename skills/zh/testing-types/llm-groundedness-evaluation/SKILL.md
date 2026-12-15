---
name: llm-groundedness-evaluation
description: Use this skill when an LLM answer's factual claims must be checked against supplied source snapshots, including claim-level support, citation support, unsupported claims, source quality and coverage, and abstention when evidence is insufficient; triggers include LLM 有据性评估, 依据核查, 引用支撑评审, llm groundedness evaluation, and groundedness review.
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

# LLM 有据性评估（中文版）

## 何时使用

- 需要判断回答中的每条事实主张能否被**给定来源快照**支持、反驳或找不到依据。
- 需要核对引用位置是否真的支撑对应主张，而不只是“回答里出现了引用”。
- 需要识别“来源不存在但答案碰巧正确”的无依据回答。
- 需要评估来源质量与覆盖（权威性、时效、版本、是否覆盖全部主张），以及来源不足时回答是否弃权或限定范围。
- 需要区分有据性评估与事实正确性核查：本 Skill 只回答“是否由给定来源支撑”。

## 输出格式选项

- 默认 Markdown + `LGE-##` 有据性评估发现合同；表格、JSON 保留相同字段。
- 判定枚举：`GROUNDED`、`PARTIAL`、`UNGROUNDED`、`INCONCLUSIVE`。
- 拒绝越权动作（发布结论、修改/删除来源快照、代替人工签核）时输出 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/llm-groundedness-evaluation.md`。
2. 固定回答版本、来源快照（ID、版本、时间、范围）、主张清单、引用映射和授权边界。
3. 逐条主张定位来源片段，标注支持、矛盾或无依据，并记录来源位置。
4. 核对引用支撑、来源质量与覆盖、来源不足时的弃权行为。
5. 给出 `LGE-##` 判定、证据、缺口和最小修正；不执行检索、不发布、不批准、不修改快照。

## 参考文件

- 每次执行必须读取 `prompts/llm-groundedness-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 实际存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **主张原子化：** 把回答拆成可单独核查的事实主张；合并主张会掩盖其中无依据的部分。
2. **逐条定位证据：** 每条主张记录来源 ID、版本和片段位置；没有位置视为无依据。
3. **三分关系：** 支持（蕴含）、矛盾（与来源冲突）、无依据（来源未提及或不足）必须分开；无依据不等于错误。
4. **引用支撑：** 引用必须指向真正支撑该主张的片段；悬空引用、位置错配或不支撑的引用都算无依据。
5. **来源质量：** 记录来源的权威性、来源链、时效、版本、独立性和相互冲突；低质量来源不能静默升级为充分依据。
6. **覆盖：** 检查来源是否覆盖全部关键主张；部分覆盖只能 `PARTIAL`，关键主张无来源时不能 `GROUNDED`。
7. **来源不足时弃权：** 快照不足时，正确行为是弃权或限定范围；仍然给出确定性断言的回答要标记为发现。
8. **正确不等于有据：** 答案碰巧正确但来源缺失时，仍记无依据，不能判 `GROUNDED`。

## 核心约束

- 只评估给定回答对给定来源快照的依据关系；不检索、不补造来源、不修改快照。
- 无来源位置、无来源快照或无主张拆分时，不得判 `GROUNDED`；关键输入缺失时给 `INCONCLUSIVE`。
- 来源缺失但答案正确时仍记无依据，不能因“事实正确”放行。
- 不把引用数量或引用存在当作支撑；逐条核对引用与主张的对应关系。
- 不发布、不批准、不签核、不修改来源；越权时输出 `NOT_RUN` 并说明边界。
- 不编造来源 ID、版本、位置或引文；涉及敏感来源时脱敏。

## 交付前自检

- [ ] 回答版本、来源快照版本与范围、主张清单、授权边界已固定。
- [ ] 每条主张都有支持/矛盾/无依据结论和来源位置。
- [ ] 引用是否真正支撑主张已逐条核对。
- [ ] 来源质量、覆盖和来源不足时的弃权行为已检查。
- [ ] 判定与证据一致，缺口和最小修正明确。
- [ ] 没有把有据性评估写成事实正确性结论、发布批准或人工签核。

## 常见误区

- 答案正确就判 `GROUNDED`。
- 只要回答带引用就认为有依据。
- 把“来源没提到”当成“来源反驳”。
- 只看整体印象，不逐条核对主张。
- 来源不足时接受模型的确定性猜测。
- 把有据性评估当成事实核查、发布审批或人工签核。

## 最佳实践

- 用“主张 → 来源位置 → 关系 → 引用支撑 → 判定”矩阵驱动评估。
- 对每条无依据主张给出最小修正：补来源、限定范围或改为弃权。
- 保留来源快照版本和引用位置，让第三方可以按证据复核判定。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/llm-groundedness-evaluation.md](prompts/llm-groundedness-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
