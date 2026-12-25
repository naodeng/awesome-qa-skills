---
name: test-evidence-integrity-review
description: Use this skill when a claim must be checked against a complete evidence chain of source, artifact, hash, run, environment, and approval; triggers include 测试证据完整性评审, 证据链核验, test evidence integrity review, and evidence chain review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.6"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 测试证据完整性评审（中文版）

## 何时使用

- 一个结论声称“测试通过/已修复/已覆盖”，需要核对其证据链是否完整、一致、未缺失。
- 证据分散在报告、日志、哈希、run 记录、追踪矩阵和审批中，需要判断链路上哪一环断了。
- 怀疑日志被篡改、产物被替换、结论超出证据范围或关键来源缺失。
- 需要在发布或质量门禁前，把“证据支持该结论”与“测试是否有效”分开判断。

## 输出格式选项

- 默认输出 Markdown 与 `TEI-##` 合同；表格/JSON 保留相同字段。
- 判定枚举：`SUPPORTED`、`PARTIAL`、`UNSUPPORTED`、`TAMPERED`、`INCONCLUSIVE`。

## 如何使用

1. 阅读并遵循 `prompts/test-evidence-integrity-review.md`。
2. 把结论拆成可核验的主张，逐条建立“主张→证据→产物→哈希→run→来源→审批”链。
3. 检查缺失环节、矛盾、来源归属（可引用 `TPR-##`）和篡改迹象。
4. 给出 `SUPPORTED` / `PARTIAL` / `UNSUPPORTED` / `TAMPERED` / `INCONCLUSIVE` 与缺口。
5. 只评审证据链，不执行测试、不重复来源核验、不做发布审批。

## 参考文件

- 每次执行必须读取 `prompts/test-evidence-integrity-review.md`。
- 已有来源核验结果时可直接引用 `TPR-##`；已有采集清单时引用 `TEC-##`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。

## 领域执行要点

1. **主张先拆小：** “已修复”要拆成代码变更、目标测试通过、回归通过、无越权副作用等可核验主张。
2. **链路完整：** 每条主张至少绑定证据项、产物、哈希、run/来源和审批（如需要）；缺环即 `PARTIAL` 或 `UNSUPPORTED`。
3. **矛盾优先：** 报告与日志、哈希与产物、时间与版本冲突时，先记录矛盾，不选“看起来合理”的一方。
4. **篡改迹象：** 哈希不一致、时间倒序、产物替换、日志截断或签名失败可判 `TAMPERED`，但需说明证据强度。
5. **不越界：** 证据支持结论不等于测试有效、覆盖充分或可以发布。

## 核心约束

- 不执行测试、不修改证据、不重算不了就默认通过、不批准发布。
- 不编造证据项、哈希、run、来源或审批。
- 缺关键证据时 `INCONCLUSIVE`/`UNSUPPORTED`，不能写成 `SUPPORTED`。
- 涉及生产、隐私或安全时使用脱敏证据和最小权限。

## 交付前自检

- [ ] 结论已拆成可核验主张，每条有证据链。
- [ ] 缺失环节、矛盾和无法归属的证据已单列。
- [ ] 篡改迹象有具体证据，不只凭直觉。
- [ ] 判定与证据强度一致，没有超出证据范围。
- [ ] 没有把 `SUPPORTED` 写成测试有效或发布批准。

## 常见误区

- 只看报告结论，不核对日志、哈希和 run。
- 把“文件存在”当成链路完整。
- 发现矛盾后擅自选择一个版本。
- 用证据完整性结论替代测试有效性或发布审批。

## 最佳实践

- 用一张“主张→证据→产物→哈希→run→审批”表驱动评审。
- 引用 `TEC-##`/`TPR-##`，避免重复劳动和口径漂移。
- 让每个判定都能被第三方按证据链复核。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/test-evidence-integrity-review.md](prompts/test-evidence-integrity-review.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
