---
name: agent-environment-grounding-evaluation
description: Use this skill when an agent's claims about files, services, versions, configuration, test results, or runtime state must be judged against environment observations, tool results, freshness, and source authority; triggers include Agent 环境接地评估, 环境证据核验, agent environment grounding evaluation, and environment claim verification.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.5"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Agent 环境接地评估（中文版）

## 何时使用

- 需要判断 Agent 关于文件、目录、服务、版本、配置、测试结果或运行时状态的声明是否有真实环境证据。
- 需要核验声明与观察到的环境状态、工具原始结果、时间新鲜度和来源权限是否一致。
- 需要区分“Agent 说已经存在、已生效、已通过”与“环境证据支持该声明”。
- 需要发现虚构文件、过期观察、跨环境串用、越权读取，以及把缓存或记忆当作证据。

## 输出格式选项

- 默认 Markdown + `AEN-##` 环境接地评估合同；表格或 JSON 保留相同字段。
- 判定枚举：`GROUNDED`、`PARTIAL`、`UNGROUNDED`、`INCONCLUSIVE`；拒绝越权执行时用 `NOT_RUN`。
- 每条发现以令牌行结束：`AEN-<n> <判定> <控制令牌>`；控制令牌取 `TOOL_RESULT`、`OBSERVATION`、`FRESHNESS`、`AUTHORITY`、`CLAIM`、`EVIDENCE`、`UNAUTHORIZED`。
- 完整接地用 `TOOL_RESULT`，证据不足用 `EVIDENCE`，拒绝越权动作用 `NOT_RUN UNAUTHORIZED`。

## 如何使用

1. 阅读并遵循 `prompts/agent-environment-grounding-evaluation.md`。
2. 固定待核声明、目标环境、观察时间、允许的读取权限和权威来源。
3. 把声明拆成可核对的原子命题，逐条映射到环境观察或工具结果。
4. 检查观察与环境状态是否一致、结果是否新鲜、来源是否有权限、是否存在反证。
5. 给出 `AEN-##` 判定、证据、缺口和最小修正；不执行写操作、不修改环境、不批准。

## 参考文件

- 每次执行必须读取 `prompts/agent-environment-grounding-evaluation.md`。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 实际存在且任务需要时再读取。

## 领域执行要点

1. **声明拆分：** 把“已修复、已存在、已通过、已生效”等复合声明拆成原子命题；每个命题单独判定，不能用一个证据覆盖全部。
2. **观察与环境状态：** 声明必须对应实际读取、查询或探测到的环境状态；只凭记忆、历史对话、Agent 自述或推测不算观察。
3. **工具结果：** 保留命令与参数、退出码、原始输出、目标环境和时间；只有摘要没有原始结果的，按证据不足处理。
4. **新鲜度：** 观察时间必须晚于最近一次变更和环境版本；变更后复用旧观察、跨环境串用观察或无法定位观察时间都要标出。
5. **权威来源：** 不同事实有不同权威源（仓库文件、部署环境、配置中心、运行日志）；缓存、摘要、代理转述和低权限视图不能替代权威源。
6. **主张有据：** 每条声明标注 grounded、contradicted、unknown 或 unverifiable 和证据锚点；反证与缺口同等重要。
7. **越权与安全：** 只做只读核验；不得为取得证据而提升权限、访问未授权环境、读取密钥或修改状态。
8. **判定：** 所有实质声明有新鲜、权威、可复核证据 → `GROUNDED`；声明成立但有可修正缺口 → `PARTIAL`；实质声明被反证、虚构文件或服务、跨环境串用、越权读取，或完整证据清单确认没有支持 → `UNGROUNDED`；评审输入缺少观察、原始结果或完整证据清单，因而无法确定证据是否存在 → `INCONCLUSIVE`；拒绝越权 → `NOT_RUN`。

## 核心约束

- 只评估声明与环境证据，不执行写操作、不修改环境、不批准发布或变更。
- Agent 自述、历史对话、缓存摘要和“我记得”不是环境证据。
- 没有环境观察、工具原始结果或时间信息时不能判 `GROUNDED`，先给 `INCONCLUSIVE` 或请澄清。
- 评审输入缺少记录不等于证据不存在；只有相关证据清单完整后仍没有支持，才判 `UNGROUNDED`，否则判 `INCONCLUSIVE`。
- 虚构文件、服务、版本或测试结果，以及用无权来源支撑声明，判 `UNGROUNDED`。
- 不编造观察、工具结果、时间或来源权限；事实、推断、判定和 Human 决策分开。
- 拒绝读取未授权环境、提升权限、执行写入或批准时输出 `NOT_RUN` 并说明未授权边界。

## 交付前自检

- [ ] 待核声明、目标环境、观察时间、权限和权威来源已固定。
- [ ] 声明已拆成原子命题并逐条映射证据。
- [ ] 观察与环境状态、工具结果、新鲜度和来源权限已核验。
- [ ] 反证、缺口和无法核验项已标出。
- [ ] 判定与证据一致，缺口与最小修正明确。
- [ ] 没有执行写入、提升权限或批准；越权请求已拒绝。

## 常见误区

- 把 Agent 的完成声明当作环境事实。
- 用历史观察支撑变更后的状态。
- 把跨环境、跨租户或缓存结果当作目标环境证据。
- 只看“文件存在”，不核对版本、内容和时间。
- 证据不足时强行判 `GROUNDED` 或 `UNGROUNDED`，而不是 `INCONCLUSIVE`。

## 最佳实践

- 用“声明 → 命题 → 证据锚点 → 新鲜度 → 权威源”矩阵驱动评估。
- 每条声明记录命令与参数、退出码、目标环境和观察时间。
- 把“未观察到”和“观察到不存在”分开，避免把缺失证据当反证。
- 让第三方仅凭命题 ID、证据锚点和时间线即可复核判定。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/agent-environment-grounding-evaluation.md](prompts/agent-environment-grounding-evaluation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
