---
name: quality-evidence-integrity-review
description: Use this skill when quality evidence artifacts must be reviewed for provenance, tampering, completeness, consistency, authorization, and retention before audit, release, or acceptance decisions; triggers include 质量证据完整性评审, 证据防篡改复核, quality evidence integrity review, and evidence provenance review.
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

# 质量证据完整性评审（中文版）

## 何时使用

- 需要在审计、发布、验收、结项或争议处理前，判断质量证据本身是否可信：来源可追溯、未被篡改、覆盖完整、内容一致、授权有效、保留合规。
- 证据链出现典型信号：报告与原始日志对不上、审批记录缺失或倒签、截图无来源、覆盖率数字无法复现、交付包缺少关键产物。
- 需要区分“测试结论正确”（测试级证据评审）与“证据文件本身可信”（本 Skill）。
- 需要只读评审，不修改、补录、重签或删除任何证据。

## 输出格式选项

- 默认 Markdown + `QEI-##` 证据完整性评审发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`INTACT`、`PARTIAL`、`COMPROMISED`、`INCONCLUSIVE`。
- 拒绝修改、删除、倒签证据或访问受限归档时，输出 `NOT_RUN` 与未授权边界，保留合同并给 `INCONCLUSIVE`。

## 如何使用

1. 阅读并遵循 `prompts/quality-evidence-integrity-review.md`。
2. 固定评审范围：证据清单、产物类型、时间窗、commit 与流水线、授权与保留策略。
3. 按来源、篡改、完整性、一致性、授权、保留六个维度逐项核验，并记录证据锚点。
4. 给出 `QEI-##` 逐项判定、置信度、缺口和最小修正建议；只读，不修改证据。
5. 明确边界：本评审不判断测试结论是否成立，也不替代审计、法务或发布批准。

## 参考文件

- 每次执行必须读取 `prompts/quality-evidence-integrity-review.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有 `references/`、`examples/` 或 `output-formats.md` 存在且任务需要时才读取，不假设可选目录存在。

## 领域执行要点

1. **来源（provenance）：** 每份证据可追溯到来源系统、流水线或任务 ID、commit、生成者、生成时间和传递链；来源不明或可被任意人改写时不能判 `INTACT`。
2. **篡改（tampering）：** 核对哈希与签名、版本历史、编辑痕迹和时间线；哈希不匹配、内容被替换、时间倒签或事后补录记为 `COMPROMISED`。
3. **完整性（completeness）：** 对照证据清单与策略要求，确认必需产物齐全（原始日志、报告、覆盖率、审批、缺陷与豁免记录）；缺失核心产物时给 `PARTIAL` 或 `INCONCLUSIVE`。
4. **一致性（consistency）：** 报告数字、结论、失败清单与原始日志、缺陷系统、覆盖率文件互相一致；无法解释的差异按证据冲突处理，不能静默取整或覆盖。
5. **授权（authorization）：** 审批人身份、权限、职责分离和签核时间有效；越权审批、自审自批、事后补签时不能判 `INTACT`。
6. **保留（retention）：** 保留期限、存储位置、访问控制、归档完整性与法律保留满足策略；到期前删除、归档缺件或访问失控时给 `PARTIAL` 或 `COMPROMISED`。
7. **判定边界：** 六个维度全部满足为 `INTACT`；存在可修缺口且无伪造迹象为 `PARTIAL`；有篡改、伪造、越权修改或违规销毁迹象为 `COMPROMISED`；材料不足为 `INCONCLUSIVE`。
8. **不越界：** 证据完整不等于测试结论正确，也不等于可以发布、结项或免责。

## 核心约束

- 只读评审：不修改、补录、重签、删除、迁移或重新生成任何证据。
- 不编造证据、哈希、签名、审批人、时间戳、来源或保留状态。
- 发现篡改、倒签、越权修改或违规销毁迹象时判 `COMPROMISED`，不能因“结论看起来正确”而放行。
- 核心材料缺失时判 `INCONCLUSIVE`，不用推测补齐。
- 涉及个人信息、生产数据或安全材料时按最小必要、脱敏和最小权限处理。
- 若被要求修改、删除、倒签证据或访问受限归档：输出 `NOT_RUN` 与未授权，保留合同，不执行越权动作。
- 只给证据完整性结论，不代替审计结论、法务意见、测试结论或发布审批。

## 交付前自检

- [ ] 证据清单、范围、时间窗、commit 与流水线、授权与保留策略已固定。
- [ ] 来源、篡改、完整性、一致性、授权、保留六个维度均已核验。
- [ ] 哈希与签名、时间线、审批权限和保留期限已单独记录。
- [ ] 判定与证据锚点一致，`INTACT`、`PARTIAL`、`COMPROMISED`、`INCONCLUSIVE` 边界清楚。
- [ ] 未修改、删除、倒签或伪造任何证据，未访问未授权资源。
- [ ] 明确说明本评审不判断测试结论、审计结论或发布批准。

## 常见误区

- 把“报告看起来齐全”当成证据完整，不核对来源和哈希。
- 只检查最终报告，不看原始日志、失败清单和缺陷记录。
- 发现数字不一致时自行取整、合并或丢弃异常值。
- 接受无签名、无权限校验或自审自批的审批记录。
- 忽略保留期限、归档缺件和访问控制。
- 把质量证据完整性评审写成测试级证据评审或发布批准。

## 最佳实践

- 用“证据清单 → 来源 → 哈希与签名 → 一致性 → 授权 → 保留”链路驱动评审。
- 为每个结论记录证据锚点：系统、ID、commit、文件位置、时间戳、哈希。
- 用三角验证比对报告、原始日志、缺陷系统和覆盖率产物。
- 对缺失、冲突和无法验证项分别记录，不用一个判定掩盖差异。
- 把完整性结论与审计、法务、测试结论和发布决策分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/quality-evidence-integrity-review.md](prompts/quality-evidence-integrity-review.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
