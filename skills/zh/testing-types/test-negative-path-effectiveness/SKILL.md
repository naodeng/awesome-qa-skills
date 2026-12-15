---
name: test-negative-path-effectiveness
description: Use this skill when negative-path tests for invalid input, failure handling, permission denial, dependency failure, recovery, and no-side-effect behavior must be judged for real rejection coverage, oracle strength, and false-green risk; triggers include 测试负向路径有效性, 负向路径有效性评审, 负向测试有效性, test negative path effectiveness, and negative path test review.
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

# 测试负向路径有效性（中文版）

## 何时使用

- 负向用例数量、通过率或异常覆盖率看起来正常，但需要判断它们是否真的触发了拒绝、失败、权限拒绝与恢复路径。
- 需要区分“测试报错或返回非 2xx”与“拒绝契约、状态不变、无副作用、可恢复”都被验证。
- 需要检查无效输入、依赖失败、权限边界、超时重试、并发冲突、幂等与补偿是否被有效覆盖。
- 需要评估负向测试的 Oracle 强度、假绿风险，或为发布门禁提供可复核的负向路径证据。

## 输出格式选项

- 默认 Markdown + `TNE-##` 发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`EFFECTIVE`、`PARTIAL`、`INEFFECTIVE`、`INCONCLUSIVE`。
- 拒绝执行、攻击、改测试或批准发布时使用 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/test-negative-path-effectiveness.md`。
2. 固定被测对象、版本、负向路径清单、错误契约、权限矩阵、依赖故障模型、恢复预期和已有证据。
3. 建立“负向路径→触发条件→预期拒绝或失败→可观察结果→Oracle→证据”映射。
4. 检查路径触发、拒绝契约、无副作用、权限与租户边界、恢复补偿、Oracle 强度与假绿风险。
5. 给出 `TNE-##` 判定、证据、缺口和最小修正；不执行测试、不修改测试或生产代码、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/test-negative-path-effectiveness.md`。
- 需要评测时读取 `evals/eval.yaml` 与 `evals/cases/` 下匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时读取，不要假设缺失资源可用。

## 领域执行要点

1. **路径清单：** 无效、缺失、类型、范围、格式输入，未认证、越权、跨租户，重复与冲突，依赖超时、错误、部分失败，资源耗尽，并发冲突，重试、幂等与补偿。
2. **真实触发：** 确认请求到达目标校验分支，而不是被网关、schema 校验、鉴权中间件、测试桩或跳过标记提前拦截；记录触发证据。
3. **拒绝契约：** 断言错误码、错误类型、消息契约、HTTP 状态、业务状态与审计记录；只断言“抛异常、非 200 或失败”不构成有效 Oracle。
4. **无副作用：** 验证数据库、队列、事件、缓存、配额、审计与外部调用未被写入或已正确补偿；拒绝后状态保持不变。
5. **权限与租户：** 区分 401 与 403、角色、资源属主、租户隔离和最小权限；不能用管理员账号替身证明普通用户被拒绝。
6. **恢复与补偿：** 超时、重试、幂等、回滚、熔断、状态恢复与重复副作用；恢复成功不能只看返回 200。
7. **假绿风险：** 测试被跳过、异常被吞、只断言异常类型、mock 永远失败、错误路径未执行、全局处理器掩盖错误、无副作用未验证。
8. **不越界：** 负向路径有效性不等于正向路径有效性、覆盖率真实性、渗透测试或测试设计；也不批准发布。

## 核心约束

- 只做静态或证据级评审；不执行测试、攻击、故障注入或变异，不修改测试与生产代码，不批准发布或门禁。
- 不编造请求、响应、错误码、权限矩阵、运行记录、日志或副作用。
- 没有触发与断言证据时不得判 `EFFECTIVE`；关键路径未验证时最高 `PARTIAL`。
- 拒绝越权时输出 `NOT_RUN`，保留合同与 Human 边界。
- 涉及生产、隐私或安全时使用脱敏材料、隔离环境和模拟账户。

## 交付前自检

- [ ] 负向路径清单、错误契约、权限矩阵和故障模型已固定。
- [ ] 每条路径有真实触发证据，而不是仅有用例名称或通过状态。
- [ ] 拒绝契约、无副作用、权限与租户、恢复补偿均已检查。
- [ ] Oracle 强度与假绿风险明确，`EFFECTIVE` 未用于无证据路径。
- [ ] 未执行测试、攻击或变异，未改代码，未批准发布，`NOT_RUN` 与 Human 边界清楚。

## 常见误区

- 把“返回 4xx 或抛异常”当成负向路径有效。
- 只验证错误消息，不验证状态未改变和无副作用。
- 用管理员账号或 mock 替身证明权限拒绝。
- 负向测试被跳过、被重试掩盖，或断言被全局异常处理器吞掉。
- 只统计负向用例数量，不看是否覆盖权限、恢复与依赖失败。

## 最佳实践

- 用“路径→触发→拒绝契约→无副作用→恢复→证据”矩阵逐条评审。
- 为每条关键负向路径要求错误契约与状态不变的双重断言。
- 记录触发请求、响应、日志与数据快照，让第三方能复核拒绝确实发生。
- 把缺口转成最小修正，交回测试设计或实现负责人。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/test-negative-path-effectiveness.md](prompts/test-negative-path-effectiveness.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
