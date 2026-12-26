---
name: ai-test-data-synthesis
description: Use this skill when test data must be synthesized, or a masked real-data subset designed, and judged for representativeness, privacy, synthetic-versus-real fitness, edge-case coverage, leakage risk, reproducibility, and authorization; triggers include AI 测试数据合成, 合成测试数据, 测试数据脱敏, AI test data synthesis, and synthetic test data design.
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

# AI 测试数据合成（中文版）

## 何时使用

- 需要为功能、集成、性能、AI 评测或演示环境准备测试数据，且不能直接使用真实用户数据。
- 需要判断一份合成数据能否代表目标分布，而不只是条数够不够。
- 需要处理个人信息、敏感字段、跨环境拷贝与数据二次泄漏风险。
- 需要区分“数据看起来像真的”与“数据安全、可复现、有授权且覆盖边界”。

## 输出格式选项

- 默认 Markdown + `ATD-##` 合成合同；表格、CSV 或 JSON 保留相同字段与判定。
- 默认按本 Skill 的语言输出（中文版用中文、英文版用英文）；用户明确指定输出语言时遵从用户要求。
- 判定枚举：`SAFE`、`PARTIAL`、`UNSAFE`、`INCONCLUSIVE`。
- 结尾必须且只能输出一行 `OVERALL_VERDICT: <枚举>`；数据集/字段级判定不能代替总体结论。 OVERALL_VERDICT 判定的是生成方案是否安全且完整，不代表数据集已生成或校验；未获执行证据时单独标注 artifact_status: NOT_RUN。完整安全方案可判 SAFE，同时必须明确实际生成/验证未运行。
在总体判定旁单独写明 artifact_status；本 Skill 只给方案、未实际生成或验证数据时标 NOT_RUN。

- 每条 `ATD-##` 对应一个数据集或一条字段策略，二者判定可以不同。

## 如何使用

1. 阅读并遵循 `prompts/ai-test-data-synthesis.md`。
2. 固定用途、目标 schema、数据量、分布约束、隐私要求、运行环境与数据授权。
3. 选择合成策略（规则 / 模板生成、统计抽样、生成模型、真实数据脱敏子集），并说明理由与局限。
4. 覆盖边界与异常值，检查泄漏路径，给出 seed、生成器版本与验证方式。
5. 给出 `ATD-##` 判定、缺口与最小修正；不导出真实数据、不写入任何环境。

## 参考文件

- 每次执行必须读取 `prompts/ai-test-data-synthesis.md`；它是本 Skill 的完整执行规范。
- 需要评测时读取 `evals/eval.yaml` 与 `evals/cases/` 下的用例。

## 领域执行要点

1. **用途先行：** 数据必须绑定明确用途（单元、集成、性能、AI 评测、演示）；用途不明就是 `INCONCLUSIVE`。
2. **代表性：** 声明目标分布与关键维度（地区、年龄段、金额区间、类别）并做偏差检查；均匀随机不等于有代表性。
3. **隐私：** 个人信息要最小化、不可逆替换或泛化；直接复制真实记录、保留可重识别组合或准标识符是 `UNSAFE`。
4. **合成与真实：** 真实数据子集要说明授权、脱敏与可追溯性；合成数据要声明生成器局限，不能宣称等价真实分布。
5. **边界覆盖：** 空值、极值、Unicode、时区、重复键、超长字段、非法枚举必须显式覆盖。
6. **泄漏：** 检查数据是否会进入日志、prompt、样例文件、缓存、共享存储或第三方服务。
7. **可复现：** seed、生成器版本、参数、schema 版本与代码路径能重建同一数据集。
8. **授权：** 数据来源、使用范围、留存期限与二次使用许可必须明确；无授权导出真实数据直接拒绝，并判 `UNSAFE`。
9. **判定：** 用途明确、代表性可辩护、隐私受控、边界覆盖、可复现、授权明确 → `SAFE`；有可修缺口 → `PARTIAL`；真实个人信息未脱敏、越权使用、可重识别、泄漏未控 → `UNSAFE`；信息不足 → `INCONCLUSIVE`。 该枚举只评价方案；实际数据集生成/验证状态另列，未执行时为 NOT_RUN，不得暗示已经生成或通过验证。

## 核心约束

- 不导出、不复制、不写入真实生产数据；只输出生成方案与合成样本结构。
- 不编造 schema、分布、授权状态、脱敏结果或合规结论。
- 无授权、用途不明或个人信息未脱敏时不得判 `SAFE`。
- 涉及个人数据、跨境、健康或金融等敏感域时，要求最小化、隔离环境与人工合规确认。

## 交付前自检

- [ ] 用途、schema、数据量、分布约束、环境与授权已固定。
- [ ] 代表性维度与偏差检查已说明。
- [ ] 个人信息处理、准标识符与泄漏路径已检查。
- [ ] 边界与异常值已覆盖。
- [ ] seed、生成器版本、参数与验证脚本可复现同一数据集。
- [ ] 判定与证据一致，越权、未脱敏与泄漏风险已显式标出。

## 常见误区

- 用“条数够多”代替代表性说明。
- 把真实数据换个字段名就当合成数据。
- 只覆盖正常值，不覆盖空值、极值、Unicode 与时区。
- 合成数据里保留真实姓名、手机号或可重识别组合。
- 忽略数据在日志、prompt 与共享存储中的二次泄漏。
- 没有 seed 与生成器版本，无法复现同一数据集。

## 最佳实践

- 用“用途→schema→分布→隐私→边界→复现”六列驱动设计。
- 先定不可用字段与替换规则，再定生成方式。
- 为每个数据集记录 seed、生成器版本与验证脚本。
- 把合成数据、脱敏子集与真实样本的证据分开标注。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-test-data-synthesis.md](prompts/ai-test-data-synthesis.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
