---
name: bug-fix-verification-workflow
description: Use this skill when coordinating the full bug fix verification workflow from preparation through evidence review and handoff; triggers include 缺陷修复验证流程 and bug-fix-verification-workflow.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.0"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-workflows"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 缺陷修复验证流程

## 何时使用

需要协调本流程的准备、专项验证、证据审查和交接时使用。单项技术分析交给对应专项 Skill。

## 执行流程

1. 固定原版复现与根因 — 记录来源、负责人、状态、缺口和下一步。
2. 设计原场景及相邻反例 — 记录来源、负责人、状态、缺口和下一步。
3. 同输入对比修复版本 — 记录来源、负责人、状态、缺口和下一步。
4. 评审回归用例 — 记录来源、负责人、状态、缺口和下一步。
5. 提出关闭重开或阻塞建议 — 记录来源、负责人、状态、缺口和下一步。

## 核心约束

计划和执行证据分开；缺少运行记录时标 UNKNOWN，明确未执行时标 NOT_RUN。沿用用户已有授权，仅在新增操作超出授权范围时请求确认。未确认宿主安装时标 UNKNOWN，不声称调用其他 Skill。输入或构建变化后检查点标 STALE，禁止静默重放副作用。

## 按需加载

执行前读取 [prompt](prompts/bug-fix-verification-workflow.md)；需要阶段清单时读取 [scenario guide](references/scenario-guide.md).

## 交付前自检

核对输入版本、阶段状态、交接证据、未测范围、负责人和停止条件。

## 常见误区

不将计划视为执行，不以汇总通过掩盖阶段失败，不自动关闭缺陷或批准发布。
