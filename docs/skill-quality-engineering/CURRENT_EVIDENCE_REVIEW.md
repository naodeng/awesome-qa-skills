<div align="right"><strong>🇨🇳 中文</strong> | <a href="./CURRENT_EVIDENCE_REVIEW_EN.md">🇬🇧 English</a></div>

# Pilot 证据适用性复核

日期 2026-12-16。以 [2026-10-03 源文件清单](../../evidence/skill-quality/2026-10-03-codex-pilot/source-manifest.json)为基线，对当前工作区做文件哈希比较。变更数包含缺失文件，新增数按包内文件统计，排除 .DS_Store 和 __pycache__。

| Skill | ZH changed / added | EN changed / added |
|---|---:|---:|
| functional-testing | 10 / 3 | 5 / 3 |
| testability-analysis | 3 / 2 | 2 / 2 |
| performance-testing | 7 / 3 | 5 / 3 |
| skill-evaluation | 3 / 3 | 2 / 3 |
| skill-change-verification | 4 / 2 | 3 / 2 |

十个语言包均有变化，入口和 eval.yaml 均已改变。历史 PASS 无法直接证明当前包的行为。清单描述归档快照，部分历史调用缺少逐次文件身份，因此不能追认每次运行的字节一致性。

## 当前检查范围

- PASS：functional-testing、ui-test-playwright、discover-testing 的双语 skill-up validate，共六份配置。
- PASS：本地 trace 与评测 grader 单元测试，共 12 项。仅证明测试覆盖的离线逻辑。
- NOT_RUN：当前版本模型行为、自然选择、目标浏览器、跨 Agent、增益及真实项目验收。
- NOT_RUN：SQEM Pilot 要求的两名独立评审者对同一证据给出一致等级与阻断结论。本次每种语言各只有一份静态评审，不能证明评审间一致性。
- UNASSESSED：当前正式等级与发布决定。

## 下一轮范围

优先对变更入口和 Eval 重新验证显式行为及自然选择。执行型用已授权测试目标验证产物和浏览器，Router 需要宿主提供结构化选择事件。选择困难任务做配对对比，并先确认预算、模型环境和人工 Judge 复核人。缺少目标或事件时记录 BLOCKED。

标记 Pilot 方法验收完成前，还需让两名独立评审者对同一档案应用相同判定规则，记录等级、阻断项与未解决分歧。

复核命令见[实践指南](./PRACTICE_GUIDE.md)的 audit-snapshot。历史报告及原始状态保持不变。
