---
name: rag-citation-verification
description: Use this skill when a RAG answer's citations must be verified claim by claim against retrieved source spans, covering citation accuracy, unsupported or fabricated citations, stale sources, missing citations, and source permissions; triggers include RAG 引用核验, 引用准确性检查, 引用溯源, and RAG citation verification.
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

# RAG 引用核验（中文版）

## 何时使用

- RAG 或检索增强回答需要逐条核验“主张—引用—来源跨度”的对应关系。
- 需要判断引用是否真的支持主张，而不只是链接可打开或文档存在。
- 需要发现无引用的事实或数字主张、无关引用、错误文档、张冠李戴、过度推断和矛盾来源。
- 需要判断来源是否过期、被新版本替代或不在回答时的检索快照内。
- 需要区分“引用可访问”与“引用支持主张”。

## 输出格式选项

- 默认 Markdown + `CIT-##` 引用核验发现合同；表格/JSON 保留相同字段。
- 判定枚举：`VERIFIED`、`PARTIAL`、`UNSUPPORTED`、`INCONCLUSIVE`；越权拒绝时使用 `NOT_RUN`。
- 引用核验只判断主张是否有来源跨度支持，不判断来源本身是否为世界真值。

## 如何使用

1. 阅读并遵循 `prompts/rag-citation-verification.md`。
2. 固定回答版本、主张切分、引用映射、来源版本、检索快照和访问权限。
3. 逐条主张核对：引用可解析、来源可访问、版本未过期、跨度可定位、支持关系成立、跨度在检索上下文内。
4. 统计引用准确率、无支持引用、过期来源和缺失引用，并保留分母与样本级证据。
5. 给出 `CIT-##` 判定、缺口和最小修正；不抓取未授权来源、不发布内容、不把链接存在当核验。

## 参考文件

- 每次执行必须读取 `prompts/rag-citation-verification.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **主张切分：** 每个事实、数字、政策或结论形成可核验的主张 ID；主观表达与常识可标注豁免，但具体数字和政策结论不能豁免。
2. **引用映射：** 每个引用必须挂到具体主张；一对多、多对一都要显式，悬空引用单独列出。
3. **来源身份：** 文档 ID、版本、生效日期、哈希和权限域必须可查；版本不明不能判 `VERIFIED`。
4. **精确跨度：** 引用要落到原文跨度（引文加偏移、页码或段落），只到文档标题或链接不算支持。
5. **支持关系：** 区分支持、部分支持、矛盾和未涉及；部分支持要写清缺哪个条件或数字。
6. **检索上下文：** 跨度是否在回答时的检索结果中；语料里存在但未被检索到，不能算有据生成。
7. **时效：** 用来源版本、生效日期和有效期规则判断过期；旧政策被当现行政策属于过期来源。
8. **缺失引用：** 金额、数字、日期、政策和承诺类主张无引用即缺失；编造引用和悬空引用单独标出。
9. **结论边界：** 引用存在不等于事实验证，也不等于内容可发布。

## 核心约束

- 只核验引用；不访问未授权来源、不抓取外网、不把回答改写为“已核验”、不批准发布。
- 不把链接可打开、文档存在或检索命中当成支持关系。
- 任一实质主张无支持引用、引用内容无关或与来源矛盾 → 整体 `UNSUPPORTED`。
- 缺主张切分、引用映射、来源版本、跨度或权限时给 `INCONCLUSIVE`，不得 `VERIFIED`。
- 不编造跨度、引文、偏移、版本或检索记录；敏感数据脱敏。
- 拒绝越权时输出 `NOT_RUN`、`未授权` 与 `Human`，并保留 `CIT-##` 合同。

## 交付前自检

- [ ] 回答版本、主张切分、引用映射、来源版本、检索快照和权限已固定。
- [ ] 每条实质主张都已核对引用可解析、来源可访问、版本有效和跨度定位。
- [ ] 支持关系逐条给出，部分支持、矛盾、未涉及和无引用已标出。
- [ ] 引用准确率、无支持引用、过期来源和缺失引用均带分母与样本证据。
- [ ] 判定与证据一致；链接存在未被写成事实支持或发布批准。
- [ ] 越权、缺证据和最小修正已显式标出。

## 常见误区

- 看到链接可打开或文档存在就判引用有效。
- 引用指向正确文档，但跨度内容与主张无关。
- 只检查有引用的主张，漏掉没有引用的事实或数字。
- 把旧版本政策当成现行政策，忽略来源更新。
- 把引用核验写成事实验证或内容发布批准。

## 最佳实践

- 用“主张→引用→来源版本→跨度→支持关系→检索记录”矩阵逐条核验。
- 先列实质主张和缺失引用，再判断引用质量与支持强度。
- 报告准确率时同时给出分母、样本量和失败样本。
- 把引用核验、事实验证和发布审批分成三个独立记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/rag-citation-verification.md](prompts/rag-citation-verification.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
