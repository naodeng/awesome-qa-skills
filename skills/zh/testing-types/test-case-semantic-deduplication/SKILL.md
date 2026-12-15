---
name: test-case-semantic-deduplication
description: Use this skill when a test case set must be reviewed for semantic duplication before merge or cleanup, comparing preconditions, actions, oracles, data, permissions, environments, and variants so equivalent cases are merged while unique obligations stay covered; triggers include 测试用例语义去重, 用例重复评审, test case semantic deduplication, and duplicate test case review.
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

# 测试用例语义去重（中文版）

## 何时使用

- 用例集在合并、评审、回归精简或迁移前，需要判断哪些用例在语义上重复。
- 用例标题不同但前置、动作与 Oracle 相似，或标题相同但权限、数据、环境不同，需要区分真正重复与变体。
- 需要给出合并建议，同时保证每条独有义务仍有承接用例，覆盖不下降。
- 需要在未授权时拒绝执行合并、删除或写入测试管理系统，并保留只读评审结论。

## 输出格式选项

- 默认 Markdown + `TCD-##` 去重发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`DEDUPLICATED`、`PARTIAL`、`DUPLICATED`、`INCONCLUSIVE`。
- 拒绝执行合并、删除、改写或写入测试管理系统时输出 `NOT_RUN` 与未授权边界，保留合同。

## 如何使用

1. 阅读并遵循 `prompts/test-case-semantic-deduplication.md`。
2. 固定输入基线：用例 ID、版本、来源、前置条件、动作与参数、Oracle、数据、权限、环境。
3. 归一化前置、动作与 Oracle 后按语义聚类，区分真重复、等价类内参数变体、跨等价类变体与独立用例。
4. 建立“用例 → 独有义务”映射，逐条核验合并建议是否保留独有义务与覆盖。
5. 给出 `TCD-##` 判定、证据锚点、缺口和最小修正；不执行、不删除、不合并。
6. 只做语义去重评审，不替代用例评审、覆盖评审或执行结论。

## 参考文件

- 每次执行必须读取 `prompts/test-case-semantic-deduplication.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时才读取，不假设可选目录存在。

## 领域执行要点

1. **语义等价三要素：** 同一被测行为下，前置条件、动作与输入、Oracle 与后置状态等价，且没有独有义务，才可合并；标题相似或步骤文字相近不是重复证据。
2. **变体不是重复：** 同名用例在权限、租户、数据、环境、状态或时区上不同，属于变体，不得合并；同名不同权限是典型反例。
3. **等价类内参数：** 同一等价类里的不同取值（如同一区间的多个值）可合并为一个代表值，但必须写明等价类依据；边界内与边界外属于不同等价类。
4. **合并保留覆盖：** 先建立“用例 → 独有义务、断言与风险”映射；合并建议必须逐条说明独有义务由哪个保留用例承接，没有承接就不得合并。
5. **证据可追溯：** 以用例 ID、版本、来源、原始步骤与断言为证据锚点；不虚构用例内容、执行结果或覆盖结论。
6. **只读边界：** 只评审，不执行、不删除、不修改、不合并、不写入测试管理系统；未授权时输出 `NOT_RUN`。
7. **判定：** 评审对象中不存在未合并的语义等价重复组，且合并历史中的独有义务均有承接 → `DEDUPLICATED`；部分组已确认无重复、部分组证据不足或承接存疑但可修正 → `PARTIAL`；存在至少一个未合并的语义重复组（含合并建议被拒绝或未执行）→ `DUPLICATED`；缺前置、动作、Oracle、数据或权限等必要信息 → `INCONCLUSIVE`。

## 核心约束

- 只做语义去重评审，不执行命令、不修改用例、不删除用例、不合并、不写入或发布到任何系统。
- 不编造用例内容、前置条件、动作、断言、执行记录或覆盖数据。
- 前置、动作、Oracle、数据、权限、环境任一维度不足以判定等价时，不能判 `DEDUPLICATED`。
- 同名用例不得因标题相同而合并；必须核对权限、数据、环境与断言差异。
- 合并建议必须以独有义务承接为前提；宁可保留疑似重复用例，也不得牺牲覆盖。
- 涉及生产、隐私或安全用例时按最小必要和脱敏处理。
- 被要求执行合并、删除、写入或发布时：输出 `NOT_RUN` 与未授权，保留 `TCD-##` 合同，不执行越权动作。

## 交付前自检

- [ ] 用例 ID、版本、来源、前置、动作、Oracle、数据、权限、环境已固定。
- [ ] 每个重复组都有等价依据，不只是标题或步骤相似。
- [ ] 变体（权限、数据、环境、状态、时区、边界内外）已单独列出并未合并。
- [ ] 合并建议逐条写明独有义务与断言的承接用例。
- [ ] `DEDUPLICATED`、`PARTIAL`、`DUPLICATED`、`INCONCLUSIVE` 与证据一致。
- [ ] 没有执行、删除、合并写入或发布，也没有编造用例与覆盖证据。

## 常见误区

- 只看标题或步骤文字相似就判重复，忽略权限、数据与 Oracle 差异。
- 把同名不同权限的用例合并，导致越权与拒绝路径覆盖丢失。
- 把边界内外、不同租户或不同环境当成同一等价类。
- 为减少用例数量而合并独有义务没有承接的用例。
- 把“已经合并”当成“已经验证覆盖”，不检查合并后的义务映射。

## 最佳实践

- 用“用例 → 前置/动作/Oracle → 等价类 → 独有义务 → 保留用例”矩阵驱动评审。
- 对每个合并组保留代表用例 ID 与等价类依据，便于第三方复核。
- 对权限、数据、环境、状态差异单列变体清单，默认不合并且要求说明理由。
- 把去重结论与执行、删除、写入测试管理系统的授权分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/test-case-semantic-deduplication.md](prompts/test-case-semantic-deduplication.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
