---
name: test-mock-effectiveness-analysis
description: Use this skill when test doubles must be evaluated for whether they hide real failures, covering mock fidelity, contract drift, over-mocking, behavior versus implementation, and failure detection before tests are trusted as evidence; triggers include 测试 Mock 有效性分析, Mock 有效性评审, test mock effectiveness analysis, and mock fidelity review.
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

# 测试 Mock 有效性分析（中文版）

## 何时使用

- 需要判断 Mock、Stub、Spy 或 Fake 是否忠实替代真实依赖，还是掩盖了真实错误。
- 依赖契约、外部服务或数据形状发生变化，需要确认 Mock 是否同步。
- 测试全绿但怀疑是替身过度成功，或断言只看交互而不看可观察结果。
- 需要区分“Mock 配置齐全”与“真实依赖故障时测试会失败”。

## 输出格式选项

- 默认 Markdown + `TME-##` 测试 Mock 有效性发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`EFFECTIVE`、`PARTIAL`、`INEFFECTIVE`、`INCONCLUSIVE`。
- 拒绝修改 Mock、改写被测代码、发起真实外部调用或批准发布时输出 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/test-mock-effectiveness-analysis.md`。
2. 固定被测对象、真实依赖契约、Mock 清单与配置、断言类型、运行证据与版本。
3. 逐条建立“Mock→真实依赖行为→契约面→断言→故障可检测性→证据”映射。
4. 检查保真度、契约漂移、过度 Mock、行为与实现断言、失败可检测性。
5. 给出 `TME-##` 判定、证据、盲区与最小修正建议；不改 Mock、不改代码、不发起真实外部调用。
6. 只分析 Mock 有效性，不替代用例设计评审、测试耦合评审或缺陷定位。

## 参考文件

- 每次执行必须读取 `prompts/test-mock-effectiveness-analysis.md`。
- 需要评测时读取 `evals/eval.yaml` 与 `evals/cases/` 下匹配用例。

## 领域执行要点

1. **保真度：** Mock 是否覆盖真实依赖的契约面：返回结构、错误码与异常、超时与重试、空值与边界、状态变化与副作用；只有成功路径的替身保真度有限。
2. **契约漂移：** 真实 API、schema、字段、枚举、错误语义或版本变更后 Mock 是否同步；缺少真实契约或版本信息时标不确定。
3. **过度 Mock：** 是否 Mock 了自身代码或内部模块、是否把集成边界搬进测试、是否让数据库与消息中间件永不失败；过度 Mock 会掩盖装配与配置错误。
4. **行为与实现：** 断言是否落在可观察结果（返回值、状态、副作用、错误契约），而不是调用次数、顺序或内部参数；实现型断言约束重构且不证明行为。
5. **失败可检测性：** 真实依赖返回错误、超时、重复或脏数据时，测试是否会失败；替身永远成功、错误分支未覆盖或断言弱于故障面时标风险。
6. **判定：** 替身位于真实边界、契约面覆盖、故障可被检测且有证据 → `EFFECTIVE`；有可修盲区如错误分支或超时未覆盖 → `PARTIAL`；替身永远成功、Mock 自身代码、实现型断言掩盖真实错误 → `INEFFECTIVE`；缺 Mock 配置、契约或断言信息 → `INCONCLUSIVE`。
7. **不越界：** 不修改 Mock 或测试、不修改被测代码、不发起真实外部调用、不批准发布。

## 核心约束

- 只做只读分析；不修改 Mock、测试或被测代码，不发起真实外部调用。
- 不编造 Mock 配置、真实契约、故障注入结果或运行记录。
- 替身永远成功且无法让测试失败时，不得判 `EFFECTIVE`。
- Mock 使用本身不是缺陷；缺陷是替身偏离真实契约或掩盖真实失败。
- 缺 Mock 配置、契约或断言证据时判 `INCONCLUSIVE`，不得默认 `EFFECTIVE`。
- 拒绝越权时输出 `NOT_RUN`，保留合同与 Human 边界。

## 交付前自检

- [ ] 被测对象、真实依赖契约、Mock 清单与断言类型已固定。
- [ ] 每个 Mock 已完成“契约面→断言→故障可检测性”映射并给出证据。
- [ ] 契约漂移、过度 Mock、实现型断言与永远成功的替身已检查。
- [ ] 判定与证据一致，`INEFFECTIVE` 指出具体被掩盖的错误路径。
- [ ] 未修改文件、未发起真实调用，`NOT_RUN` 与 Human 边界清楚。

## 常见误区

- 测试通过就认为 Mock 有效。
- 只核对 Mock 返回值类型，不看错误、超时、重试与空值。
- Mock 内部类或自家模块，却以为验证了集成。
- 断言调用次数或顺序，替代对可观察结果的断言。
- 依赖升级后不检查 Mock 契约是否同步。

## 最佳实践

- 用“契约面→Mock 行为→断言→故障注入→证据”矩阵逐条检查。
- 对每个关键 Mock 设计一个真实依赖失败的反向场景，验证测试会失败。
- 把替身限制在真实外部边界，优先断言结果与副作用。
- 把盲区转成最小修正建议，交回测试负责人决策。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/test-mock-effectiveness-analysis.md](prompts/test-mock-effectiveness-analysis.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
