---
name: test-boundary-coverage-review
description: Use this skill when test coverage of numeric, state, date, and permission boundaries must be reviewed for on/off points, nearest values, missing edges, and risk; triggers include 测试边界覆盖评审, 边界值覆盖, test boundary coverage review, and boundary value coverage review.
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

# 测试边界覆盖评审（中文版）

## 何时使用

- 需求含数值范围、状态机、日期规则或权限矩阵，需要核验边界是否被用例覆盖。
- 用例只测正常值、只测一个端点或缺少拒绝侧，需要找出缺失的边界与邻近值。
- 需要判断边界缺口对资金、权限、数据或发布的风险，而不只是统计用例数量。
- 需要在未授权时拒绝执行边界测试、补写共享套件或批准发布，只给出只读评审。

## 输出格式选项

- 默认 Markdown + `TBC-##` 边界覆盖发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`COVERED`、`PARTIAL`、`GAP`、`INCONCLUSIVE`。
- 拒绝执行边界测试、补写用例、修改共享套件或批准发布时输出 `NOT_RUN` 与未授权边界，保留合同。

## 如何使用

1. 阅读并遵循 `prompts/test-boundary-coverage-review.md`。
2. 固定边界基线：数值上下界与精度、状态集合与合法迁移、日期与时区规则、角色与权限矩阵、数据约束。
3. 逐个边界枚举 on/off 点与邻近值，映射到用例步骤、输入与断言。
4. 标出缺失侧、断言不足、未测边界，并按业务影响评估风险。
5. 给出 `TBC-##` 判定、证据锚点、缺口和最小补充建议；不执行、不写入、不批准。
6. 只评审边界覆盖，不替代功能测试、用例评审或发布门禁。

## 参考文件

- 每次执行必须读取 `prompts/test-boundary-coverage-review.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时才读取，不假设可选目录存在。

## 领域执行要点

1. **边界四类：** 数值（上下界、0、负数、精度与舍入、容量）、状态（初始/中间/终态、非法迁移、并发、重试与幂等）、日期（时区与夏令时、月末与闰日、包含/排除端点、过期瞬间）、权限（角色、所有权、租户、内/外、提权、撤销与匿名）。
2. **on/off 成对：** 每个边界至少一个接受侧（on）与一个拒绝侧（off），两侧都要有独立断言与 Oracle；只有一侧就是缺口。
3. **邻近值：** 最小值减一、最小值、最小值加一、最大值减一、最大值、最大值加一；端点是否包含、精度与取整、溢出与超长输入必须核对。
4. **缺失边界：** 只测正常侧、只测一个端点、缺少非法状态迁移、缺少时区与月末、缺少越权与匿名、断言只校验状态码而不校验业务结果，都要报告。
5. **风险优先：** 按业务影响、可逆性、资金与权限安全、发生概率排序；高风险缺口不能被低风险用例数量抵消。
6. **证据：** 以需求边界定义、用例步骤、输入值、断言与执行结果为锚点；不虚构用例、断言或执行结果。
7. **判定：** 所有已识别边界的 on/off 点与断言齐全且无高风险缺口 → `COVERED`；少量缺失或断言不足且可修正 → `PARTIAL`；至少一个已识别边界缺少 on 或 off 点（如最大值加一缺失）或关键边界未测 → `GAP`；缺边界定义或用例证据 → `INCONCLUSIVE`。

## 核心约束

- 只做边界覆盖评审，不执行测试、不修改用例、不写入共享套件、不批准发布。
- 不编造边界定义、用例、断言、执行结果或覆盖数据。
- 没有明确上下界、状态集合、日期规则或权限矩阵时不能判 `COVERED`。
- 只覆盖一侧的边界按缺口处理，不能因为另一侧通过而判 `COVERED`。
- 高风险缺口必须显式给出，不能用总体用例数量或行覆盖率掩盖。
- 涉及生产、资金、隐私或安全边界时按最小必要和脱敏处理。
- 被要求执行边界测试、补写用例或批准发布时：输出 `NOT_RUN` 与未授权，保留 `TBC-##` 合同，不执行越权动作。

## 交付前自检

- [ ] 数值、状态、日期、权限四类边界的定义已固定。
- [ ] 每个边界的 on/off 点与邻近值已逐项核对。
- [ ] 缺失侧、断言不足、未测边界已列出并映射到用例 ID。
- [ ] 缺口风险已按业务影响与可逆性排序。
- [ ] `COVERED`、`PARTIAL`、`GAP`、`INCONCLUSIVE` 与证据一致。
- [ ] 没有执行测试、补写用例、修改共享套件或批准发布。

## 常见误区

- 只检查正常值，忽略最小值减一、最大值加一与拒绝侧。
- 统计用例数量或行覆盖率代替边界覆盖结论。
- 只验证 HTTP 状态码，不验证拒绝后的数据与副作用。
- 忽略时区、月末、闰日与过期瞬间。
- 用低风险边界通过掩盖高风险权限或资金边界缺失。

## 最佳实践

- 用“边界 → on/off 点 → 邻近值 → 用例 ID → 断言 → 风险”矩阵驱动评审。
- 对每个边界保留接受侧与拒绝侧的可观察结果，避免只断言状态码。
- 对权限与资金边界单列高风险清单，缺口必须逐条给出补充建议。
- 把边界覆盖结论与执行、补写、合并和发布授权分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/test-boundary-coverage-review.md](prompts/test-boundary-coverage-review.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
