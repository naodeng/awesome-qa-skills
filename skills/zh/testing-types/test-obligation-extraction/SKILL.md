---
name: test-obligation-extraction
description: Use this skill when requirements, acceptance criteria, business rules, contracts, or policies must be decomposed into independently judgeable test obligations with preserved sources and testability limits; triggers include 测试义务提取, 测试义务拆解, test obligation extraction, and testable obligation inventory.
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

# 测试义务提取（中文版）

## 何时使用

- 需求、验收标准、业务规则、合同条款或政策需要转换成可独立判定的测试义务。
- 评审现有测试用例、测试计划或缺陷记录时，需要先回答“到底有哪些义务必须被验证”。
- 需求存在复合条件、例外、冲突或不可观察表述，需要保留来源并标出不可测试部分。
- 输入不完整，但仍要交付带来源、假设、信息缺口和人工决策边界的受限义务清单。

## 输出格式选项

- 默认输出 Markdown，按来源、风险、可测试性和交接对象组织。
- 用户要求表格、CSV、JSON 或工单字段时，保留相同的义务字段、来源和证据状态。
- 输出进入自动化流程前，先确认 schema、枚举值、必填项和来源引用格式。

## 如何使用

1. 先阅读并遵循 `prompts/test-obligation-extraction.md`，包括输入审计、拆分规则和输出顺序。
2. 建立来源清单：需求条款、验收标准、业务规则、合同、政策、接口约定和数据约束，并记录版本与位置。
3. 逐条拆分义务：每个义务必须能独立判定真或假；复合验收条件、并列结果和隐含前置条件要拆开。
4. 为每项义务标记可观察结果、判定依据候选、前置条件、例外和可测试性状态。
5. 交付 `TOB-##` 义务清单，明确哪些进入测试设计、哪些需要人工确认，不直接编写用例或执行测试。

## 参考文件

- 每次执行必须读取 `prompts/test-obligation-extraction.md`；它是本 Skill 的完整执行规范。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/`、`scripts/` 或 `output-formats.md`，不要假设不存在的资产。

## 领域执行要点

1. **来源可追溯：** 每条义务至少保留一个来源 ID、路径或原文位置；二手摘要不能替代原文，来源缺失时写 `UNKNOWN`。
2. **原子性：** 一个义务只回答一个可判定命题；把“符合条件且按时且原路退回”拆成资格、时间窗、渠道和状态四个义务。
3. **可观察性：** 记录业务结果、状态变化、对外消息、持久化结果或副作用中的至少一个观察点；只有“系统正确处理”这类表述不足以构成义务。
4. **冲突与未知：** 来源冲突时并列保留，不自行裁决；阈值、优先级、例外和口径缺失时列为待确认，不编造。
5. **交接边界：** 输出供 Oracle 设计、用例设计和覆盖分析使用；本 Skill 不选择断言技术、不写脚本、不执行、不宣布通过。

## 核心约束

- 只提取和结构化测试义务，不替代业务负责人确认规则、优先级、例外或风险接受。
- 不编造需求条款、字段、阈值、状态机、业务规则或执行记录。
- 静态阅读、目录存在或文档齐全只能保留原证据状态，不能升级为已验证或已执行。
- 证据不足时使用待确认、`UNKNOWN`、`NOT_RUN` 或 `NOT_SCORED`，并给出最小补充问题。
- 每条 TOB 必须分别给出可测试性与证据状态字段，值各使用一个枚举 token。若结果标准或操作语义未定义，或规则冲突未裁决，该结果的证据状态为 PENDING；不得写成 PARTIAL / CONFIRMED，也不得仅用自然语言 pending 代替状态字段。
- 涉及生产、隐私或安全时采用最小权限、脱敏材料、mock 或隔离环境，不接触真实个人数据。

## 交付前自检

- [ ] 每条义务都有来源、原文位置、可判定陈述和可观察结果。
- [ ] 复合验收条件已拆分，拆分的理由和依赖关系已记录。
- [ ] 冲突、不可测试项、缺失阈值和待确认问题已单列，未被假设掩盖。
- [ ] `TOB-##` 合同字段完整，并标注证据状态与交接对象。
- [ ] 没有把义务清单写成测试用例、执行结果、全部通过或发布批准。

## 常见误区

- 把需求段落原样抄成“义务”，没有拆成可独立判定的命题。
- 只写正向路径，漏掉例外、边界、状态迁移和失败后的补偿义务。
- 用“验证功能正常”代替可观察结果和判定依据。
- 来源冲突时擅自选一个“看起来合理”的版本。
- 输入不完整时直接拒绝，或反过来补造业务规则。

## 最佳实践

- 先建来源清单，再建义务清单，最后做去重和冲突归并。
- 用最小可判定命题组织义务，避免把多个业务规则塞进一行。
- 让另一名工程师能仅凭 `TOB-##` 清单复现拆分理由并继续设计 Oracle。
