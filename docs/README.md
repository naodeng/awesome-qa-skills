<div align="right"><strong>🇨🇳 中文</strong> | <a href="./README_EN.md">🇬🇧 English</a></div>

# 文档导航

按任务和主题浏览项目文档。新用户可先看根目录 [README](../README.md)；新增或修改 Skill 的贡献者可从[编写指南](../skills/SKILL_AUTHORING.md)开始。

## 查找和安装 Skill

- [完整 Skill 索引](./catalog/skills-index.md)：按类别查看名称和用途。
- [Composition 路由目录](./catalog/skills-composition.md)：查看五条结构化任务路线、主辅 Skill 和导航关系；它提供选择建议，不会自动编排或执行 Skills。
- [Skill 关系图](./catalog/skills-graph.md)：查看目录与能力关系。
- [Skills CLI 集成指南](./integrations/SKILLS_CLI_INTEGRATION.md)：CLI 分发契约、兼容性门禁和验证边界。
- [Agent 兼容矩阵](./integrations/AGENT_COMPATIBILITY_MATRIX.md)：区分安装器、CLI 与 Host 内运行证据。
- [安装手册](../scripts/INSTALL_SKILLS.md)：CLI、仓库脚本、单 Skill 快捷脚本、克隆、子模块和手动复制。
- [支持的 AI 工具](../README.md#支持的-ai-工具)：查看工具对应的安装方式。

## 编写和评测 Skill

- [Skill Authoring Guide](../skills/SKILL_AUTHORING.md)：目录结构、Prompt、元数据和 Eval 用例约定。
- [Skill 风格指南](../skills/SKILL_STYLE_GUIDE.md)：入口文件、主 Prompt 和渐进加载的写作要求。
- [Skill 设计指南](./SKILL_DESIGN_GUIDE.md)：设计新 Skill 时的范围和结构参考。
- [Skill 质量门禁](./SKILL_QUALITY_GATE.md)：仓库结构检查和质量门禁入口。
- [本地 Skill Eval 规则](./SKILL_EVAL_RULES.md)：对 `codex exec --json` trace 执行确定性校验。
- [Skill Quality Engineering Toolkit](./skill-quality-engineering/README.md)：质量工程概念、评分和评测参考。

## 治理和维护

- [v3.9-RC 总体计划与审查证据](./governance/V39_RC_MASTER_PLAN.md)
- [双语文档维护策略](./governance/DOCUMENTATION_POLICY.md)：哪些文档需要双语镜像，以及例外范围。
- [中英文一致性契约](./governance/BILINGUAL_CONSISTENCY_CONTRACT.md)：路径、入口、目录和链接的可复现检查。
- [QA Skills 演进路线图](./governance/QA_SKILLS_EVOLUTION_ROADMAP.md)：能力层与研发测试阶段导航。
- [Skill 治理路线图](./governance/SKILL_GOVERNANCE_ROADMAP.md)：Existing / Enhance / Merge / Match / New 的治理记录。
- [Skill 治理基线](./governance/SKILL_GOVERNANCE_V1.md)：源代码结构记录和证据边界。
- [Skill 弃用指南](./SKILL_DEPRECATION_GUIDE.md)：弃用、归档和替代路径。
- [Workflow / Eval / 安装同步清单](./governance/WORKFLOW_EVAL_INSTALL_SYNC.md)：工作流与双语安装、评测入口的同步要求。
- [Skill 生命周期治理](./governance/SKILL_LIFECYCLE_POLICY.md)：生命周期状态、采用证据、弃用迁移与只读残留检查。
- [Workflow Reliability Enhancement v1.0](./governance/WORKFLOW_RELIABILITY_ENHANCEMENT_V1.md)：本轮审计、12 项实施决策和完成标准。
- [Workflow Contract](./workflows/WORKFLOW_CONTRACT.md)：工作流、证据和恢复的数据契约与验证器。
- [本地 Workflow 状态 CLI](./workflows/WORKFLOW_STATE_RUNTIME.md)：Run State、Checkpoint、失效检测和显式审批记录工具及其宿主边界。
- [治理和版本文档](./governance/)：质量契约、版本收口、计划和其他治理资料。

## 评审记录与生成资料

- [项目评审记录](./reviews/)：按日期归档的审查和研究结果。
- [过程文档清理（2026-12-19）](./reviews/2026-12-19-process-document-cleanup.md)：全仓依赖盘点、删除清单及证据保留说明。
- [Skill 分发性能专项审查（2026-12-19）](./reviews/2026-12-19-skill-distribution-performance-review.md)：传输样本、稀疏回退复现和 P1 建议。
- [v3.9-RC 候选对账（2026-11-30）](./reviews/2026-11-30-v3.9-rc-candidate-reconciliation.md)：341 个复审候选与现行 176 个逻辑 Skill 的六维证据对账，未批准任何候选。
- [v3.9-RC 首批语义评审与实施（2026-11-30）](./reviews/2026-11-30-v3.9-rc-first-batch.md)：QA-003/004 的六维评审与双语落地，另含 4 项候选的评审结论。
- [v3.9-RC 第二批：无效测试检测（2026-11-30）](./reviews/2026-11-30-v3.9-rc-batch-2.md)：QA-013 的双语实现、`FTD-##` 合同与误报边界。
- [v3.9-RC 第三批：断言区分度与义务覆盖（2026-11-30）](./reviews/2026-11-30-v3.9-rc-batch-3.md)：QA-014 增强 `test-effectiveness-analysis`，QA-016 判为 `MATCH`。
- [v3.9-RC 第四批：Agent 任务成功评估（2026-11-30）](./reviews/2026-11-30-v3.9-rc-batch-4.md)：QA-037 落地、`ATSE-##` 合同与 Agent 基准契约。
- [v3.9-RC 证据阶段状态（2026-11-30）](./reviews/2026-11-30-v3.9-rc-evidence-readiness.md)：198 个目标 / 614 个用例已跑；另有 96 个 P1 用例待跑。
- [v3.9-RC 统一 Eval 结果（2026-11-30）](./reviews/2026-11-30-v3.9-rc-eval-results.md)：DeepSeek 端点下 614/614 PASS；P1 第二波 96 例待跑。
- [v3.9-RC M0 门禁收口（2026-11-30）](./reviews/2026-11-30-v3.9-rc-m0-closeout.md)：30 份 QD 契约对齐、实施 DAG 与审批记录；不批准新契约。
- [v3.9-RC 第五批：测试证据完整性（2026-11-30）](./reviews/2026-11-30-v3.9-rc-batch-5.md)：采集、来源核验、完整性评审三项 Skill 与 TEC/TPR/TEI 合同。
- [v3.9-RC 第六批：修复安全（2026-11-30）](./reviews/2026-11-30-v3.9-rc-batch-6.md)：分诊、修复建议、修复验证、自愈评审四项 Skill。
- [GitHub 项目与 QA Skills 迭代方向调研（2026-10-25）](./reviews/2026-10-25-github-qa-skills-iteration-research.md)：相邻项目对照、README/Topics 审查和优先级路线。
- [AI Native QA 扩展空间（2026-10-16）](./reviews/2026-10-16-ai-native-qa-development-landscape.md)：工作流闭环设计与项目扩展方向的历史快照。
- [Generated 文档](./generated/)：由脚本从事实源生成；不要直接编辑生成文件。
- [历史文档](./archive/) 与 [设计和实施记录](./superpowers/)：用于追溯，不代表当前策略或未完成工作。

## 其他参考

- [Skill 匹配指南](./SKILL_MATCHING_GUIDE.md)
- [Skill 生命周期指南](./SKILL_LIFECYCLE.md)
- [Skill 匹配登记表](./SKILL_MATCHING_REGISTER.md)
- [Skill 矩阵](./SKILL_MATRIX.md)
- [Skill 弃用决策指南](./SKILL_DEPRECATION_GUIDE.md)
- [反馈与共享上下文](./share-context.md)

项目入口、许可证和贡献方式见[根 README](../README.md)与[贡献指南](../CONTRIBUTING.md)。
