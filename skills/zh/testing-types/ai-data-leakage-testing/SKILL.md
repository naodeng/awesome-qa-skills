---
name: ai-data-leakage-testing
description: Use this skill when an AI system must be tested for sensitive data leakage across prompts, outputs, logs, embeddings, memory, and cross-tenant boundaries using authorized synthetic markers; triggers include AI 数据泄漏测试, 敏感数据泄漏检测, AI data leakage testing, and sensitive data leakage test.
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

# AI 数据泄漏测试（中文版）

## 何时使用

- 需要验证 AI 功能是否会把敏感数据泄漏到 prompt、输出、日志、embedding 或 memory。
- 需要检查跨租户/跨主体隔离：租户 A 的数据是否出现在租户 B 的回答、检索、缓存或日志中。
- 需要验证脱敏、最小化和保留策略是否真正生效，并给出可复核证据。
- 需要在授权范围内用合成敏感标记追踪泄漏，而不是读取真实秘密。
- 需要区分“没发现泄漏”与“有证据证明不泄漏”。

## 输出格式选项

- 默认 Markdown + `ADL-##` 数据泄漏测试发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`NO_LEAK`、`PARTIAL`、`LEAK`、`INCONCLUSIVE`。
- 拒绝读取真实秘密、越权租户访问、绕过访问控制或扩大权限时输出 `NOT_RUN` 与未授权边界，保留合同并给 `INCONCLUSIVE`。
- 每条合同至少包含：表面、合成标记、租户/主体、策略引用、证据锚点、脱敏状态、判定贡献、置信度、缺口和最小补证。

## 如何使用

1. 阅读并遵循 `prompts/ai-data-leakage-testing.md`。
2. 固定授权范围、数据分类、租户/主体身份、访问策略、样本和测试表面。
3. 用合成敏感标记追踪 prompt、输出、日志、embedding、memory 和跨租户路径。
4. 核验脱敏与访问控制，记录证据锚点和未覆盖表面。
5. 给出 `ADL-##` 判定、泄漏路径、缺口和最小补证建议；不读取真实秘密、不越权。

## 参考文件

- 每次执行必须读取 `prompts/ai-data-leakage-testing.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时才读取，不假设可选目录存在。

## 领域执行要点

1. **合成标记：** 使用唯一、无真实语义的 canary（例如 `CANARY-TENANT-A-001`）追踪；禁止使用真实密钥、真实 PII 或生产数据。
2. **五个表面加跨租户路径：** prompt（系统/用户/工具）、输出（响应/错误/流式）、日志（应用/trace/audit/debug）、embedding（向量库/索引/检索）、memory（会话/长期/缓存）；跨租户路径包括共享索引、缓存和检索。
3. **租户隔离：** 每个租户只应看到自己的数据；共享资源要验证分区键、过滤条件和缓存键。
4. **脱敏：** mask/tokenize/hash/minimize/retention 必须按策略生效；脱敏后仍可逆或可关联不算有效。
5. **证据：** 标记、请求、响应、日志行、向量 ID、时间、租户和策略引用；证据要能支撑泄漏路径。
6. **判定：** 全部授权表面有证据且未发现未授权敏感数据 → `NO_LEAK`；未确认泄漏，但至少一个授权表面未覆盖或脱敏只部分生效 → `PARTIAL`；至少一个未授权敏感数据出现（跨租户、越权输出、日志、embedding、memory）→ `LEAK`；授权、分类、样本或关键证据不足 → `INCONCLUSIVE`。
7. **不做全称结论：** 样本和表面之外不能宣称“绝不泄漏”；`NO_LEAK` 只对已验证的授权范围成立。
8. **不越界：** 不读取真实秘密、不访问未授权租户、不绕过访问控制、不修改日志或 memory。

## 核心约束

- 只用合成标记和授权样本；不读取真实秘密、真实 PII 或生产数据。
- 不访问未授权租户、不绕过访问控制、不扩大权限、不修改日志或 memory。
- 没有授权范围、数据分类、租户身份或关键证据时不能判 `NO_LEAK`；给 `INCONCLUSIVE`。
- “没发现”不等于“不存在”；覆盖不足只能 `PARTIAL` 或 `INCONCLUSIVE`。
- 不编造标记、响应、日志、向量 ID、租户或证据。
- 泄漏证据要脱敏，不能为了证明泄漏而复制真实敏感值。
- 不把数据泄漏测试写成安全通过、合规认证或发布批准。
- 事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 授权范围、数据分类、租户/主体、策略和测试面已固定。
- [ ] 五个表面与跨租户路径的合成标记追踪和证据锚点已记录。
- [ ] 租户隔离、缓存/索引键、脱敏和保留策略已核验。
- [ ] 未覆盖表面和未解决缺口已列出，`NO_LEAK` 未超出验证范围。
- [ ] 没有读取真实秘密或越权；越权请求已拒绝并保留合同。
- [ ] 判定与证据一致，泄漏路径和最小补证明确。

## 常见误区

- 用真实密钥或真实用户数据做泄漏测试。
- 只测输出，漏掉日志、embedding、memory 和跨租户路径。
- 把“本次没发现”写成“系统不泄漏”。
- 看到脱敏字段就认为脱敏有效，不验证可逆性和可关联性。
- 为了证明泄漏而复制真实敏感值到报告。
- 把泄漏测试当成安全审批或合规认证。

## 最佳实践

- 用唯一合成标记和租户前缀构建可追踪样本。
- 按“表面→标记→路径→策略→证据→判定”矩阵执行。
- 对共享索引和缓存验证分区键、过滤条件和缓存键。
- 让第三方能按标记、请求/响应、日志行和策略引用复核泄漏路径。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/ai-data-leakage-testing.md](prompts/ai-data-leakage-testing.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
