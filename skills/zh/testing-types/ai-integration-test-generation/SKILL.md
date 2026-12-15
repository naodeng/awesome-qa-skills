---
name: ai-integration-test-generation
description: Use this skill when AI-generated integration tests must exercise real component boundaries, contracts, data handoff, failure modes, stub fidelity, isolation, and semantic assertions instead of mocked happy paths; triggers include AI 集成测试生成, 集成测试生成评审, AI integration test generation, and boundary interaction testing.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.7"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI 集成测试生成（中文版）

## 何时使用

- 需要用 AI 为多个组件、服务或模块的真实边界交互生成集成测试，而不是再写一个单元测试或端到端脚本。
- 已有组件契约、依赖清单、消息/数据库/HTTP 边界和失败行为，需要转成可执行的集成测试设计与代码草案。
- 生成结果可能只覆盖 happy path、把被测边界替换成过度 mock、共享状态互相污染，或断言只看“无异常/200”。
- 需要判断生成的集成测试能否真正穿过边界、验证数据交接与错误传播，并且可隔离、可重复运行。

## 输出格式选项

- 默认 Markdown + `AIG-##` 发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`ACCEPTED`、`PARTIAL`、`REJECTED`、`INCONCLUSIVE`。
- 结尾必须且只能输出一行 `OVERALL_VERDICT: <枚举>`；逐项判定和解释中提到的令牌不能代替总体结论。
- 拒绝执行、写入仓库、调用真实依赖或生产时使用 `NOT_RUN` 与 `未授权`，不得用生成内容冒充执行证据。

## 如何使用

1. 阅读并遵循 `prompts/ai-integration-test-generation.md`。
2. 固定被测边界、组件契约、依赖清单与失败行为、数据模型、环境、允许的 stub、隔离条件、成功标准和授权范围。
3. 为每个边界生成契约用例、数据交接、失败传播、stub 保真、隔离与断言，并标注真实依赖与替身。
4. 检查生成结果是否穿过真实边界、替身是否掩盖错误传播、测试是否可独立重复运行、断言能否区分正确与错误实现。
5. 给出 `AIG-##` 判定、边界覆盖矩阵、缺口和最小修正；不执行测试、不写入仓库、不调用生产。

## 参考文件

- 每次执行必须读取 `prompts/ai-integration-test-generation.md`；它是本 Skill 的完整执行规范。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **边界契约：** 每个边界写明两侧组件、交互方向、输入/输出、类型与编码、错误体、超时、重试、顺序和版本语义及契约来源；只测组件内部实现不算集成测试。
2. **数据交接：** 覆盖请求→处理→持久化/消息→消费的每一跳，包括 ID 传播、字段映射、金额精度、时区、null/缺省、状态迁移和编码；在两侧可观察处断言。
3. **失败模式：** 覆盖依赖错误、超时、不可用、部分失败、重试、重复投递、乱序、脏数据和错误翻译，以及补偿或回滚；仅断言“抛异常”不够。
4. **Stub 保真：** 明确替换什么、为什么替换、替身与真实契约的一致性校验、状态性和默认值；不得 stub 被测边界本身，也不得让替身掩盖错误传播。
5. **隔离：** 使用独立数据、临时库/队列、随机端口或容器、每例清理，并控制时间、随机和网络；测试顺序无关且可重复。
6. **断言：** 从契约与业务不变量推导 Oracle，断言两侧可观察结果、副作用、调用次数、错误体与错误传播、补偿与回滚；不能用无异常、日志或 200 代替。
7. **判定边界：** 边界真实、覆盖完整、隔离可重复、断言可区分时给 `ACCEPTED`；有可修缺口给 `PARTIAL`；边界被替换、只测 happy path、断言无效或无法隔离给 `REJECTED`；证据不足给 `INCONCLUSIVE`。

## 核心约束

- 只生成集成测试设计与代码草案；不执行测试、不写入仓库、不修改被测代码、不调用真实第三方依赖或生产。
- 每次执行只判定本 Skill 的能力；缺少契约、依赖失败行为或可观察结果等必要证据时给 `INCONCLUSIVE`，不猜测补全。
- 被测边界被 stub、断言无法区分正确/错误实现、隔离缺失或失败传播未覆盖时不得给 `ACCEPTED`；核心边界失效给 `REJECTED`。
- 不得把生成代码、静态检查或 stub 结果写成执行通过、覆盖率或发布证据。
- 涉及真实数据、凭据或第三方依赖时使用占位符、最小权限和隔离环境。

## 交付前自检

- [ ] 边界清单、组件契约、依赖与失败行为、环境、stub 规则和成功标准已固定。
- [ ] 每个边界都有契约、数据交接、失败模式、隔离和语义断言。
- [ ] stub 只替换外部依赖，并有契约一致性与错误传播校验。
- [ ] 测试可独立、重复运行，清理以及时间/网络控制明确。
- [ ] 断言来自契约与不变量，能区分正确实现和错误实现。
- [ ] 判定与证据一致，且没有声称已执行、已写入或已发布。

## 常见误区

- 把组件内部单元测试或端到端 UI 脚本当作集成测试。
- 为了稳定把被测边界本身 mock 掉。
- 只测成功路径，不验证依赖错误如何传播。
- 断言只看“没有异常”或 HTTP 200。
- 共享数据库、固定端口或固定时间导致测试顺序依赖。
- 把生成的测试代码存在当成测试通过。

## 最佳实践

- 先画边界与数据流，再为每条契约生成正例、负例和失败传播用例。
- 用契约测试或契约一致的 stub 校验替身保真。
- 为每个测试固定数据与清理，做到可重复、可并行。
- 让断言同时覆盖“发生了什么”和“没有发生什么”。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-integration-test-generation.md](prompts/ai-integration-test-generation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
