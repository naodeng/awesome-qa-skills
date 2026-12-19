<div align="right"><a href="./2026-12-19-process-document-cleanup_EN.md">English</a></div>

# 全项目过程文档与过程文件清理

在 `b42f89b01b3ac315d9c1452436c484fbabb9fe1b` 对全仓 18412 个已跟踪路径盘点：检查文本中的文件名/路径引用、内容完全重复组、脚本/CI 消费者及现行包和契约替代关系。这是静态依赖盘点，不代表逐项证明所有历史计划已完成；不能仅因无引用就删除。

## 删除已过期的实施步骤

八个工具专属包及八个角色/阶段包均有中英文现行实现；其现行 Skills、保留的设计及作者指南替代内嵌创建步骤，不删除实际运行结果。两份旧 CLI 计划描述已过期的 1.7.0 范围和命令，现行集成/安装文档、可执行门禁及 1.11.0 探针已取代。下列四份计划无对应英文文件，清理前没有仓库内文件名/路径入站引用，未发现脚本或 CI 消费这些计划。

| 删除路径 | 字节数 | 清理前入站引用 |
|---|---:|---:|
| `docs/superpowers/plans/2026-08-07-tool-specific-testing-skills.md` | 42530 | 0 |
| `docs/superpowers/plans/2026-08-11-role-stage-quality-skills.md` | 27211 | 0 |
| `docs/superpowers/plans/2026-09-19-v1-5-skills-cli-implementation.md` | 4744 | 0 |
| `docs/superpowers/plans/2026-09-20-v2-skills-cli-integration.md` | 3847 | 0 |

## 精简元数据与保留证据

两份归档 npm package 元数据保留 name、version、engines、dependencies、bin、license、repository，仅去掉无关开发脚本、关键词及包发布信息；未删除耗时、失败、完整性或审计观测。归档 MANIFEST 已重算。其他分发基线文件，包括准备失败、慢速收包、trace、复现和最终验证摘要，全部保留。

所有 Skill/Eval 包、质量运行证据、重复运行输出（即使内容一致）、历史质量报告、现行治理生成视图及输入均保持不变。重复输出可能属于不同运行；生成文件可能由门禁消费。旧兼容资源及用途未确定的历史计划保留。main 工作区原有未跟踪修改不动。

删除/精简内容共 84,499 字节，尚未扣除本份简短双语记录。不改写 Git 历史，旧文件可从基线提交追溯。这次保守清理不能声称显著改善 clone 速度。完整本地盘点只作为审查工件，不另提交大批过程数据。

## 验证

PASS：完整质量门禁、477 项单元测试、双语文档、受保护路径 diff 检查及归档 MANIFEST 哈希。未修改 Skill 包，行为 Eval 重放为 SKIPPED。不推送、不改写历史。
