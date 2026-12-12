---
name: ai-test-scenario-generation
description: Use this skill when AI-assisted scenario discovery must turn business journeys, risks, actors, and rules into reviewable test scenarios with triggers, observable outcomes, and oracle hooks; triggers include AI 测试场景生成, 场景挖掘, AI test scenario generation, and risk-based scenario coverage.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.4"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI 测试场景生成（中文版）

## 何时使用

- 业务旅程、需求条款与风险已给出，需要产出可复核的测试场景，而不是可执行用例或测试代码。
- 需要按风险分配场景，避免高风险旅程、权限组合、异常路径被单一路径（happy path）掩盖。
- 需要每个场景都写明 actor、触发条件、可观察结果与 oracle hook，能独立判定通过或失败。
- 需要发现场景缺口、同质化、无法判定的场景，并在转成用例前安排人工复核。

## 输出格式选项

- 默认 Markdown + `ASG-##` 测试场景发现合同；表格或 JSON 保留相同字段。
- 如果输入不足以支持任何可判定场景，输出 `ASG-00` 输入缺口发现项（不是测试场景），列出缺失材料与最小补充项，并判为 `INCONCLUSIVE`；不得为凑编号而编造场景。
- 判定枚举：`SUFFICIENT`、`PARTIAL`、`INSUFFICIENT`、`INCONCLUSIVE`。
- 结尾必须且只能输出一行 `OVERALL_VERDICT: <枚举>`；场景级令牌和对其他判定的说明不能代替总体结论。
- 拒绝执行、写入仓库、调用被测系统或批准发布时使用 `NOT_RUN` 与 `未授权`，不得用场景描述冒充执行证据。

## 如何使用

1. 阅读并遵循 `prompts/ai-test-scenario-generation.md`；它是本 Skill 的完整执行规范。
2. 固定业务旅程、需求与验收条件版本、风险清单、角色与权限、状态模型、数据约束、已有场景、oracle 来源和授权边界；若资料不足以支撑任何可判定场景，输出 `ASG-00` 输入缺口发现项并判 `INCONCLUSIVE`。
3. 按风险分配场景，逐条输出 actor、触发条件、主流程、可观察结果、oracle hook、数据与状态、优先级。
4. 检查风险与验收条件覆盖、异常与边界、状态迁移、权限组合、多样性、重复率和覆盖缺口。
5. 给出 `ASG-##` 判定、缺口、人工复核点和最小修正建议；不生成可执行测试、不执行、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/ai-test-scenario-generation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **风险驱动覆盖：** 按影响、可能性、可探测性、合规与安全后果给风险分级，把每个高风险项和每条验收条件映射到至少一个场景；高风险只出现在单一路径或只读场景时必须标为缺口。
2. **actor、触发条件与结果：** 每条场景必须写明谁触发、前置状态与触发条件、主流程、可观察结果、数据与状态变化；缺少其中任一项的场景不能记为可判定。
3. **Oracle hook：** 每条场景都挂接独立判定依据（业务不变量、状态机终态、持久化记录、支付流水一致性、事件或通知、权限结果），并写清容差与反例；没有 oracle hook 的场景不能判 `SUFFICIENT`。
4. **多样性：** 覆盖正常、异常、边界、状态迁移、权限组合、数据形态、重复提交与并发等维度；设定去重规则和重复率上限，避免同一路径换词。
5. **覆盖缺口：** 单列未被任何场景覆盖的风险与验收条件，说明原因（未知、冲突、超出范围、不可观测）和补足条件，不能用“已覆盖”一笔带过。
6. **人工复核：** 高风险场景逐条复核，中低风险可按抽样；场景只是候选设计，转成用例、执行和发布都必须经过 Human 决策。

## 核心约束

- 只生成测试场景设计；不生成可执行测试代码、不调用模型批量产出用例、不执行、不写入仓库、不修改需求、不批准发布。
- 每次执行只判定本 Skill 的能力；缺少旅程、需求版本、风险清单、状态模型或 oracle 来源等必要证据时给 `INCONCLUSIVE`，不猜测补全。
- `ASG-00` 只用于没有任何可判定场景的输入缺口，不是测试场景，也不代替已能设计的 `ASG-01` 等场景。
- 高风险项或验收条件没有场景覆盖、场景缺少 actor/触发条件/可观察结果/oracle hook、或缺口未单列时，不得判 `SUFFICIENT`。
- 不编造需求条款、角色、状态、风险等级、覆盖结论或 oracle；需求与实现冲突时单列，不自行选定真值。
- 未经授权不得执行、写入仓库、调用被测系统或批准发布；不得把场景清单写成执行结果或覆盖率证据。

## 交付前自检

- [ ] 旅程、需求与验收条件版本、风险清单、角色、状态模型与 oracle 来源已固定。
- [ ] 每个高风险项和验收条件都映射到场景，缺口已单列并说明原因。
- [ ] 每条场景都有 actor、触发条件、可观察结果与 oracle hook。
- [ ] 正常、异常、边界、状态迁移、权限组合与数据形态的覆盖已检查。
- [ ] 去重规则与重复率上限明确，没有模板换词。
- [ ] 人工复核对象、抽样比例与门禁位置明确。
- [ ] 判定与证据一致，且没有声称已生成可执行测试、已执行或已发布。

## 常见误区

- 只输出 happy path，异常、边界和权限组合靠“类似场景”带过。
- 场景只有步骤，没有可观察结果和 oracle hook，无法判断通过或失败。
- 用角色名称代替 actor 与触发条件，把客服和会员的操作混在一条场景里。
- 用场景数量衡量覆盖，不检查风险与验收条件映射。
- 把需求与代码冲突自行裁定成一种“正确行为”。
- 把 AI 生成的场景直接当成已评审用例或发布证据。

## 最佳实践

- 先做旅程与风险分级，再按风险分配场景数量与优先级。
- 用“风险/验收条件→场景→oracle hook→复核”矩阵驱动覆盖检查。
- 为每条场景固定一个可观察结果和一个反例，避免事后补判定依据。
- 把重复率、缺口数量和复核返工率作为下一轮场景补全的依据。
- 场景评审与用例编写、执行、发布审批分开记录。
