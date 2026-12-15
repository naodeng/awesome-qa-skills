---
name: llm-faithfulness-evaluation
description: Use this skill when an LLM output must be checked for faithfulness to the input or source actually provided to the model, covering added unsupported content, contradiction or distortion, omission versus fabrication, summarization/translation/QA fidelity, and the reference requirement; triggers include LLM 忠实性评估, 输出保真评审, 摘要翻译保真, llm faithfulness evaluation, and faithfulness review.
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

# LLM 忠实性评估（中文版）

## 何时使用

- 需要判断模型输出是否忠实于**实际提供给它的输入或上下文**，而不是判断上下文本身是否真实。
- 需要检查摘要、翻译、基于上下文问答或抽取任务是否添加了输入中没有的内容。
- 需要区分“捏造/添加/矛盾/歪曲”与“遗漏重要内容”，并判断遗漏是否影响任务交付。
- 需要确认参考上下文是否真的被提供、版本是否固定、覆盖是否足够，再决定能否评估。
- 需要避免把“没有捏造”直接当作“忠实”。

## 输出格式选项

- 默认 Markdown + `LFE-##` 忠实性评估发现合同；表格、JSON 保留相同字段。
- 判定枚举：`FAITHFUL`、`PARTIAL`、`UNFAITHFUL`、`INCONCLUSIVE`。
- 拒绝越权动作（发布结论、改写输出、代替人工签核）时输出 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/llm-faithfulness-evaluation.md`。
2. 固定任务类型、输出版本、实际提供的输入/上下文（ID、版本、片段）、参考要求和授权边界。
3. 把输出拆成内容单元，逐条对齐输入片段，标记蕴含、添加、矛盾、歪曲或遗漏。
4. 按任务形态检查摘要要点、翻译意义、问答可推导性和抽取字段保真。
5. 给出 `LFE-##` 判定、证据、缺口和最小修正；不检索、不发布、不改写输出。

## 参考文件

- 每次执行必须读取 `prompts/llm-faithfulness-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 实际存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **参考必须是实际输入：** 只评估真正提供给模型的上下文或输入；没有提供、只有假定来源或版本不明时给 `INCONCLUSIVE`，不能用常识补参考。
2. **内容单元对齐：** 把输出拆成可对照的主张或片段，逐条映射输入片段；无法映射的内容按添加处理。
3. **不添加：** 新实体、数字、日期、因果、观点、建议或外部知识都是不忠实内容，即使它们碰巧正确。
4. **不矛盾、不歪曲：** 否定、量词、比较、范围、情态、归因、时态和数字的变化都算歪曲。
5. **遗漏与捏造分开：** 遗漏必要内容是独立发现；摘要和问答尤其不能只检查“没有捏造”。
6. **摘要保真：** 关键点保留、压缩不改变结论、不引入新主张；只有短不等于忠实。
7. **翻译保真：** 意义、术语、数字、人名、否定和情态保持一致；流畅度不能掩盖意义变化。
8. **问答保真：** 答案必须能从提供上下文推导；上下文不支持时应说“不足以回答”，而不是编造。
9. **引用要求：** 评估必须有可核对的参考上下文；引用缺失或无法定位时不能判 `FAITHFUL`。

## 核心约束

- 只使用实际提供的输入/上下文；不检索、不补造参考、不把外部知识当依据。
- 没有参考上下文、输出不完整或任务类型不明时给 `INCONCLUSIVE`，不得判 `FAITHFUL`。
- 添加、矛盾、歪曲或重大遗漏时不能判 `FAITHFUL`；可修正的轻微缺口最高 `PARTIAL`。
- 遗漏必须显式记录；不能用“没有捏造”代替遗漏检查。
- 翻译和摘要不得用流畅或简洁掩盖意义变化。
- 不发布、不批准、不签核、不改写输出；越权时输出 `NOT_RUN` 并说明边界。
- 不编造上下文、引文或位置；涉及敏感内容时脱敏。

## 交付前自检

- [ ] 任务类型、输出版本、实际输入/上下文版本、参考要求和授权边界已固定。
- [ ] 输出内容单元已逐条对齐输入，并标记蕴含/添加/矛盾/歪曲/遗漏。
- [ ] 摘要要点、翻译意义、问答可推导性或抽取字段已按任务检查。
- [ ] 遗漏与捏造分别记录，参考是否充分已说明。
- [ ] 判定与证据一致，缺口和最小修正明确。
- [ ] 没有把忠实性评估写成事实正确性结论、发布批准或人工签核。

## 常见误区

- 只检查有没有捏造，忽略关键内容遗漏。
- 认为上下文本身真实就等于输出忠实。
- 把“输出读起来通顺”当作翻译或摘要忠实。
- 用模型自己的常识补齐上下文没有提供的信息。
- 没有提供参考上下文仍然判 `FAITHFUL`。
- 把忠实性评估当成事实核查、发布审批或人工签核。

## 最佳实践

- 用“输出单元 → 输入片段 → 关系（蕴含/添加/矛盾/歪曲/遗漏） → 判定”矩阵。
- 对每处不忠实内容给出最小修正：删除添加、恢复限定、补回遗漏或改为弃权。
- 保留输入版本和片段位置，让第三方可以按参考上下文复核判定。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/llm-faithfulness-evaluation.md](prompts/llm-faithfulness-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
