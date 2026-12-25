---
name: ai-test-generation-strategy
description: Use this skill when AI-assisted test generation must be planned before any case is produced, covering risk-based generation scope, oracle strategy, diversity, human review points, cost, and stopping conditions; triggers include AI 测试生成策略, 生成范围规划, AI test generation strategy, and test generation scope planning.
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

# AI 测试生成策略（中文版）

## 何时使用

- 需要在让 AI 批量生成用例之前，先确定按风险生成什么、在哪一层生成、生成多少、何时停止。
- 需求风险与测试预算已经给出，但生成范围的分配依据不清晰。
- 生成结果可能出现同质化、缺少判定依据（Oracle）、无人复核或成本失控。
- 需要回答“这套生成策略是否足以覆盖高风险、可判定、可复核且成本可接受”。

## 输出格式选项

- 默认 Markdown + `ATS-##` 发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`SOUND`、`PARTIAL`、`UNSOUND`、`INCONCLUSIVE`。
- 拒绝执行生成、写入仓库、调用被测系统或批准发布时使用 `NOT_RUN` 与 `未授权`，不得用生成内容冒充执行证据。

## 如何使用

1. 阅读并遵循 `prompts/ai-test-generation-strategy.md`。
2. 固定需求范围、风险清单、测试预算、生成层级、已有用例与资产、复核角色和成功标准。
3. 建立“风险→生成层级/类型→Oracle→多样性→人工复核→成本→停止条件”的分配表。
4. 检查高风险项是否有对应验证层、每个生成批次是否有判定依据和复核点、成本与停止条件是否可执行。
5. 给出 `ATS-##` 判定、分配理由、缺口和最小修正建议；不生成用例、不写测试代码、不执行。

## 参考文件

- 每次执行必须读取 `prompts/ai-test-generation-strategy.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **风险驱动范围：** 每个风险项按影响、可能性、可探测性、合规与安全后果分级，并映射到生成层级（单元、接口、契约、集成、UI、端到端、非功能）与优先级；高风险项只落在低层或仅 UI 层时必须标为缺口。
2. **Oracle 策略：** 每个生成批次必须声明判定依据来源（独立规格、不变量、蜕变关系、参考实现、人工判定）与容差；无 Oracle 的批次不能记为可判定。
3. **多样性：** 明确去重与多样性口径（等价类、边界、状态迁移、组合、失败与异常路径、数据形态、角色与权限组合），设定重复率上限与覆盖缺口检查，避免同一模板换词。
4. **人工复核：** 定义复核对象、抽样比例、门禁位置和复核角色；高风险生成必须逐条复核，不允许只看通过率或自动入库。
5. **成本：** 分别估算生成、复核、执行与维护成本，说明预算上限、超支降级方案和机会成本。
6. **停止条件：** 给出可判定的停止条件（风险覆盖达标、边际增益低于阈值、预算耗尽、重复率超限、连续无新增有效用例、出现不可判定批次），不能只写“生成够了”。

## 核心约束

- 只制定与评估生成策略；不生成用例、不写测试代码、不调用模型、不执行测试、不写入仓库。
- 每次执行只判定本 Skill 的能力；缺少需求风险、预算或判定依据等必要证据时给 `INCONCLUSIVE`，不猜测补全。
- 风险映射、Oracle、多样性、复核、成本、停止条件任一缺失时不得判 `SOUND`。
- 未经授权不得执行、写入仓库、调用被测系统或批准发布；不得把策略写成执行结果。

## 交付前自检

- [ ] 需求范围、风险清单、预算和成功标准已固定。
- [ ] 每个风险项都有生成层级、优先级和覆盖依据。
- [ ] 每个生成批次都有 Oracle 来源与容差。
- [ ] 多样性口径、重复率上限和覆盖缺口检查明确。
- [ ] 人工复核对象、抽样比例、门禁位置和角色明确。
- [ ] 生成、复核、执行、维护成本与停止条件可判定。
- [ ] 判定与证据一致，且没有声称已生成、已执行或已发布。

## 常见误区

- 把所有需求平均分配生成预算，不区分风险。
- 高风险支付或权限项只生成 UI 用例，缺少服务端或接口层验证。
- 用“生成数量”衡量覆盖，不看 Oracle 与多样性。
- 把“AI 生成后自动入库”当成人工复核。
- 只报生成成本，忽略复核、执行与维护成本。
- 没有停止条件，直到预算耗尽才停。

## 最佳实践

- 先做风险分级和生成层级映射，再决定数量与批次。
- 为每个批次固定 Oracle 来源与容差，避免生成后才补判定依据。
- 用风险覆盖率、重复率、缺陷检出和复核返工率四个指标决定下一批。
- 把停止条件写成可观测阈值，便于第三方复核。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-test-generation-strategy.md](prompts/ai-test-generation-strategy.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
