---
name: test-coverage-illusion-analysis
description: Use this skill when line, branch, function, or statement coverage must be checked against real behavioral verification, assertion strength, unreachable or mocked paths, and mutation evidence to expose coverage that looks high but proves little; triggers include 测试覆盖幻觉分析, 覆盖幻觉评审, 覆盖率真实性分析, test coverage illusion analysis, and coverage validity review.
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

# 测试覆盖幻觉分析（中文版）

## 何时使用

- 行、分支、函数或语句覆盖率被当作质量结论或发布证据，但需要判断这些数字是否真的验证了行为。
- 需要区分“代码被执行”与“行为被断言、错误会被发现”。
- 需要检查弱断言、无断言、只断言 mock、不可达或死代码、被 mock 的依赖、生成代码、跳过测试和覆盖率报告口径。
- 需要评估覆盖率与需求、风险、测试义务的映射，以及变异或故障注入证据是否支持覆盖结论。

## 输出格式选项

- 默认 Markdown + `TCI-##` 发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`REAL`、`PARTIAL`、`ILLUSORY`、`INCONCLUSIVE`。
- 拒绝执行测试或变异、修改测试、批准发布时使用 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/test-coverage-illusion-analysis.md`。
2. 固定覆盖率报告版本、commit、环境、口径与排除项，以及测试源码、断言、mock 边界、变异或故障注入证据。
3. 建立“被覆盖单元→行为或测试义务→断言→判别证据→覆盖结论”映射。
4. 检查覆盖口径、行为映射、断言强度、不可达与被 mock 路径、变异证据和假绿来源。
5. 给出 `TCI-##` 判定、证据、缺口和最小修正；不执行测试或变异、不修改测试、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/test-coverage-illusion-analysis.md`。
- 需要评测时读取 `evals/eval.yaml` 与 `evals/cases/` 下匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时读取，不要假设缺失资源可用。

## 领域执行要点

1. **覆盖口径：** 行、分支、函数、语句或条件覆盖的定义、报告版本、commit、环境、排除项与合并方式；旧报告、部分套件或不同环境不能证明当前版本。
2. **行为映射：** 被覆盖代码要映射到需求、风险或测试义务；getter、配置、日志、异常兜底和生成代码的覆盖不等于业务行为验证。
3. **断言强度：** 无断言、恒真、只查状态码或异常、只断言 mock 调用、快照、过宽匹配、断言实现细节都不构成有效验证。
4. **不可达与被 mock 路径：** 死代码、防御分支和生成代码会抬高分母；mock 掉真实依赖会绕过集成行为；覆盖率包含测试替身本身时要单独说明。
5. **变异证据：** 变异得分、存活变异体、故障注入或负例对照；没有判别证据时，覆盖率只能证明执行，不能证明错误会被发现。
6. **假绿来源：** 跳过、只运行子集、重试后通过、报告合并、陈旧报告、导入即命中、测试选择和排除项都可能让覆盖率虚高。
7. **需求与风险：** 高覆盖不等于高风险义务已覆盖；列出未映射的覆盖与未覆盖的义务。
8. **不越界：** 不生成覆盖率、不运行测试或变异、不做套件冗余分析、不批准发布。

## 核心约束

- 只做静态或证据级评审；不执行测试、变异或故障注入，不修改测试与生产代码，不批准发布或门禁。
- 覆盖率数字不是有效性证据；无断言、弱断言或只覆盖不可达路径时不得判 `REAL`。
- 不可达路径、被 mock 的真实依赖、跳过测试、陈旧或部分报告必须显式降级。
- 关键路径缺少变异或等价负例证据时，不能仅凭覆盖率判 `REAL`。
- 不编造覆盖率、断言、变异结果、运行记录或排除项；证据不足时最高 `INCONCLUSIVE` 或 `PARTIAL`。
- 拒绝越权时输出 `NOT_RUN`，保留合同与 Human 边界。

## 交付前自检

- [ ] 覆盖率报告版本、commit、环境、口径与排除项已固定。
- [ ] 被覆盖单元已映射到行为、需求或测试义务。
- [ ] 断言强度、无断言与弱断言、不可达与被 mock 路径已检查。
- [ ] 变异或等价负例证据、跳过与陈旧报告风险已评估。
- [ ] 判定与证据一致，`REAL` 未用于仅执行未验证的覆盖。
- [ ] 未执行测试或变异，未改代码，未批准发布，`NOT_RUN` 与 Human 边界清楚。

## 常见误区

- 把 100% 行覆盖当成行为已验证。
- 只看覆盖率百分比，不看断言是否检查业务结果。
- 忽略不可达分支、生成代码和被 mock 依赖对分母的抬高。
- 把跳过测试、只跑子集或重试后的通过计入有效覆盖。
- 用快照、状态码或 mock 调用断言替代业务行为断言。

## 最佳实践

- 用“覆盖单元→行为→断言→判别证据→结论”矩阵逐项核对。
- 对高风险模块要求变异或等价负例证据，并记录工具、版本与运行 ID。
- 把覆盖率拆成“已执行”“已断言”“已判别”三层，分别报告。
- 把覆盖幻觉转成最小修正，交回测试设计或实现负责人。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/test-coverage-illusion-analysis.md](prompts/test-coverage-illusion-analysis.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
