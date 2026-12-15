---
name: ai-test-generation-benchmarking
description: Use this skill when AI test generators must be compared under pinned tasks, datasets, and metrics, including generation quality, cost, comparability, and leakage; triggers include AI 测试生成基准评估, 测试生成基准, ai test generation benchmarking, and test generation benchmark.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.5"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI 测试生成基准评估（中文版）

## 何时使用

- 需要比较两个或多个 AI 测试生成器、模型版本、提示词策略或工具链在测试生成任务上的表现。
- 需要先判断比较是否可比：任务集、数据集、指标、判定器、环境和预算是否钉住。
- 需要同时评估生成质量与成本，而不是只比较生成数量或表面通过率。
- 需要检查泄漏、污染和基准定向调优，避免把记忆或过拟合当成泛化能力。
- 需要为选型、回归或采购评审提供可复核的基准结论，但不替代采购决策或发布批准。

## 输出格式选项

- 默认 Markdown + `ATB-##` 基准评估合同；表格或 JSON 保留相同字段与判定。
- 默认使用中文回答；用户明确要求其他语言时遵循。
- 判定枚举：`COMPARABLE`、`PARTIAL`、`INCOMPARABLE`、`INCONCLUSIVE`。
- 可比性状态：`PINNED`、`PARTIAL`、`UNPINNED`，并说明偏差与影响边界。

## 如何使用

1. 阅读并遵循 `prompts/ai-test-generation-benchmarking.md`。
2. 固定对比对象、生成器版本、任务集、数据集、指标、判定器、环境、预算和时间窗。
3. 核对任务与数据是否钉住、指标是否可复算、成本口径是否完整、泄漏检查是否执行。
4. 分别评估生成质量、失败类型、单位有效测试成本和可比性，给出 `ATB-##` 判定。
5. 只评审基准与可比性，不运行生成器、不调用模型、不发布排名或采购结论。

## 参考文件

- 每次执行必须读取 `prompts/ai-test-generation-benchmarking.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/` 或 `scripts/`，不要假设不存在的资产。

## 领域执行要点

1. **任务钉住：** 任务 ID、来源、版本或哈希、选择标准、难度分布和留出集必须固定；临时替换任务会破坏可比性。
2. **数据集与 Oracle：** 数据集 commit、fixture、期望产物、判定器版本和验收阈值要一致；Oracle 改变时不能直接比较分数。
3. **指标可复算：** 明确有效性、可执行性、Oracle 保持、缺陷检出、覆盖、变异得分、误报和偶发性的定义与分母。
4. **成本完整：** 计入模型调用、token、重试、基础设施和人工复核时间；用每个有效测试或每个被接受测试的成本，而不是每个生成测试的成本。
5. **可比性受控：** 同一任务集、数据集、环境、模型版本、提示预算、判定器和时间窗；任何偏差都要记录并限定结论范围。
6. **泄漏与污染：** 检查任务与训练数据重叠、已见样例、基准定向调优和记忆迹象；无法排除时降级判定，不默认干净。
7. **失败分类：** 编译失败、运行失败、断言错误、Oracle 漂移、重复用例、偶发失败和过拟合要分开计数。
8. **判定：** 任务/数据/指标/判定器全部钉住且证据充分 → `COMPARABLE`；有受限偏差但可界定 → `PARTIAL`；关键口径不一致 → `INCOMPARABLE`；证据不足 → `INCONCLUSIVE`。

## 核心约束

- 只做静态基准评审，不运行生成器、不调用模型、不下载数据集、不执行生成的测试。
- 不编造分数、成本、版本、任务集、泄漏检查结果或人工评审结论。
- 生成数量、原始通过率或单次演示不能代表生成质量；无效测试和重试必须计入成本。
- 任务集、数据集、指标或判定器不一致时判 `INCOMPARABLE` 或 `PARTIAL`，不能静默给出排名。
- 输入完全没有任务集、数据集、指标或判定器时判 `INCONCLUSIVE`，只有已提供的钉住口径彼此不一致时才判 `INCOMPARABLE`。
- 涉及专有代码、个人数据或凭据时使用脱敏材料和最小权限，不输出明文密钥或真实用户数据。
- 判定不等于采购决定、模型上线批准或发布授权。

## 交付前自检

- [ ] 对比对象、生成器版本、任务集、数据集、指标、判定器、环境和预算已固定。
- [ ] 生成质量、失败类型、成本口径、可比性和泄漏检查均有证据与判定。
- [ ] 单位成本按有效或被接受测试计算，重试和人工复核已计入。
- [ ] 偏差、污染风险、未验证项和对结论的影响边界已列出。
- [ ] 没有把基准评估写成排名发布、采购决定或上线批准。

## 常见误区

- 只比较生成用例数量或原始通过率，不检查有效性和 Oracle 保持。
- 两个生成器使用不同任务集、数据集版本或判定器，却直接比较分数。
- 成本只算 token，忽略重试、基础设施和人工复核。
- 不做泄漏检查，把训练集命中或基准定向调优当成能力提升。
- 把一次演示或最好一轮结果当成稳定基准。

## 最佳实践

- 先冻结任务集、数据集、指标和判定器，再开始比较。
- 用“任务 → 指标 → 分母 → 成本 → 失败类型 → 泄漏”矩阵组织结论。
- 为每个对比对象保留运行清单、版本哈希和原始产物引用。
- 把基准结论、选型建议和采购决策分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-test-generation-benchmarking.md](prompts/ai-test-generation-benchmarking.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
