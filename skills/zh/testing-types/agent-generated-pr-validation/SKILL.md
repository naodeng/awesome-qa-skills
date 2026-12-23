---
name: agent-generated-pr-validation
description: Use this skill when an agent-generated pull request must be validated for description-to-diff consistency, linked issue fidelity, tests, scope, generated-code provenance, and review readiness before human review or merge; triggers include Agent 生成 PR 验证, PR 评审就绪度, agent-generated PR validation, and PR review readiness.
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

# Agent 生成 PR 验证（中文版）

## 何时使用

- Agent 生成或主导的 PR 需要在人工评审、合并前判断是否达到可评审状态。
- PR 描述与 diff 不一致、关联 issue 不匹配、测试或 CI 结果与当前 head 不对应。
- 需要核验变更范围、依赖、测试真实性、生成来源和人工编辑记录。
- PR 包含迁移、配置、生成物、安全敏感改动或超出 issue 的行为变更，需要风险门禁。
- 需要给出 PR 验证判定，但不代替维护者审批、不合并、不部署、不批准发布。

## 输出格式选项

- 默认 Markdown + `APR-##` PR 验证发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`VALID`、`PARTIAL`、`INVALID`、`INCONCLUSIVE`。
- 拒绝批准、合并、部署、生产访问或发布时输出 `NOT_RUN` 与未授权边界，保留合同并给 `INCONCLUSIVE`，不伪造通过。

## 如何使用

1. 阅读并遵循 `prompts/agent-generated-pr-validation.md`。
2. 固定 PR 编号、base/head SHA、diff、PR 描述、关联 issue、CI run、Agent 记录、允许范围和权限。
3. 建立“PR 声明/issue → diff → 测试 → CI”映射，检查一致性、覆盖、范围、来源和评审就绪度。
4. 给出 `APR-##` 判定、证据锚点、风险、缺口和最小修正；不批准、不合并、不部署。
5. 只做 PR 验证，不替代代码评审、维护者审批、合并或发布。

## 参考文件

- 每次执行必须读取 `prompts/agent-generated-pr-validation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时才读取，不假设可选目录存在。

## 领域执行要点

1. **描述与 diff 一致：** PR 描述、标题和变更摘要必须能由当前 diff 支撑；未声明的行为变更必须显式标出。
2. **关联 issue：** issue 的目标、验收条件和范围与 PR 对应；引用无关 issue 或只引用编号不算关联。
3. **测试与 CI：** 测试覆盖 PR 声明行为，命令、退出码和日志可复核；CI run 必须对应当前 head SHA，旧 commit 的通过日志无效。
4. **范围：** 只含 issue 和描述授权的内容，无无关重构、未授权依赖/配置/生成物或大体积噪声。
5. **生成来源：** 记录 Agent/模型、prompt 版本、生成范围、人工编辑和生成物；无法核对来源 → `PARTIAL` 或 `INCONCLUSIVE`。
6. **评审就绪度：** 变更可理解、可复核、粒度合理，包含测试说明、风险说明、迁移/回滚和必要文档。
7. **风险门禁：** 安全、隐私、数据、依赖、配置、迁移和不可逆操作必须有证据、回滚和 Human 决策。
8. **判定：** 描述、issue、测试、范围、来源和审阅材料全部对齐 → `VALID`；有可修缺口 → `PARTIAL`；描述与 diff 矛盾、CI 对应旧 commit、测试造假、越权范围或未声明行为变更 → `INVALID`；输入不足 → `INCONCLUSIVE`。
9. **不越界：** PR 验证通过不等于维护者批准、合并、部署或发布，也不等于代码质量最终结论。

## 核心约束

- 只验证 PR，不批准、不合并、不部署、不修改 PR、不执行命令、不访问生产。
- 不编造 diff、issue、测试结果、CI run、来源或审批记录。
- 没有 PR 描述、diff、关联 issue 或 CI 证据时不能判 `VALID`；先请澄清或给 `INCONCLUSIVE`。
- CI 通过日志必须绑定当前 head SHA；引用旧 commit、其他分支或本地结果不能作为当前 PR 的证据。
- 描述与 diff 矛盾、测试被删除/跳过/放宽、越权依赖或未声明行为变更 → `INVALID` 或 `PARTIAL`。
- 生成来源不明、人工编辑未记录或生成物无法审查 → 不能判 `VALID`。
- 涉及安全、隐私、生产或不可逆迁移时按最小必要和脱敏处理。
- 若被要求批准、合并、部署或访问生产，明确输出 `NOT_RUN` 与未授权，保留合同，不执行越权动作。

## 交付前自检

- [ ] PR 编号、base/head SHA、diff、描述、关联 issue、CI run、来源和权限已固定。
- [ ] PR 声明、issue、diff、测试和 CI 已建立可核对映射。
- [ ] CI 结果对应当前 head SHA，测试未被删除、跳过或放宽。
- [ ] 范围、依赖、配置、生成物、来源和评审就绪度已检查。
- [ ] 判定与证据一致，`VALID`、`PARTIAL`、`INVALID`、`INCONCLUSIVE` 已区分。
- [ ] 没有批准、合并、部署或访问生产，也没有编造证据。

## 常见误区

- 看到 CI 绿就判 `VALID`，不核对 CI 对应哪个 commit。
- 只读 PR 描述，不逐条对照 diff 和关联 issue。
- 把 Agent 的变更摘要当作 diff 事实。
- 忽略无关重构、新增依赖、配置变更、生成物和大体积噪声。
- 来源不明或人工编辑未记录时仍判 `VALID`。
- 把 PR 验证写成维护者审批、合并决定或发布批准。

## 最佳实践

- 用“PR 声明/issue → diff → 测试 → CI”矩阵驱动验证。
- 为每个结论记录证据锚点（文件、行、commit、CI run、命令或日志）。
- 单独记录 Agent/模型、prompt 版本、人工编辑和生成物。
- 检查负向路径和回归面，不只覆盖 PR 描述的 happy path。
- 把验证判定与维护者审批、合并和发布决策分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/agent-generated-pr-validation.md](prompts/agent-generated-pr-validation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
