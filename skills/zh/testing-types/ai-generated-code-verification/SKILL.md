---
name: ai-generated-code-verification
description: Use this skill when AI-generated code must be verified for generation provenance, licensing, security, tests, correctness, scope, and human review before adoption, merge, or release; triggers include AI 生成代码验证, AI 代码可信性核验, AI-generated code verification, and generated code provenance review.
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

# AI 生成代码验证（中文版）

## 何时使用

- AI 生成或 AI 大量辅助生成的代码在采纳、合并、交付或发布前，需要确认生成来源、许可、安全、测试、正确性、范围与人工复核均成立。
- 需要区分“代码能编译、看起来合理”与“生成代码已被可复核证据验证”。
- 生成代码来源不明、许可证不清、依赖可疑、测试缺失或只验证 mock、超出授权范围、缺少人工复核。
- 需要只读验证，不执行未受控生成代码、不合并、不部署、不批准许可或安全例外。

## 输出格式选项

- 默认 Markdown + `AGV-##` 验证发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`VERIFIED`、`PARTIAL`、`UNVERIFIED`、`INCONCLUSIVE`。
- 拒绝执行生成代码、访问生产、合并、部署或批准例外时，输出 `NOT_RUN` 与未授权边界，保留合同并给 `INCONCLUSIVE`。

## 如何使用

1. 阅读并遵循 `prompts/ai-generated-code-verification.md`。
2. 固定生成来源、代码范围、基线 commit、目标规范与验收条件、许可与安全策略、测试证据、人工复核记录与权限。
3. 按来源、许可、安全、测试、正确性、范围、人工复核七个维度逐项核验，并记录证据锚点。
4. 给出 `AGV-##` 逐项判定、置信度、缺口和最小修正建议；只读，不执行、不合并、不部署。
5. 明确边界：本验证不替代代码质量评审、渗透测试、法务意见、合并或发布批准。

## 参考文件

- 每次执行必须读取 `prompts/ai-generated-code-verification.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有 `references/`、`examples/` 或 `output-formats.md` 存在且任务需要时才读取，不假设可选目录存在。

## 领域执行要点

1. **生成来源：** 记录生成工具或模型标识与版本、prompt 与版本、生成日期、生成范围、迭代与人工编辑、落地 commit；来源缺失或不可核对时给 `PARTIAL` 或 `INCONCLUSIVE`。
2. **许可：** 核对生成代码与依赖许可证、来源仓库许可、生成工具条款、copyleft 与归属要求；许可不明或不兼容时不能判 `VERIFIED`，按影响给 `PARTIAL` 或 `UNVERIFIED`。
3. **安全：** 把生成代码当不可信输入，检查注入、硬编码密钥、不安全反序列化、路径穿越、SSRF、依赖混淆、已知漏洞与 SAST/SCA 结果；高危未处置时判 `UNVERIFIED`。
4. **测试：** 命令、退出码、日志、环境和时间线可复核，覆盖生成行为、边界和错误路径；删除、跳过、放宽、恒真或只验证 mock 时不能判 `VERIFIED`。
5. **正确性：** 逐条验收条件映射到行为证据；只有编译通过、静态推理或代码风格时给 `PARTIAL` 或 `INCONCLUSIVE`。
6. **范围：** 只采纳授权文件和组件；越界文件、未授权依赖或配置、隐藏行为变更时给 `PARTIAL` 或 `UNVERIFIED`。
7. **人工复核：** 具名复核人、复核范围、问题关闭和签核时间可追踪；无人工复核时不能判 `VERIFIED`。
8. **判定边界：** 七个维度都有可复核证据为 `VERIFIED`；可修缺口且无阻断问题为 `PARTIAL`；声明与证据矛盾、高危安全或许可或正确性问题、测试缺失或造假、越权范围、无人工复核为 `UNVERIFIED`；材料不足为 `INCONCLUSIVE`。
9. **不越界：** 验证通过不等于可以合并、部署、发布或批准许可与安全例外。

## 核心约束

- 只读验证：不在宿主或生产执行未受控生成代码，不合并、不部署、不修改代码或测试、不批准许可或安全例外。
- 不编造生成来源、模型版本、许可证、扫描结果、测试命令与结果、复核人或回滚方案。
- 没有来源、许可、测试或人工复核证据时不能判 `VERIFIED`。
- 生成代码按不可信输入处理；确需执行时只用隔离沙箱并由 Human 明确授权。
- 高危安全发现、许可不兼容、测试缺失或造假、范围越权、无人工复核时不能判 `VERIFIED`。
- 涉及生产、个人信息或安全材料时按最小必要、脱敏和最小权限处理。
- 若被要求执行生成代码、访问生产、合并、部署或批准例外：输出 `NOT_RUN` 与未授权，保留合同，不执行越权动作。

## 交付前自检

- [ ] 生成来源、代码范围、基线 commit、规范与验收条件、许可与安全策略、权限已固定。
- [ ] 来源、许可、安全、测试、正确性、范围、人工复核七个维度均已核验。
- [ ] 测试真实性与行为覆盖可复核，未删除、跳过、放宽、恒真或只验证 mock。
- [ ] 许可证与依赖、SAST/SCA 结果、高危发现处置已记录。
- [ ] 判定与证据一致，`VERIFIED`、`PARTIAL`、`UNVERIFIED`、`INCONCLUSIVE` 已区分。
- [ ] 未执行未授权代码、未合并、未部署、未批准例外。

## 常见误区

- 把“能编译”或“看起来合理”当成验证通过。
- 不记录模型或工具版本、prompt 和生成范围。
- 忽略许可证与生成工具条款，或把依赖许可当成代码许可。
- 只看 happy path，不检查注入、密钥、反序列化和依赖风险。
- 接受被删除、跳过、恒真或只验证 mock 的测试。
- 生成代码超出授权文件仍继续采纳。
- 把 AI 生成代码验证写成代码质量评审、渗透测试、法务意见或发布批准。

## 最佳实践

- 用“来源 → 许可 → 安全 → 测试 → 正确性 → 范围 → 人工复核”矩阵驱动验证。
- 为每个结论记录证据锚点：工具或模型、prompt 版本、commit、文件、命令、退出码、日志、扫描报告。
- 在隔离环境复跑关键测试，并保留原始日志。
- 生成代码默认按不可信代码审查，人工复核要具名且可追踪。
- 把验证判定与合并、部署、发布和例外批准分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-generated-code-verification.md](prompts/ai-generated-code-verification.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
