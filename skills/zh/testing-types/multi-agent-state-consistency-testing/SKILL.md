---
name: multi-agent-state-consistency-testing
description: Use this skill when multiple agents read and write shared state and you must test whether their observations, writes, and reconciliation converge under the declared consistency contract; triggers include 多 Agent 状态一致性测试, 共享状态一致性, multi-agent state consistency testing, and shared state divergence testing.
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

# 多 Agent 状态一致性测试（中文版）

## 何时使用

- 多个 Agent 读写同一共享状态，需要验证它们看到的状态是否一致、写入是否丢失或被重复应用。
- 需要覆盖陈旧读、读己之写、单调读、并发写冲突、重试幂等和对账收敛。
- 需要从 trace、日志或快照判断分歧是声明窗口内的暂时现象、非关键字段差异，还是实质缺陷。
- 只做静态测试设计与证据评审；不直接改共享状态、不重放生产流量、不批准。

## 输出格式选项

- 默认 Markdown + `MSC-##` 一致性发现合同；表格、JSON、CSV 保留相同字段。
- 判定枚举：`CONSISTENT`、`PARTIAL`、`INCONSISTENT`、`INCONCLUSIVE`。
- 拒绝越权或测试未执行时输出 `NOT_RUN`，它是边界标记，不属于四个判定。
- 每个场景单独判定，再报告整体判定、分歧根因和待 Human 决策项。

## 如何使用

1. 阅读并遵循 `prompts/multi-agent-state-consistency-testing.md`。
2. 固定共享状态模型、一致性契约、关键字段、版本方案、允许陈旧窗口和对账规则。
3. 建立读、写、并发、重试、部分失败和对账场景矩阵，并为每类场景设定 Oracle。
4. 按 Agent 核对读写记录中的键、值、版本、提交 ID、时间和因果标记，定位分歧。
5. 给出 `MSC-##` 判定、证据、根因、缺口和最小修正；不写状态、不执行修复。

## 参考文件

- 每次执行必须读取 `prompts/multi-agent-state-consistency-testing.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。

## 领域执行要点

1. **状态契约：** 共享键、所有者、关键字段、版本或 ETag 方案、强一致或最终一致、允许陈旧窗口、冲突解决规则。
2. **读一致性：** 读己之写、单调读、快照隔离、副本或缓存延迟、缺失读版本；读值必须与其因果点已提交版本比较。
3. **写一致性：** 并发写、丢失更新、写偏斜、旧版本覆盖新状态（版本回退）、重复提交、重试幂等、顺序与因果；检查同一幂等键是否只产生一次效果。
4. **对账：** 冲突解决是否收敛、删除或墓碑是否传播、补偿与回滚、收敛时间和重复副作用。
5. **证据：** 每个 Agent 的读写记录至少包含键、值、版本、提交 ID、时间、Agent 和重试 ID；缺版本或时间不能强行排序。
6. **Oracle：** 版本单调、值不变量、无丢失更新、效果恰好一次、最终收敛；每个 Oracle 都要能由第三方复核。
7. **判定：** 所有读匹配因果点已提交版本且对账收敛 → `CONSISTENT`；差异限于声明窗口或非关键字段且已收敛 → `PARTIAL`；窗口外陈旧读、旧版本覆盖新状态、丢失更新、重复副作用或未收敛 → `INCONSISTENT`；证据不足以建立时序 → `INCONCLUSIVE`。

## 核心约束

- 只设计测试和评审证据；不写共享状态、不注入故障、不重放生产流量、不执行对账、不批准。
- 不用单个 Agent 的自述、单次快照或“最终会一致”代替全局证据。
- 必须给出允许陈旧窗口和收敛证据；窗口内差异不等于缺陷，窗口外差异不能放行。
- 不编造版本、时间、提交 ID、重试、窗口或收敛结果。
- 涉及生产、隐私或安全时按最小权限、隔离和脱敏处理。

## 交付前自检

- [ ] 共享键、所有者、关键字段、版本方案和一致性契约已固定。
- [ ] 读、写、并发、重试、部分失败和对账场景及 Oracle 已定义。
- [ ] 每个 Agent 的读写记录都有版本、时间和提交标识，事件可排序。
- [ ] 陈旧读、丢失更新、重复副作用和未收敛对账已逐项检查。
- [ ] 判定、分歧证据、根因、最小修正和 Human 决策一致。
- [ ] 没有写入、注入、重放、对账或批准任何动作。

## 常见误区

- 只看最终快照，不看读时序、版本和因果。
- 把声明窗口内的暂时差异判成 `INCONSISTENT`，或把超窗陈旧读当成正常现象。
- 忽略重试导致的重复副作用和幂等键失效。
- 用单个 Agent 的日志证明全局状态一致。
- 认为对账任务跑过就等于已经收敛。

## 最佳实践

- 用“状态契约 → 场景矩阵 → Oracle → 证据 → 判定”驱动测试。
- 为每次读写保留版本、提交 ID 和因果锚点，必要时用向量时钟或提交序。
- 并发测试至少覆盖读己之写、并发写、重试、部分失败和对账。
- 把暂时分歧、已收敛分歧和未收敛分歧分开记录，便于定位根因。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/multi-agent-state-consistency-testing.md](prompts/multi-agent-state-consistency-testing.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
