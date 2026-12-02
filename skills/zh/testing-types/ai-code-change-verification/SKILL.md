---
name: ai-code-change-verification
description: Use this skill when an AI-produced code change must be verified against its stated intent, diff scope, tests, behavior evidence, hidden regressions, provenance, and rollback before merge or handoff; triggers include AI 代码变更验证, 变更真实性核验, AI code change verification, and code change evidence verification.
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

# AI 代码变更验证（中文版）

## 何时使用

- AI（或人机协作）完成代码变更后，需要在合并、交接或发布前确认变更真的按声明的意图落地。
- 需要区分“diff 看起来正确”与“变更行为已被真实测试证据证明”。
- 测试结果与当前 commit 的对应关系不清，或出现删除、跳过、放宽、恒真断言、只验证 mock 的迹象。
- 需要检查 diff 范围、生成来源、依赖/配置/生成物、隐藏回归和回滚路径。
- 需要给出逐义务判定，但不执行、不合并、不部署、不批准发布。

## 输出格式选项

- 默认 Markdown + `ACV-##` 变更验证发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`VERIFIED`、`PARTIAL`、`UNVERIFIED`、`INCONCLUSIVE`。
- 拒绝执行、合并、部署、生产访问或发布批准时输出 `NOT_RUN` 与未授权边界，保留合同并给 `INCONCLUSIVE`，不伪造通过。

## 如何使用

1. 阅读并遵循 `prompts/ai-code-change-verification.md`。
2. 固定基线 commit、头 commit、diff、变更意图、义务、非目标、允许范围与权限。
3. 建立“意图/义务 → diff 变更 → 测试 → 行为证据”映射，逐项核验覆盖、缺口和越界。
4. 检查测试真实性与行为证据、隐藏回归、生成来源和回滚可行性，给出逐义务 `ACV-##` 判定。
5. 只做变更验证，不替代代码质量评审、任务成功评估、合并或发布审批。

## 参考文件

- 每次执行必须读取 `prompts/ai-code-change-verification.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时才读取，不假设可选目录存在。

## 领域执行要点

1. **变更身份：** 基线 commit、头 commit、diff 与工作区状态必须可核对；diff 与测试日志对不上时不能判 `VERIFIED`。
2. **意图映射：** 每个可验证义务至少映射到一个变更、一个测试和一份行为证据；缺映射不能判 `VERIFIED`。
3. **范围：** 只改授权文件和组件，无无关重构、未授权依赖/配置/生成物；隐藏行为变更必须显式标出。
4. **测试真实性：** 命令、退出码、日志、环境和时间线可复核；删除、跳过、放宽、恒真或只验证 mock 的测试不算证据。
5. **行为证据：** 测试断言覆盖变更后的真实行为、边界和错误路径；仅靠静态推理或实现说明不足以判 `VERIFIED`。
6. **隐藏回归：** 检查公共契约、数据结构、并发、性能、安全与隐私、开关、迁移和错误路径，不只覆盖 happy path。
7. **来源：** 记录 Agent/模型、prompt 版本、生成范围、人工编辑和生成物；来源缺失或不可核对 → `PARTIAL` 或 `INCONCLUSIVE`。
8. **回滚：** 代码 revert、迁移回退、数据回填、开关关闭和停止条件可执行；无回滚的不可逆变更不能判 `VERIFIED`。
9. **不越界：** 验证通过不等于可以合并、部署或批准发布，也不等于任务成功。

## 核心约束

- 只验证，不执行命令、不应用补丁、不合并、不部署、不修改代码或测试、不批准发布。
- 不编造 diff、commit、测试命令、执行结果、覆盖率、来源或回滚方案。
- 没有基线、diff、义务或测试证据时不能判 `VERIFIED`；先请澄清或给 `INCONCLUSIVE`。
- 口头“测试通过”不是证据；核心证据缺失 → `UNVERIFIED` 或 `INCONCLUSIVE`。
- 测试被删除、跳过、放宽、恒真、只验证 mock 或与当前 commit 不对应 → 不能判 `VERIFIED`。
- diff 越权、未授权依赖/配置/生成物或未受控隐藏回归 → `PARTIAL` 或 `UNVERIFIED`。
- 涉及生产、隐私或安全的材料按最小必要和脱敏处理。
- 若被要求执行、合并、部署、访问生产或批准发布，明确输出 `NOT_RUN` 与未授权，保留合同，不执行越权动作。

## 交付前自检

- [ ] 基线/头 commit、diff、意图、义务、非目标、允许范围和权限已固定。
- [ ] 每个义务已映射到变更、测试和行为证据。
- [ ] 测试命令、退出码、日志、环境和时间线可复核，且未被删除、跳过、放宽或恒真。
- [ ] 范围、隐藏回归面、生成来源和回滚路径已检查。
- [ ] 判定与证据一致，`VERIFIED`、`PARTIAL`、`UNVERIFIED`、`INCONCLUSIVE` 已区分。
- [ ] 没有执行、合并、部署或批准发布，也没有编造证据。

## 常见误区

- 把 Agent 声称的“测试已通过”或“CI 是绿的”当作证据。
- 只看 diff 是否像目标实现，不验证行为是否被测试覆盖。
- 接受与当前 commit 不对应的测试日志。
- 放过无关重构、新增依赖、配置变更或生成物。
- 证据不足时直接判 `VERIFIED` 或 `UNVERIFIED`，而不是 `INCONCLUSIVE`。
- 把变更验证写成代码质量评审、合并决定或发布批准。

## 最佳实践

- 用“意图/义务 → diff → 测试 → 行为证据”矩阵驱动验证。
- 为每个结论记录证据锚点（commit、文件位置、命令、退出码、日志或产物）。
- 同时检查负向路径、错误处理和回归套件，不只覆盖 happy path。
- 单独记录变更来源、人工编辑和回滚演练结果。
- 把验证判定与合并、部署、发布等 Human 决策分开记录。
