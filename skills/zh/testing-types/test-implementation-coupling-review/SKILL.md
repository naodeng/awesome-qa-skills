---
name: test-implementation-coupling-review
description: Use this skill when a test suite must be reviewed for coupling to private internals, mocks, and implementation details, covering brittle assertions, refactor sensitivity, and behavior-versus-structure before tests are trusted as behavior evidence; triggers include 测试实现耦合评审, 测试脆弱性评审, test implementation coupling review, and brittle test review.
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

# 测试实现耦合评审（中文版）

## 何时使用

- 需要判断测试是否绑定私有实现、内部调用顺序、Mock 交互或数据结构，而不是可观察行为与契约。
- 需要评估行为等价重构后测试是否仍应通过，识别重构敏感和假失败风险。
- 需要评审 Mock 或 Stub 是否过度使用、是否验证交互而非结果、是否掩盖真实错误。
- 需要区分“测试失败说明行为变了”与“测试失败只说明实现变了”。
- 需要在合并、重构或升级依赖前给出解耦、部分解耦、耦合或证据不足的判定。

## 输出格式选项

- 默认 Markdown + `TIC-##` 测试实现耦合评审发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`DECOUPLED`、`PARTIAL`、`COUPLED`、`INCONCLUSIVE`。
- 拒绝修改测试或生产代码、执行重构、批准合并或发布时使用 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/test-implementation-coupling-review.md`。
2. 固定评审范围、测试清单、被测契约、允许的实现变化、Mock 策略与已有证据。
3. 建立“断言或依赖→被依赖元素→契约还是内部→等价重构是否应通过→证据”映射。
4. 检查内部符号、私有方法、调用顺序或次数、Mock 交互、脆断言、实现细节快照、时序与选择器。
5. 给出 `TIC-##` 判定、证据、耦合点、重构风险与最小解耦建议；不改测试、不改代码、不批准合并。
6. 只评审耦合，不替代缺陷定位、断言有效性或 Mock 有效性分析。

## 参考文件

- 每次执行必须读取 `prompts/test-implementation-coupling-review.md`。
- 需要评测时读取 `evals/eval.yaml` 与 `evals/cases/` 下匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **契约面：** 公共 API 或协议、业务规则、可观察输出、状态与副作用、错误契约；依赖这些不算耦合。
2. **内部面：** 私有方法或字段、内部类与模块布局、调用顺序与次数、SQL 或查询形状、日志文本、缓存键、DOM 结构与样式类、框架内部对象；依赖这些是耦合候选。
3. **Mock 耦合：** 验证交互次数或顺序、Mock 返回由实现推导值、Mock 覆盖真实集成边界、Stub 永远成功、Mock 与实现同源。
4. **脆断言：** 整页或整对象快照、精确字符串或时间或 ID、过窄选择器、sleep 等待、异常类型与消息过严、浮点全等。
5. **重构敏感性：** 行为等价的重命名、抽取、移动、算法替换、批处理合并、依赖升级是否破坏测试；有重构证据优先，否则按依赖结构推断并标置信度。
6. **行为与结构：** 断言是否表达用户或调用者可观察结果；测试名与断言是否描述行为而非实现步骤。
7. **判定：** 断言与依赖只落在契约且等价重构不破坏测试 → `DECOUPLED`；主体行为化但有少量可修内部依赖 → `PARTIAL`；依赖私有实现、内部结构或 Mock 交互且等价重构会破坏 → `COUPLED`；缺测试、契约或实现信息 → `INCONCLUSIVE`。
8. **不越界：** 不修改测试、不重构生产、不执行测试、不批准合并或发布。

## 核心约束

- 只评审；不修改测试或生产代码、不执行重构或测试、不批准合并或发布。
- 不编造测试代码、依赖关系、重构结果或运行证据。
- 行为等价重构会破坏的测试不得判 `DECOUPLED`。
- 仅凭命名猜测耦合不够；需要断言、Mock 配置、依赖引用或运行证据。
- 缺少测试、契约或实现信息时判 `INCONCLUSIVE`，不得默认 `DECOUPLED`。
- 拒绝越权时输出 `NOT_RUN`，保留合同与 Human 边界。

## 交付前自检

- [ ] 评审范围、测试清单、被测契约、允许变化与 Mock 策略已固定。
- [ ] 每个断言或依赖已分类为契约或内部，并给出证据。
- [ ] Mock 交互、脆断言、实现细节快照与重构敏感性已检查。
- [ ] 判定与证据一致，`COUPLED` 指出具体耦合点与假失败路径。
- [ ] 未修改代码、未执行重构，`NOT_RUN` 与 Human 边界清楚。

## 常见误区

- 测试全绿就认为解耦。
- 把 Mock 使用本身当耦合，忽略它是否位于真实边界。
- 只看断言，不看测试对内部符号、调用顺序和数据的依赖。
- 把“重构后测试要改”当成正常维护，而不是耦合信号。
- 用精确快照或日志文本断言，把实现细节固化。

## 最佳实践

- 用“断言或依赖→被依赖元素→契约或内部→重构影响→证据”矩阵逐条分类。
- 对高风险测试给出行为等价重构场景，验证假失败路径。
- Mock 只保留在真实外部边界，并优先断言结果与副作用。
- 把耦合点转成最小解耦建议，交回测试负责人决策。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/test-implementation-coupling-review.md](prompts/test-implementation-coupling-review.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
