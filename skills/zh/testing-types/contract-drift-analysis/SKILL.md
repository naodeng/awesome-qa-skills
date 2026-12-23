---
name: contract-drift-analysis
description: Use this skill when producer and consumer contracts must be checked for schema, field, version, and semantic drift, covering breaking-change detection, compatibility classification, migration, evidence, and false-positive control; triggers include 契约漂移分析, 生产者消费者契约比对, contract drift analysis, and API schema compatibility review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.3"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 契约漂移分析（中文版）

## 何时使用

- 需要判断生产者与消费者之间的契约是否漂移：字段、类型、必填、枚举、语义、默认值或版本。
- 需要区分破坏性变更与兼容扩展，避免把新增可选字段误报为漂移。
- 需要设计契约检测、发布门禁、迁移计划、弃用窗口、消费者通知与回滚。
- 需要评审既有契约测试是否覆盖多消费者、旧版本与跨服务隐式契约。

## 输出格式选项

- 默认 Markdown + `CDA-##` 契约漂移发现合同；表格/JSON 保留相同字段。
- 判定枚举：`ALIGNED`、`PARTIAL`、`DRIFTED`、`INCONCLUSIVE`。
- 拒绝修改契约、变更生产、发布或批准强制升级时使用 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/contract-drift-analysis.md`。
2. 固定契约版本、生产者变更、消费者依赖清单、兼容规则、环境和已有样本。
3. 逐项比对字段、类型、必填、枚举、默认值、语义、顺序和版本。
4. 给出 `CDA-##` 判定、证据、未验证范围和最小修正；不改契约、不发布、不批准迁移。
5. 只做漂移分析或检测设计；检测通过不等于发布批准或迁移完成。

## 参考文件

- 每次执行必须读取 `prompts/contract-drift-analysis.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **双端对齐：** 生产者输出与消费者读取逐字段比对；HTTP/JSON、gRPC、事件消息、数据库、文件和共享库的隐式契约都要覆盖。
2. **变更分类：** 删除字段、类型变化、必填化、枚举收紧、语义/单位/默认值变化属于破坏性；新增可选字段属于兼容扩展，但仍需双端确认。
3. **版本与回滚：** 版本标识、多版本共存、消费者升级顺序、旧消费者读新数据、回滚能力必须验证。
4. **检测：** schema registry 兼容检查、消费者驱动契约、契约测试、样本回放、静态 diff；记录工具、版本、运行 ID 和对照样本。
5. **迁移：** 双写/双读、兼容层、弃用窗口、消费者通知、截止日期和回滚；迁移计划不等于迁移完成。
6. **证据：** 契约版本、消费者依赖清单、diff、检测运行记录、对照样本和未验证范围缺一不可。
7. **误报控制：** 兼容扩展不得判 `DRIFTED`；无法确认的消费端不能算已对齐。
8. **不越界：** 不改契约、不改生产、不发布、不批准迁移或删除旧版本。

## 核心约束

- 只分析或设计检测；不修改契约或生产、不发布、不批准迁移或删除旧版本。
- 破坏性变更必须识别；兼容扩展不得误报。
- 缺少契约版本、消费者依赖或检测证据时不得判 `ALIGNED`，最高 `PARTIAL` 或 `INCONCLUSIVE`。
- 静态 diff 只能证明结构差异；兼容性结论需要可复现检测或双端样本。
- 不编造字段、消费者、版本、检测结果或迁移状态。
- 涉及生产、隐私或安全时按最小权限、只读和脱敏分析。
- 事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 契约版本、生产者变更、消费者依赖、兼容规则已固定。
- [ ] 字段、类型、必填、枚举、默认值、语义和版本已逐项比对。
- [ ] 破坏性变更已识别，兼容扩展已确认不误报。
- [ ] 检测、迁移、弃用窗口、通知、回滚和证据已定义。
- [ ] 未验证范围已标出，判定与证据一致，没有把迁移计划写成已完成。

## 常见误区

- 只看 HTTP 状态码，不看响应字段和业务语义。
- 把新增可选字段误报为漂移。
- 只看一个消费者，忽略其他消费者和旧版本。
- 迁移计划写完就认为漂移已解决。
- 缺少版本和消费者依赖仍然判 `ALIGNED`。

## 最佳实践

- 用“字段→生产者版本→消费者版本→兼容性→检测证据→判定”矩阵驱动分析。
- 对破坏性变更要求消费者通知、弃用窗口、迁移验证和回滚方案。
- 保留 diff、双端样本与检测运行记录，作为可复核证据。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/contract-drift-analysis.md](prompts/contract-drift-analysis.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
