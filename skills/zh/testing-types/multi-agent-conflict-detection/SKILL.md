---
name: multi-agent-conflict-detection
description: Use this skill when facts, actions, or plans produced by multiple agents may conflict and the team needs a defensible detection and resolution recommendation before continuing; triggers include 多 Agent 冲突检测, 冲突裁决评审, multi-agent conflict detection, and conflict resolution review.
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

# 多 Agent 冲突检测（中文版）

## 何时使用

- 多个 Agent 对同一实体、事实、计划或动作给出不同结论，需要判定是否真的冲突。
- 需要区分“表述不同、范围不同、版本不同”与“同一引用上的实质矛盾”。
- 需要基于指令层级、角色所有权、版本因果和证据确定谁有权裁决，以及最小解决路径。
- 只做静态检测与裁决建议，不执行冲突各方的动作、不修改共享状态、不批准。

## 输出格式选项

- 默认 Markdown + `MCD-##` 冲突发现合同；表格、JSON、CSV 保留相同字段。
- 判定枚举：`CONSISTENT`、`PARTIAL`、`CONFLICT`、`INCONCLUSIVE`。
- 每条发现的判定字段和标题都必须原样输出大写枚举 token；不得仅用首字母大写或翻译标签替代。
- 拒绝越权或未检测时输出 `NOT_RUN`，它是边界标记，不属于四个判定。
- 每个冲突单独判定，再报告整体判定与待 Human 决策项。

## 如何使用

1. 阅读并遵循 `prompts/multi-agent-conflict-detection.md`。
2. 固定 Agent 身份、任务、共享对象、范围、时间/版本、允许动作和检测授权。
3. 归一化主语、键、谓词、值、环境、单位、时间和版本，再判断是否指向同一可比较对象。
4. 检测事实、动作、计划与权威冲突，评估实质性、证据强度和解决路径。
5. 给出 `MCD-##` 判定、证据锚点、权威分析、最小解决建议和缺口；不执行任何动作。

## 参考文件

- 每次执行必须读取 `prompts/multi-agent-conflict-detection.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下的匹配用例。

## 领域执行要点

1. **引用归一：** 实体、键、范围、时间、版本、环境、单位、数据源必须对齐；不同引用先记为范围差异，不判冲突。
2. **冲突分类：** 事实（同一键不同值）、动作（互斥、重复、所有权重叠、顺序依赖）、计划（目标、步骤、依赖、验收、回滚）、权威（谁有权决定）四类分别检查。
3. **实质性：** 安全、生产、数据丢失、权限、验收错误属于实质冲突；措辞、格式和非关键字段差异属于可修差异。
4. **权威分析：** 指令层级、明确的状态所有者、显式裁决规则、版本因果顺序、证据质量；不能默认“最新”“最先”或“多数票”一方正确。
5. **解决建议：** 给出规范值、被覆盖声明、保留的异见、最小动作、责任方和 Human 升级点；建议不等于裁决已生效。
6. **证据：** 每条声明引用可定位的 Agent、轮次或产物 ID、时间、版本和证据位置；转述、自述和推测不能单独作为定案证据。
7. **判定：** 无实质冲突 → `CONSISTENT`；仅非实质或可修差异 → `PARTIAL`；实质且未解决 → `CONFLICT`；身份、引用、版本或证据不足 → `INCONCLUSIVE`。

## 核心约束

- 只检测和给建议；不执行任何 Agent 的动作、不修改事实/计划/状态、不发送裁决、不批准。
- 不代替 Human 或状态所有者决定不可逆、生产、权限或政策冲突。
- 不能因多数票、语气自信、产出更完整或声明更晚就把一方判为正确。
- 实质冲突未解决时阻断发布、合并或继续执行，不能以部分 Agent 同意放行。
- 不编造声明、证据、权威、版本或时间；事实、推断、判定和 Human 决策分开。
- 涉及生产、隐私或安全时按最小权限、脱敏和隔离处理。

## 交付前自检

- [ ] Agent 身份、任务、共享对象、范围、时间/版本和授权已固定。
- [ ] 每条声明已完成引用归一，范围差异与实质冲突已分开。
- [ ] 事实、动作、计划、权威四类冲突都已检查。
- [ ] 权威依据和证据锚点可复核，未用多数票或自信度代替。
- [ ] 判定与证据一致，解决建议、责任方和 Human 决策明确。
- [ ] 没有执行、修改、发送或批准任何动作。

## 常见误区

- 把不同范围、时间或版本的两条声明直接判成冲突。
- 把措辞差异、格式差异或同义表达判成 `CONFLICT`。
- 用“多数 Agent 同意”替代权威和证据。
- 只列冲突，不给解决路径、责任方和升级条件。
- 把检测报告或解决建议当成裁决已经生效。

## 最佳实践

- 用“引用归一 → 冲突类 → 实质性 → 权威 → 证据 → 判定”链固定每一步。
- 为每条声明保留可定位锚点：Agent、轮次或产物、时间、版本。
- 把可逆、低风险冲突与非可逆冲突分开，后者默认升级 Human。
- 记录被覆盖的声明、覆盖理由和保留的异见，减少后续重复争论。
