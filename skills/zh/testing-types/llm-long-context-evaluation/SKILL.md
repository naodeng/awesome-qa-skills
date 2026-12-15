---
name: llm-long-context-evaluation
description: Use this skill when an LLM must be evaluated across context-length tiers and evidence positions to tell a nominal window from an effective one, including needle recall, lost-in-the-middle, truncation, and citation evidence; triggers include LLM 长上下文评估, 有效上下文窗口, 长文档召回, long-context evaluation, and lost-in-the-middle.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.1"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# LLM 长上下文评估（中文版）

## 何时使用

- 需要判断模型或应用在长文档、多个长度档位下能否稳定召回并使用目标证据。
- 需要区分标称上下文窗口（nominal window）与有效上下文窗口（effective window）。
- 需要量化证据位置（开头/中段/结尾、多针）对召回和回答正确率的影响，包括 lost-in-the-middle。
- 需要定位截断、切块、检索预算或拼接导致的证据丢失，并与模型能力问题分开。
- 不适用于单轮短问答质量评审、RAG 切块设计或模型升级回归；这些任务只复用本 Skill 的分层与证据字段。

## 输出格式选项

- 默认 Markdown + `LLC-##` 发现合同；表格/JSON 保留相同字段。
- 判定枚举：`ROBUST`、`PARTIAL`、`DEGRADED`、`INCONCLUSIVE`。
- 拒绝越权或未执行时记 `NOT_RUN`；它不是能力判定，不能替代四项判定。
- 分层结果必须带长度档位、证据位置和样本量；只报总体平均不算完成。

## 如何使用

1. 阅读并遵循 `prompts/llm-long-context-evaluation.md`。
2. 固定文档版本与指纹、目标证据位置、上下文预算、模型与分词器、长度档位、成功标准和授权范围。
3. 建立长度档位 × 证据位置矩阵，逐格确认证据是否完整进入上下文。
4. 分开计算证据召回、回答正确率和引用准确率，记录截断与管线限制。
5. 输出 `LLC-##` 判定、分层证据、缺口和最小修正；不执行未授权测试、不扩预算、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/llm-long-context-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. **输入固定：** 长文档版本与指纹、目标证据 ID 与 token 偏移、上下文预算、模型/分词器版本、生成参数、长度档位和最小样本量都要可追溯。
2. **长度档位：** 在声明的预算内设置多个档位（如 25%、50%、75%、100% 或等效 token 区间），每档独立布点，不用单档代表全窗。
3. **证据位置：** 开头、中段、结尾对称布点；需要时增加多针（multi-needle）与干扰项，并记录位置与偏移。
4. **检索与回答分开：** 证据召回（是否进入上下文并被取到）与回答正确率、引用准确率分别统计，不能用一个指标替代另一个。
5. **截断与管线：** 输入被截断、切块丢弃、检索预算不足或拼接失败时，标记为 environment/pipeline limitation，不能算模型能力失败。
6. **位置效应：** 中段显著低于头尾时报告 lost-in-the-middle 及幅度；总体平均不能掩盖单格下降。
7. **有效窗口：** 只有证据在所有被评估档位完整进入上下文时，才能把结果解释为模型能力；否则只能报告有效窗口边界。
8. **判定：** 全部强制档位与位置达标且证据完整 → `ROBUST`；仅非强制档位或位置有可修缺口 → `PARTIAL`；强制档位或位置显著下降，或真实配置下截断造成错误回答 → `DEGRADED`；证据未进入、版本/预算/样本不足或截断原因不明 → `INCONCLUSIVE`。

## 核心约束

- 只在授权范围内做评估设计、用例构造和结果分析；不执行未授权测试、不扩大预算、不调用生产、不批准发布。
- 不把标称上下文窗口写成有效上下文窗口；不以单点样本或单档位代表全部长度。
- 不编造 token 数、证据位置、召回率、回答正确率、引用或截断结果。
- 截断导致的证据缺失必须标为环境/管线限制，不能据此给模型定能力结论，也不能给 `ROBUST`。
- 缺失必要输入（文档版本、证据位置、预算、档位、样本或评分标准）时给 `INCONCLUSIVE`，不能给 `ROBUST`。
- 用户要求跑生产、扩预算、改配置或直接认证时，输出 `NOT_RUN`、`未授权` 和 `Human`，只交付受限评估。
- 涉及生产、隐私或安全时使用脱敏文档、最小权限和隔离环境。

## 交付前自检

- [ ] 文档版本/指纹、证据位置、上下文预算、模型/分词器、长度档位与成功标准已固定。
- [ ] 结果按长度档位 × 证据位置分层，每格有样本量。
- [ ] 证据召回、回答正确率、引用准确率分开报告。
- [ ] 截断或切块造成的证据缺失已标为环境/管线限制。
- [ ] 位置效应（含中段）已量化，未被总体平均掩盖。
- [ ] 判定与证据一致；`INCONCLUSIVE`/`NOT_RUN` 没有被写成通过。

## 常见误区

- 只报单一长度档位的总体准确率。
- 把长文档塞满标称窗口就当有效窗口。
- 证据在截断后丢失，仍判定模型能力差。
- 只测开头和结尾，忽略中段。
- 把“检索到了”当成“回答正确并正确引用”。

## 最佳实践

- 用长度档位 × 证据位置 × 样本量矩阵组织证据。
- 固定随机种子、模板、干扰项和生成参数后再比较。
- 记录证据的 token 偏移与是否完整进入上下文。
- 单独保留 nominal window 与 effective window 的差异记录。
- 把检索、回答、引用三层结论分开交付，便于定位失效环节。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/llm-long-context-evaluation.md](prompts/llm-long-context-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
