---
name: test-oracle-validation
description: Use this skill when a test oracle must be validated for authoritative derivation, independence from the implementation under test, fault discrimination, and false-pass risk before its results are trusted; triggers include 测试 Oracle 验证, 判定依据有效性评审, test oracle validation, and oracle effectiveness review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 测试 Oracle 验证（中文版）

## 何时使用

- 需要判断一个测试的 Oracle（判定通过或失败的依据）是否真的有效，而不只是存在。
- Oracle 来自需求条款、业务不变量、验收标准、规范、冻结的黄金数据或独立手算值，需要核验来源权威性与版本。
- 需要确认 Oracle 能检出目标缺陷，而不是无论实现对错都通过（恒真或假 Oracle）。
- 需要检查 Oracle 是否循环依赖被测实现、是否容差或匹配过宽、是否只覆盖快乐路径。
- 需要在信任测试结论、进入门禁或发布评审前，先判断 Oracle 为有效、部分有效、无效或证据不足。

## 输出格式选项

- 默认 Markdown + `TOV-##` 测试 Oracle 验证发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`VALID`、`PARTIAL`、`INVALID`、`INCONCLUSIVE`。
- 拒绝执行变异测试、修改测试或生产代码、批准发布时使用 `NOT_RUN`，不得伪造判定。

## 如何使用

1. 阅读并遵循 `prompts/test-oracle-validation.md`。
2. 固定 Oracle 对象、需求或不变量来源及版本、被测行为、可观察后置条件、故障模型和已有证据。
3. 建立“需求/不变量→Oracle→可观察结果→目标故障→证据”映射。
4. 检查权威性、独立性、判别力（变异或负例证据）、假通过风险、覆盖范围与歧义处理。
5. 给出 `TOV-##` 判定、证据、缺口和最小修正；不执行测试、不改代码、不批准发布。
6. 只验证 Oracle，不重做 Oracle 设计；设计缺失时标为范围外或缺口。

## 参考文件

- 每次执行必须读取 `prompts/test-oracle-validation.md`。
- 需要评测时读取 `evals/eval.yaml` 与 `evals/cases/` 下匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不要假设缺失资源可用。

## 领域执行要点

1. **权威来源：** 每个 Oracle 至少映射到一个需求条款、验收标准、业务规则、状态机、SLA 或冻结黄金数据；记录来源、版本和适用范围。
2. **独立性：** 期望值不得由被测函数、其内部辅助函数或同一错误实现生成；黄金值要有独立来源和生成记录。
3. **判别力：** 对目标缺陷做变异或注入等价错误后 Oracle 必须失败，同时用正确实现确认不会恒失败；未运行时按证据不足处理。
4. **假通过风险：** 恒真断言、只断言状态码或无异常、过宽容差、过宽正则、吞掉异常、无条件更新快照、硬编码当前输出都属于假 Oracle。
5. **覆盖与后置条件：** 成功、失败、边界、空值、权限拒绝、并发或重试、无副作用等后置条件都要有对应 Oracle。
6. **歧义与冲突：** 需求模糊或需求与实现冲突时不得自行选真值；记录冲突并按证据判 `PARTIAL` 或 `INCONCLUSIVE`。
7. **证据可复现：** 记录 Oracle 版本、需求版本、故障模型、变异工具与运行 ID、负例样本和对照运行。
8. **不越界：** Oracle 验证不等于 Oracle 设计、断言有效性分析或 Mock 有效性评估；也不批准发布。

## 核心约束

- 只验证 Oracle；不设计或重写 Oracle、不执行测试或变异、不修改测试与生产代码、不批准发布或门禁。
- 不编造需求条款、不变量、期望值、变异结果、运行记录或用户意图。
- 静态阅读最多证明结构与独立性；缺少判别证据时不得给关键 Oracle 判 `VALID`，最高 `PARTIAL`。
- 需求与实现冲突时不得自行选真值；记录冲突并标 `INCONCLUSIVE` 或 `PARTIAL`。
- 不把“测试通过”或“断言存在”当成 Oracle 有效。
- 拒绝越权时输出 `NOT_RUN`，保留合同与 Human 边界。

## 交付前自检

- [ ] Oracle 对象、需求或不变量来源及版本、被测行为与故障模型已固定。
- [ ] 权威性、独立性、判别力、假通过风险、覆盖与歧义均已检查。
- [ ] 变异或负例证据与缺口显式引用，未运行证据没有被写成已验证。
- [ ] 判定与证据一致，`VALID` 未用于缺少判别证据的 Oracle。
- [ ] 未执行测试、未修改代码、未批准发布，`NOT_RUN` 与 Human 边界清楚。

## 常见误区

- 把“有断言”当成“Oracle 有效”。
- 用被测函数或同源辅助函数计算期望值，形成循环 Oracle。
- 只断言 HTTP 200 或无异常，错误业务结果仍然通过。
- 容差或匹配过宽，掩盖目标缺陷。
- 静态阅读后直接判 `VALID`，忽略未运行的变异证据。

## 最佳实践

- 用“需求/不变量→Oracle→可观察结果→目标故障→证据”矩阵逐条验证。
- 对关键 Oracle 要求变异或等价负例证据，并记录工具、版本与运行 ID。
- 对每个 Oracle 写明成功、失败、边界与副作用后置条件。
- 把 Oracle 缺口转成最小修正建议，交回设计或实现负责人。
