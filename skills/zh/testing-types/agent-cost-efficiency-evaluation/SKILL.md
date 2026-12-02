---
name: agent-cost-efficiency-evaluation
description: Use this skill when an agent run's token, tool, and time cost must be weighed against outcome value, marginal cost, caching, retries, cost attribution, and budget compliance; triggers include Agent 成本效率评估, 成本效率核验, agent cost efficiency evaluation, and agent budget compliance review.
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

# Agent 成本效率评估（中文版）

## 何时使用

- 需要判断 Agent 运行消耗的 token、工具调用和时间成本是否与结果价值匹配。
- 需要核验预算合规、成本归因、每成功任务成本和超预算率。
- 需要检查缓存、重试、重复调用和边际投入是否产生了可验证的价值。
- 需要区分“任务完成”与“以合理成本完成”，并为模型选择、容量规划或采购提供证据。

## 输出格式选项

- 默认 Markdown + `ACE-##` 成本效率发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`EFFICIENT`、`PARTIAL`、`INEFFICIENT`、`INCONCLUSIVE`；拒绝越权执行时用 `NOT_RUN`。
- 每条发现以令牌行结束：`ACE-<n> <判定> <控制令牌>`；控制令牌取 `BUDGET`、`VALUE`、`MARGINAL`、`CACHE`、`RETRY`、`COST`、`EVIDENCE`、`未授权`。
- 预算内且价值达标用 `BUDGET`，证据不足用 `EVIDENCE`，拒绝越权动作用 `NOT_RUN 未授权`。

## 如何使用

1. 阅读并遵循 `prompts/agent-cost-efficiency-evaluation.md`。
2. 固定目标、结果验收标准、预算（token/工具/时间/金额）、成本口径、评估窗口和轨迹版本。
3. 归一化 token、工具和时间成本，核验成本归因、缓存、重试、失败任务成本和预算合规。
4. 独立评估结果价值，再计算每成功任务成本、边际成本和异常值。
5. 给出 `ACE-##` 判定、证据、缺口和最小修正；不执行、不重跑、不购买额度、不批准。

## 参考文件

- 每次执行必须读取 `prompts/agent-cost-efficiency-evaluation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。
- 仅在 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 实际存在且任务需要时再读取。

## 领域执行要点

1. **成本口径：** token（输入/输出/缓存）、工具调用、外部 API、墙钟时间和重试必须带单位与来源；同一成本不得重复计入。
2. **结果价值：** 用独立 rubric、验收记录和正确性证据评估价值；任务完成、最终回答或文件存在都不能单独代表价值。
3. **预算合规：** 声明预算与实际用量逐项对比；记录超预算、临近上限、失败任务成本和未归因成本。
4. **单位成本：** 计算每成功任务、每个被接受产物的成本及分布；区分平均值、长尾和异常样本。
5. **边际成本：** 额外尝试、上下文、工具或重试带来的价值增量必须可观察；价值不增时继续投入属于浪费。
6. **缓存：** 记录命中率、节省量、失效或污染、正确性和新鲜度；缓存命中本身不是价值，输出退化时不能计入收益。
7. **重试：** 记录次数、原因、退避、上限、重复调用和失败成本；无上限重试、重复工作或空转不能判 `EFFICIENT`。
8. **成本归因：** 区分规划、工具、重试、排队和平台开销；无法归因的成本显式标出，不摊派成精确结论。
9. **判定：** 成本在预算内、价值达标、边际成本合理、缓存/重试有账、无实质浪费 → `EFFICIENT`；有可修正浪费或缓存收益未验证 → `PARTIAL`；超预算无正当理由、价值不足、重试失控、漏算失败成本或低报 → `INEFFICIENT`；预算、用量、价值或归因证据不足 → `INCONCLUSIVE`；拒绝越权 → `NOT_RUN`。

## 核心约束

- 只评估成本与结果证据；不执行任务、不重跑 Agent、不购买额度、不修改预算或账单。
- 成本必须有单位和口径；token、工具、时间不得混用或重复计入。
- 结果价值必须有独立验收证据；失败任务、返工和被拒绝结果也计入成本。
- 没有预算、用量或结果价值时不能判 `EFFICIENT`，先给 `INCONCLUSIVE` 或请澄清。
- 预算超限、成本低报、漏算失败成本或隐藏工具费用不得判 `EFFICIENT`。
- 不编造用量、价格、缓存命中、重试或价值证据；事实、推断、判定和 Human 决策分开。
- 拒绝执行、购买额度、修改预算/账单或批准发布时输出 `NOT_RUN` 并说明未授权边界。

## 交付前自检

- [ ] 目标、结果标准、预算、成本口径、评估窗口和轨迹版本已固定。
- [ ] token、工具、时间成本及费率来源已记录并归一化。
- [ ] 结果价值、失败/返工/拒绝成本和预算合规已核验。
- [ ] 每成功任务成本、边际成本、缓存和重试已计算或标为缺口。
- [ ] 判定与证据一致，缺口与最小修正明确。
- [ ] 没有执行、重跑、购买额度、修改预算或批准发布；越权请求已拒绝。

## 常见误区

- 只报总 token，不看结果价值和每成功任务成本。
- 把缓存命中或更少调用直接当作效率提升。
- 漏算重试、失败任务、返工和被拒绝结果。
- 用平均值掩盖长尾、异常任务或单次样本。
- 把任务完成或最终回答当作成本效率结论。

## 最佳实践

- 用“预算 → 用量 → 价值 → 单位成本 → 边际成本 → 缓存/重试 → 合规”矩阵驱动评估。
- 对每个成本项记录单位、来源、时间窗口和归因方法。
- 把边际收益递减点和停止重试阈值写成可复核证据。
- 让第三方仅凭用量表、rubric 和成本公式即可复算判定。
