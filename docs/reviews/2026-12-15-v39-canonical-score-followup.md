<div align="right"><strong>🇨🇳 中文</strong> | <a href="./2026-12-15-v39-canonical-score-followup_EN.md">🇬🇧 English</a></div>

# Canonical 评分补充复核

## 静态重评

canonical 静态分取 EN/ZH 较低值。307 项现均达到 80。缺少当前包完整运行证据，暂不赋正式等级。

| Skill | EN 修复前 → 后 | ZH 修复前 → 后 | canonical 修复后 |
| --- | ---: | ---: | ---: |
| `test-case-retrieval` | 79 → 86 | 80 → 80 | 80 |
| `skill-prose-trim` | 77 → 80 | 81 → 84 | 80 |
| `agent-instruction-adherence-evaluation` | 79 → 86 | 81 → 88 | 86 |
| `agent-excessive-agency-testing` | 76 → 81 | 81 → 86 | 81 |
| `agent-tool-output-trust-testing` | 79 → 86 | 81 → 88 | 86 |

## 证据与限制

检索、指令遵循、自主权限和工具信任包补充跨来源记录映射及后续责任、核验与关闭条件。文本精简包补充唯一约束、版本冲突和受保护文件的决策。各双语包新增定向用例并升级版本。

每个最终包使用 skill-up 与 Codex 执行一个开发定向用例，均单轮通过。请求模型为 gpt-6-luna、推理档位为 max；报告提供模型名称和 CLI 版本，未提供实际档位观测。[证据明细](2026-12-15-v39-canonical-focused-eval.json)记录包和报告哈希。原始运行保存在本机忽略目录。

英文指令遵循用例在较早包版本中两次因缺发现编号失败。最终版本明确编号要求后通过。首次沙箱尝试另有一次基础设施 ERROR。原始结果保留在本机运行记录中。

定向用例不能替代 W1/W3 或证明稳定性。本轮未重跑 W3。307 项仍为 PARTIALLY_SCORED，无正式等级。人工校准按自述达标，一致率 57/61、κ 0.8691、边界 20/20。M6 因当前包运行证据不足继续开放。

[全量评分报告](2026-12-14-v39-quality-score-final.md)
