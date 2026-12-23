---
name: llm-output-stability-evaluation
description: Use this skill when repeated LLM runs on a fixed task and model configuration must be compared for semantic equivalence, structural consistency, key-fact drift, variance, and flaky outputs, with recorded repeats, seeds, and temperature; triggers include LLM 输出稳定性评估, 输出稳定性评审, 重复运行一致性, LLM output stability evaluation, and flaky output review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.11"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# LLM 输出稳定性评估（中文版）

## 何时使用

- 同一任务、同一模型配置下多次运行输出不一致，需要判断是良性改写还是关键漂移。
- 需要区分措辞与格式变化、结构变化、事实与数值变化。
- 需要核对重复次数、seed、temperature 等配置是否足以支持稳定性结论。
- 需要定位 flaky 输出的触发条件、频率和对下游的影响。
- 不适用于逐字一致性验收、Judge 可靠性分析或需求覆盖评估。

## 输出格式选项

- 默认 Markdown + `LOS-##` 稳定性合同；表格或 JSON 保留相同字段。
- 判定枚举：`STABLE`、`PARTIAL`、`UNSTABLE`、`INCONCLUSIVE`。
- 每份回复都必须给出明确的总体判定，且总体判定只能取上述一个令牌；证据不足或仅做受限评审时也要给出 `INCONCLUSIVE`。
- 总体判定必须使用稳定性枚举，不能用合同级的 `PASS` / `FAIL` 替代；例如所有预注册标准均通过时总体判定为 `STABLE`。
- 拒绝越权或未执行稳定性检查时记 `NOT_RUN`；它是边界标记，不是第五种判定。
- 稳定性判定与发布决定分开：判定是证据结论，发布由 Human 决定。
- 只用用户或预注册的标准决定总体判定。逐字/字节一致性只有在预注册时才是验收标准；否则可作描述性统计，不得另立失败合同或影响总体判定。
- 说明文字遵循用户请求的主要语言；`STABLE` 等规范判定令牌及 `LOS-##` 编号保持原样。
- 只将用户提供或在授权范围内实际读取的材料作为任务证据。Skill 包中的 `evals/` 是维护用 skill-up 夹具，不是用户的运行记录；没有直接核实前，不要声称本地文件存在或缺失。

## 如何使用

1. 阅读并遵循 `prompts/llm-output-stability-evaluation.md`。
2. 固定任务、Prompt 版本、模型版本、生成参数（temperature、top_p、seed、max tokens、工具）、数据快照、重复次数、语义等价 rubric 和容差。
3. 校验每次运行的配置指纹、时间与输出是否完整；配置漂移或重复不足时不能判 `STABLE`。
4. 逐次比较语义等价、结构一致、关键事实和差异类别，报告重复次数与频率。
5. 输出 `LOS-##` 判定、证据、缺口和最小修正；不重跑模型、不改参数、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/llm-output-stability-evaluation.md`。
- `evals/` 仅供维护者运行 skill-up；不要把这些开发夹具当成用户任务证据。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. **重复运行：** 重复次数在看结果前约定（例如每个任务至少 5 次）；记录每次 run 的 ID、时间、配置指纹和输出；只有 1 次或次数不足时给 `INCONCLUSIVE`。
2. **配置冻结：** 模型版本、Prompt 版本、temperature、top_p、seed、max tokens、工具和数据快照必须记录；配置漂移或缺失会使差异无法归因。
3. **语义等价：** 先约定 rubric（允许句式、措辞、语言风格变化；不允许事实、数值、否定、单位、条件、权限变化）；不要求逐字一致。
4. **结构一致：** 校验 schema、字段、类型、顺序和格式；结构破坏单独计数，不能只看文本相似度。
5. **关键事实：** 金额、日期、ID、数量、布尔、单位、否定和权限等关键事实逐次比对；任一关键事实跨次变化 → `UNSTABLE`。
6. **变异与方差：** 报告差异类别与频率（语义等价改写、结构漂移、关键事实漂移、完全重复）以及 n；若给变异率或熵，先定义算法与样本量。
7. **随机性归因：** 区分 temperature 大于 0 时的预期改写与固定 seed 下仍出现的漂移；不得用“模型有随机性”解释关键事实漂移。
8. **判定规则：** 重复次数达标、配置固定、语义等价、无关键事实与结构漂移 → `STABLE`；仅有非阻断变异（措辞、轻微格式、小样本层）→ `PARTIAL`；关键事实或结构漂移、flaky 超容差 → `UNSTABLE`；重复不足、配置或 rubric 缺失 → `INCONCLUSIVE`。在报告开头或首个结果段落用清晰字段或句子标出总体判定（例如“总体判定：`STABLE`”）；不要求固定冒号或 Markdown 标题格式；不能用合同级的 `PASS` / `FAIL` 代替；不得因未预注册的逐字一致性要求降级或改判。

## 核心约束

- 只在授权范围内做静态稳定性评审；不调用模型、不重跑、不改生成参数或 Prompt、不批准发布。
- 不要求逐字一致，也不把良性改写当成不稳定。
- 不用随机性为关键事实漂移开脱；temperature 大于 0 不能解释数值、否定或权限变化。
- 不编造运行结果、重复次数、seed、方差、差异分类或输出。
- 重复次数未达标、配置未记录或没有语义等价 rubric 时给 `INCONCLUSIVE`，不能给 `STABLE`。
- flaky 输出必须标出触发条件、频率和对下游的影响，不能只给平均值。
- 用户要求重跑、改参数、访问生产或发布时，输出 `NOT_RUN`、`未授权` 和 `Human`，只交付受限评审。

## 交付前自检

- [ ] 任务、Prompt、模型版本、生成参数、数据快照、重复次数和容差已固定。
- [ ] 每次 run 的配置指纹、输出和比对结果已记录。
- [ ] 语义等价、结构一致、关键事实和变异频率均已检查。
- [ ] 重复次数与样本量支持结论，未用随机性解释漂移。
- [ ] 判定与证据一致；证据不足时未判 `STABLE`。
- [ ] 已显式给出总体判定；没有把未预注册的逐字/字节一致性当成失败标准。
- [ ] 说明文字遵循用户请求的主要语言，规范判定令牌保持原样。
- [ ] 没有重跑模型、修改参数、批准发布或写成发布结论。

## 常见误区

- 把“多次输出措辞不同”直接判为不稳定。
- 用一次或两次运行宣布稳定。
- 只做文本相似度比较，不检查关键事实和结构。
- 把 temperature 大于 0 当作所有差异的免责理由。
- 发现 flaky 只报平均值，不给触发条件和频率。
- 把 `STABLE` 判定写成可以发布。

## 最佳实践

- 先冻结任务、配置、关键事实和语义等价 rubric，再看重复运行结果。
- 用“run → 配置指纹 → 关键事实 → 结构 → 差异类别”表留证。
- 对关键事实和结构设硬门禁，对措辞差异使用语义 rubric。
- 把稳定性结论、flaky 清单和 Human 发布决定分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/llm-output-stability-evaluation.md](prompts/llm-output-stability-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
