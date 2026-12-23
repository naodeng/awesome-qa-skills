---
name: test-execution-evidence-collection
description: Use this skill when a test run must produce traceable evidence such as commands, exit codes, logs, artifacts, hashes, environment, and run identity; triggers include 测试执行证据采集, 执行证据清单, test execution evidence collection, and evidence manifest.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.8"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 测试执行证据采集（中文版）

## 何时使用

- 测试已经或即将执行，需要定义“必须采集什么”才能让结果可复核。
- CI 日志、退出码、产物、环境或运行身份缺失，导致结果无法归因。
- 需要为后续来源核验与完整性评审准备统一证据清单，而不是事后补日志。
- 需要在采集阶段就处理脱敏、保留期限和失败/超时的证据。

## 输出格式选项

- 默认输出 Markdown 清单与 `TEC-##` 合同。
- 用户要求 CSV、JSON 或工单字段时，保留相同字段、状态和缺失项。
- 机器消费前先确认字段枚举、哈希算法和脱敏规则。

## 如何使用

1. 阅读并遵循 `prompts/test-execution-evidence-collection.md`。
2. 固定运行身份：commit/tree、runner/工具版本、环境、时间窗口和触发来源。
3. 按清单采集命令、退出码、stdout/stderr、产物及哈希、环境、清理结果和失败证据。
4. 对未采集项标记原因与影响；缺失退出码、请求身份或产物时不得声称完整。
5. 默认在最终回复中完整交付 `TEC-##` 清单与交接说明；只有用户明确要求文件时才创建文件，不能只报告文件名或用创建文件的声明代替清单内容。不执行测试、不判断通过、不核验来源。

## 参考文件

- 每次执行必须读取 `prompts/test-execution-evidence-collection.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **运行身份先于日志：** commit/tree、run_id、runner 版本、环境和时间窗口缺失时，日志无法绑定到本次执行。
2. **命令与退出码：** 记录实际命令、工作目录、退出码和信号；只有日志没有退出码是 `INCOMPLETE`。
3. **产物哈希：** 对报告、截图、trace、JUnit/JSON 结果计算哈希并记录算法；哈希缺失则来源不可核验。
4. **失败与中断同样采集：** 超时、环境错误、取消和夹具失败都要保留原始输出，不能只留“失败”二字。
5. **脱敏与保留：** 采集前定义敏感字段、脱敏方式、访问范围和保留期限；不采集真实凭据或个人数据。

## 核心约束

- 只定义与整理采集，不执行测试、不修改代码、不判断 PASS/FAIL、不做来源核验或完整性结论。
- 不编造日志、退出码、哈希、环境或运行身份；缺失项必须是 `MISSING` 并说明影响。
- 过期或来源不明的产物只能标记为待核验，不能写成本次执行证据。
- 涉及生产、隐私或安全时使用脱敏、最小权限和隔离环境。

## 交付前自检

- [ ] 运行身份、命令、退出码、日志、产物哈希、环境和时间窗口均已覆盖或标记缺失。
- [ ] 失败、超时、取消和清理结果有原始证据。
- [ ] 脱敏、访问范围和保留期限已说明。
- [ ] 每个缺失项都有原因、影响和最小补采动作。
- [ ] 没有把采集清单写成执行通过或发布结论。

## 常见误区

- 只保存控制台摘要，不保存命令、退出码和原始产物。
- 用最新日志替代失败运行的日志。
- 产物没有哈希，后续无法证明是否被修改。
- 为了“干净”删掉失败输出或敏感字段之外的上下文。

## 最佳实践

- 先定义证据清单，再启动运行。
- 用 run_id + commit + 哈希把日志与产物绑定。
- 让下游的来源核验与完整性评审可以直接消费 `TEC-##`，无需重新猜采集口径。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/test-execution-evidence-collection.md](prompts/test-execution-evidence-collection.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
