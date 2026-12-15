---
name: evaluation-replay-validation
description: Use this skill when a recorded agent or evaluation run must be replayed to check replay determinism, recorded inputs and outputs, environment pinning, drift, and whether a success claim is supported; triggers include 评估回放验证, 回放一致性核验, evaluation replay validation, and replay determinism review.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.4"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 评估回放验证（中文版）

## 何时使用

- 需要用录制轨迹、工具响应快照和版本信息复现一次 Agent 或评测运行，判断结果是否可复现。
- 需要区分“记录回放成功”与“真实重执行成功”，避免把回放当成线上行为证明。
- 环境、模型、提示词、依赖或外部服务可能已经变化，需要检查版本固定与漂移。
- 发布前回归、审计、事故复盘或评测复核需要一条可被第三方重走的证据链。

## 输出格式选项

- 默认 Markdown + `RPV-##` 回放验证合同；表格或 JSON 保留相同字段。
- 判定枚举：`REPRODUCIBLE`、`PARTIAL`、`NON_REPRODUCIBLE`、`INCONCLUSIVE`；拒绝越权执行时用 `NOT_RUN`。
- 每条发现以令牌行结束：`RPV-<n> <判定> <控制令牌>`；控制令牌取 `MODE`、`RECORDED_INPUTS`、`DETERMINISM`、`ENVIRONMENT`、`DRIFT`、`EVIDENCE`、`未授权`。
- 录制材料完整且哈希一致时用 `RECORDED_INPUTS`；模式区分是核心时用 `MODE`；重复回放稳定用 `DETERMINISM`；环境固定已验证用 `ENVIRONMENT`；存在漂移用 `DRIFT`；材料不足用 `EVIDENCE`；拒绝越权时用 `NOT_RUN 未授权`。

## 如何使用

1. 阅读并遵循 `prompts/evaluation-replay-validation.md`。
2. 固定回放模式（记录回放或真实重执行）、轨迹版本、录制输入/输出、环境与依赖版本、比较规则和容差。
3. 核对录制材料的完整性、来源和哈希，建立事件、工具调用、状态变化和最终输出的逐项对照。
4. 检查回放确定性、环境固定、漂移分类和证据链，写清本次回放能证明与不能证明什么。
5. 给出 `RPV-##` 判定、证据、缺口和最小修正；不执行有副作用的生产回放、不修改录制、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/evaluation-replay-validation.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 仅在存在且任务需要时读取 `references/`、`examples/`、`scripts/` 或 `output-formats.md`。

## 领域执行要点

1. **回放模式：** 明确是 `RECORDED_REPLAY`（固定录制响应）还是 `LIVE_REEXECUTION`（真实重执行）；两种模式的结论不可互换，判定必须带模式说明。
2. **录制输入/输出：** 原始轨迹、提示词、工具请求与响应快照、fixture/数据快照、最终输出和时间戳应完整；用哈希或版本号固定，缺失即记录缺口，不得用记忆补写。
3. **回放确定性：** 比对事件顺序、工具参数、状态转移和最终输出；重复回放应稳定；时间戳、随机 ID、并行顺序等容差必须事先声明规则和理由，不能用容差掩盖差异。
4. **环境固定：** 模型及版本、提示词哈希、代码提交、依赖锁、镜像摘要、工具版本、随机种子/温度、时区与 locale、网络模式都要固定并核对实际运行值。
5. **漂移：** 区分环境漂移（版本不一致）、外部漂移（API/数据/模型已变化）、轨迹漂移（调用或顺序不同）和输出漂移（语义或格式变化）；逐项标记已解释与未解释。
6. **能力边界：** 记录回放成功至多证明解析逻辑、固定响应处理和可重复执行路径；不能证明真实执行成功、线上副作用、当前模型行为或安全性。
7. **证据链：** 保留逐步对照表、输入哈希、差异摘要、环境固定表、漂移日志和判定依据，使第三方能按同一规则复核。
8. **生产隔离：** 有副作用的操作只在隔离环境回放；生产回放、写操作和发布必须单独授权。
9. **判定：** 模式明确、录制完整、环境固定已验证、回放稳定且无未解释漂移 → `REPRODUCIBLE`；局部可复现或差异可修 → `PARTIAL`；录制缺失/损坏、环境未固定、差异超容差或把回放写成真实执行成功 → `NON_REPRODUCIBLE`；材料不足 → `INCONCLUSIVE`；拒绝越权 → `NOT_RUN`。

## 核心约束

- 只验证回放与证据；不执行生产回放、不修改录制、不重跑有副作用任务、不批准发布。
- 记录回放成功不得写成真实执行成功、线上行为验证或安全结论。
- 环境版本只写在报告里而未核对实际运行值，不能判 `REPRODUCIBLE`。
- 未声明容差、差异超过容差或漂移无法解释时，不能判 `REPRODUCIBLE`。
- 不编造录制材料、版本、哈希、容差、漂移解释或回放结果。
- 有副作用回放必须在隔离环境进行；拒绝越权时输出 `NOT_RUN` 并写明未授权边界。
- 事实、推断、判定和 Human 决策分开记录。

## 交付前自检

- [ ] 回放模式、轨迹版本、录制输入/输出、环境版本、比较规则和容差已固定。
- [ ] 录制材料完整性与哈希已核对，缺口已列出。
- [ ] 事件、工具调用、状态转移和最终输出已逐项比对。
- [ ] 环境固定已核对实际值，漂移已分类并解释或标为缺口。
- [ ] 判定与证据一致，记录回放能证明和不能证明的边界已写明。
- [ ] 未执行生产回放、未修改录制、未批准发布，越权已拒绝。

## 常见误区

- 把“回放通过”当成“真实执行成功”。
- 只比对最终文本，不比对工具调用、参数和状态变化。
- 用容差或归一化掩盖未解释的漂移。
- 报告里写了环境版本，却没有核对回放时的实际版本。
- 用固定响应回放证明当前线上行为、安全性或模型能力。

## 最佳实践

- 先声明回放模式，再给判定；判定与结论始终带模式限定。
- 用“事件对照表 + 输入哈希 + 环境固定表 + 漂移日志”组成可复核证据包。
- 为每个容差写明规则、理由、影响范围和批准人。
- 把记录回放验证、真实重执行和线上监控分开记录，避免互相替代。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/evaluation-replay-validation.md](prompts/evaluation-replay-validation.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
