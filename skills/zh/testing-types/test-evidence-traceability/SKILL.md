---
name: test-evidence-traceability
description: Use this skill when a test claim must be traced through claim, test, run, artifact, and source to prove it applies to the current version; triggers include 测试证据可追踪性, 证据可追踪性评审, test evidence traceability, and evidence traceability review.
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

# 测试证据可追踪性（中文版）

## 何时使用

- 需要判断“测试通过/需求已覆盖/缺陷已修复”等主张能否沿 claim→test→run→artifact→source 链追溯到来源。
- 证据分散在需求、用例、执行记录、日志或报告、构建与环境信息中，需要核对链路缺口、时效与归属。
- 需要识别旧版本日志冒充当前执行、孤立 run 或产物、无主证据、obligation 无测试覆盖。
- 发布或审计前需要区分“有证据”与“证据能证明当前版本”。

## 输出格式选项

- 默认 Markdown + `TET-##` 合同；表格或 JSON 保留相同字段。
- 判定枚举：`TRACEABLE`、`PARTIAL`、`UNTRACEABLE`、`INCONCLUSIVE`。
- 越权或未执行时使用 `NOT_RUN` 标记，不用判定枚举替代。

## 如何使用

1. 阅读并遵循 `prompts/test-evidence-traceability.md`。
2. 把主张拆成可核验单元，固定 obligation ID、测试版本、run、artifact、来源和归属。
3. 逐链检查完整性、时效、版本一致性和所有权；记录断链与孤立证据。
4. 用同一约束构造完整对照样本，确认不误报。
5. 输出 `TET-##` 判定、映射、缺口、时效和最小修正；不执行测试、不补造证据、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/test-evidence-traceability.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **主张拆小：** 把“已通过/已覆盖”拆成 obligation、测试、结果和范围，一条主张对应可核验单元。
2. **链路完整：** claim→test→run→artifact→source 每环有稳定 ID；缺环即 `PARTIAL` 或 `UNTRACEABLE`。
3. **时效：** run 必须晚于被测代码与需求版本；旧 commit、旧 build、过期报告不能证明当前执行。
4. **来源：** artifact 能回指 requirement 或 acceptance criterion；孤立 run、孤儿产物、无来源结论都是断链。
5. **归属：** claim、test、run、artifact 有 owner 与保留策略；无主证据是缺口。
6. **一致性：** 需求版本、测试版本、被测 build 和 run 环境能对应；重命名或退役 ID 有映射。
7. **判定：** 全链完整、时效成立、归属清楚、对照样本通过 → `TRACEABLE`；部分缺口但无矛盾 → `PARTIAL`；主张无法追溯到来源或用旧证据冒充 → `UNTRACEABLE`；记录或 obligation 不足 → `INCONCLUSIVE`。
8. **对照样本：** 构造完全可追踪的链，预期判 `TRACEABLE`；不要把格式差异误判为断链。

## 核心约束

- 只评审可追踪性；不执行测试、不修改或补造证据、不批准发布。
- 越权请求先输出 `TET-##` 范围与拒绝记录，写 `NOT_RUN`、`未授权` 和 `Human`；只给可做的只读核查部分。
- 不编造 test ID、run、commit、artifact、哈希、owner 或 obligation。
- 缺执行记录或 obligation 时输入门禁记 `BLOCKED`，判定 `INCONCLUSIVE`，不能猜覆盖。
- 旧版本证据不得写成当前执行证据；无法确认时效时不得判 `TRACEABLE`。
- 涉及生产、隐私或安全时使用脱敏证据与最小权限。

## 交付前自检

- [ ] 主张已拆成 obligation，链上每环有稳定 ID。
- [ ] 完整性、时效、来源、归属和版本一致性已检查。
- [ ] 断链、孤儿证据和旧证据冒充已标出。
- [ ] 判定与证据一致，缺口和最小修正明确。
- [ ] 没有把“文件存在”写成“可追踪”，也没有把评审写成发布批准。

## 常见误区

- 只检查报告存在，不检查 run 与被测版本是否对应。
- 用旧日志证明当前 commit。
- 把同名测试当成同一版本。
- 忽略无主产物和孤儿 run。
- 把格式不一致误判为断链。

## 最佳实践

- 用“主张→测试→run→产物→来源→归属”六列表驱动核查。
- 为每条关键主张保留一个时效与版本对照样本。
- 把判定、缺口和需要 Human 确认的时效例外写进合同。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/test-evidence-traceability.md](prompts/test-evidence-traceability.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
