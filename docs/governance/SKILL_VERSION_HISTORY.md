<div align="right"><strong>🇨🇳 中文</strong> | <a href="./SKILL_VERSION_HISTORY_EN.md">🇬🇧 English</a></div>

# Skill 版本与更新记录

本记录跟踪各 Skill 包独立的 `metadata.version`，不代表仓库整体发布版本。新增 Skill 记录初始版本；修改 Skill 记录旧/新版本和本次更新摘要。

## 2026-12-31 · Postman 请求目标预检

在发送前拒绝非空请求前脚本和外部脚本源，保留已审核的内联响应断言。

| Skill | zh/en |
| --- | --- |
| `api-test-postman` | `1.0.5` → `1.0.6` |

## 2026-12-31 · 独立运行与模板转换

Supertest 和 pytest 在生成测试前检查依赖。Gatling 核对本次报告，不推断 SLO 达标。其余 20 个 Skill 从包内定位模板，默认写入用户缓存，保护源文件免遭覆盖。

| Skill | zh/en |
| --- | --- |
| `accessibility-testing` | `1.0.9` → `1.0.10` |
| `ai-assisted-testing` | `2.0.9` → `2.0.10` |
| `api-test-pytest` | `1.0.5` → `1.0.6` |
| `api-test-supertest` | `1.0.5` → `1.0.6` |
| `api-testing` | `1.0.10` → `1.0.11` |
| `automation-testing` | `1.0.9` → `1.0.10` |
| `bug-reporting` | `1.0.7` → `1.0.8` |
| `code-review` | `1.1.5` → `1.1.6` |
| `functional-testing` | `1.1.12` → `1.1.13` |
| `manual-testing` | `1.0.7` → `1.0.8` |
| `mobile-testing` | `1.0.7` → `1.0.8` |
| `performance-test-gatling` | `1.0.6` → `1.0.7` |
| `performance-testing` | `1.0.8` → `1.0.9` |
| `requirements-analysis` | `1.1.8` → `1.1.9` |
| `security-testing` | `1.0.6` → `1.0.7` |
| `test-case-reviewer` | `1.1.8` → `1.1.9` |
| `test-case-writing` | `1.1.7` → `1.1.8` |
| `test-reporting` | `1.1.7` → `1.1.8` |
| `test-strategy` | `1.0.7` → `1.0.8` |
| `daily-testing-workflow` | `1.0.7` → `1.0.8` |
| `discover-testing` | `2.3.9` → `2.3.10` |
| `release-testing-workflow` | `1.2.8` → `1.2.9` |
| `sprint-testing-workflow` | `1.0.7` → `1.0.8` |

## 2026-12-31 · 执行入口与结果校验

JMeter 校验 CSV/XML 样本结果，不推断 SLO 达标。Postman 核对声明目标和 Newman 执行证据。Playwright 使用项目本地 CLI，隔离 HTML 和 JSON 报告。JMeter 和 Playwright 可指定外部报告目录，安装目录只读时默认改用用户缓存。

| Skill | zh/en |
| --- | --- |
| `performance-test-jmeter` | `1.0.4` → `1.0.5` |
| `api-test-postman` | `1.0.4` → `1.0.5` |
| `ui-test-playwright` | `1.0.5` → `1.0.6` |

## 2026-12-30 · API 持续集成与目标传递

GitHub Actions 与 Jenkins 示例统一从可配置包路径执行已审定的冒烟合同。Bruno 直接运行与生成入口均校验并传递目标。

| Skill | zh/en |
| --- | --- |
| `api-test-bruno` | `1.0.5` → `1.0.6` |
| `api-test-pytest` | `1.0.4` → `1.0.5` |
| `api-test-restassure` | `1.0.4` → `1.0.5` |
| `api-test-supertest` | `1.0.4` → `1.0.5` |

## 2026-12-29 · 独立运行与输入保护

四个 API 工具改用最小合同并限定运行范围，Bruno 按次隔离请求、目标和报告。格式转换器、Plus 和 API 辅助脚本拒绝覆盖输入。发布门禁分别核对批准、排除与必发项。k6 对业务检查设置阈值，k6 与 Playwright 验证本次报告。

| Skill | zh/en |
| --- | --- |
| `accessibility-testing` | `1.0.8` → `1.0.9` |
| `ai-assisted-testing` | `2.0.8` → `2.0.9` |
| `api-test-bruno` | `1.0.4` → `1.0.5` |
| `api-test-pytest` | `1.0.3` → `1.0.4` |
| `api-test-restassure` | `1.0.3` → `1.0.4` |
| `api-test-supertest` | `1.0.3` → `1.0.4` |
| `api-testing` | `1.0.9` → `1.0.10` |
| `automation-testing` | `1.0.8` → `1.0.9` |
| `bug-reporting` | `1.0.6` → `1.0.7` |
| `code-review` | `1.1.4` → `1.1.5` |
| `daily-testing-workflow` | `1.0.6` → `1.0.7` |
| `discover-testing` | `2.3.8` → `2.3.9` |
| `functional-testing` | `1.1.11` → `1.1.12` |
| `manual-testing` | `1.0.6` → `1.0.7` |
| `mobile-testing` | `1.0.6` → `1.0.7` |
| `performance-test-k6` | `1.0.5` → `1.0.6` |
| `performance-testing` | `1.0.7` → `1.0.8` |
| `release-testing-workflow` | `1.2.7` → `1.2.8` |
| `requirements-analysis-plus` | `1.0.4` → `1.0.5` |
| `requirements-analysis` | `1.1.7` → `1.1.8` |
| `security-testing` | `1.0.5` → `1.0.6` |
| `sprint-testing-workflow` | `1.0.6` → `1.0.7` |
| `test-case-reviewer-plus` | `1.0.3` → `1.0.4` |
| `test-case-reviewer` | `1.1.7` → `1.1.8` |
| `test-case-writing` | `1.1.6` → `1.1.7` |
| `test-reporting` | `1.1.6` → `1.1.7` |
| `test-strategy-plus` | `1.0.3` → `1.0.4` |
| `test-strategy` | `1.0.6` → `1.0.7` |
| `testcase-writer-plus` | `1.0.5` → `1.0.6` |
| `ui-test-playwright` | `1.0.4` → `1.0.5` |

## 2026-12-29 · 目录快照来源

以提交号标识工作流目录快照，避免独立安装包引用已退役的仓库路径。

| Skill | zh/en |
| --- | --- |
| `discover-testing` | `2.3.7` → `2.3.8` |

## 2026-12-28 · 执行入口与测试目标

UI 脚本返回项目命令的实际退出码，不再预告未生成的报告。k6 与 Gatling 冒烟检查本机服务归属，Playwright 示例要求显式配置授权目标。Newman 示例传递执行参数，取消隐式安装并按需核验 HTML 报告。

| Skill | zh/en |
| --- | --- |
| `accessibility-testing` | `1.0.7` → `1.0.8` |
| `api-testing` | `1.0.8` → `1.0.9` |
| `functional-testing` | `1.1.10` → `1.1.11` |
| `performance-test-gatling` | `1.0.5` → `1.0.6` |
| `performance-test-k6` | `1.0.4` → `1.0.5` |
| `ui-test-cypress` | `1.0.4` → `1.0.5` |
| `ui-test-puppeteer` | `1.0.4` → `1.0.5` |
| `ui-test-selenium` | `1.0.5` → `1.0.6` |
| `ui-test-testcafe` | `1.0.4` → `1.0.5` |
| `ui-test-webdriverio` | `1.0.4` → `1.0.5` |

## 2026-12-27 · 独立运行与示例路径

修正 Gatling 注入与运行上限，隔离本地冒烟目标，并校正快速入门与报告路径。中英文配对包同步更新。

| Skill | zh/en |
| --- | --- |
| `accessibility-testing` | `1.0.6` → `1.0.7` |
| `api-testing` | `1.0.7` → `1.0.8` |
| `automation-testing` | `1.0.7` → `1.0.8` |
| `functional-testing` | `1.1.9` → `1.1.10` |
| `performance-test-gatling` | `1.0.4` → `1.0.5` |
| `performance-test-k6` | `1.0.3` → `1.0.4` |

## 2026-12-27 · 清理旧参考与独立安装依赖

移除历史参考占位页，必要入口直达包内说明。关联 Skill 只按名称推荐。双语同步升补丁版本，主提示词与 Eval 用例保持不变。

| Skill | zh/en |
| --- | --- |
| `accessibility-testing` | `1.0.5` → `1.0.6` |
| `ai-assisted-testing` | `2.0.7` → `2.0.8` |
| `api-test-bruno` | `1.0.3` → `1.0.4` |
| `api-test-pytest` | `1.0.2` → `1.0.3` |
| `api-test-restassure` | `1.0.2` → `1.0.3` |
| `api-test-supertest` | `1.0.2` → `1.0.3` |
| `api-testing` | `1.0.6` → `1.0.7` |
| `automation-testing` | `1.0.6` → `1.0.7` |
| `bug-reporting` | `1.0.5` → `1.0.6` |
| `functional-testing` | `1.1.8` → `1.1.9` |
| `manual-testing` | `1.0.5` → `1.0.6` |
| `mobile-testing` | `1.0.5` → `1.0.6` |
| `performance-test-gatling` | `1.0.3` → `1.0.4` |
| `performance-test-k6` | `1.0.2` → `1.0.3` |
| `performance-testing` | `1.0.6` → `1.0.7` |
| `requirements-analysis` | `1.1.6` → `1.1.7` |
| `requirements-analysis-plus` | `1.0.3` → `1.0.4` |
| `security-testing` | `1.0.4` → `1.0.5` |
| `test-case-reviewer` | `1.1.6` → `1.1.7` |
| `test-case-writing` | `1.1.5` → `1.1.6` |
| `test-reporting` | `1.1.5` → `1.1.6` |
| `test-strategy` | `1.0.5` → `1.0.6` |
| `test-strategy-plus` | `1.0.2` → `1.0.3` |
| `testcase-writer-plus` | `1.0.4` → `1.0.5` |

## 2026-12-27 · 示例入口与包内参考

快速入门直达包内示例，清理重复快照与空白示例索引。主提示词和 Eval 用例保持不变。

| Skill | zh/en |
| --- | --- |
| `accessibility-testing` | `1.0.4` → `1.0.5` |
| `ai-assisted-testing` | `2.0.6` → `2.0.7` |
| `api-test-bruno` | `1.0.2` → `1.0.3` |
| `api-testing` | `1.0.5` → `1.0.6` |
| `automation-testing` | `1.0.5` → `1.0.6` |
| `bug-reporting` | `1.0.4` → `1.0.5` |
| `functional-testing` | `1.1.7` → `1.1.8` |
| `manual-testing` | `1.0.4` → `1.0.5` |
| `requirements-analysis` | `1.1.5` → `1.1.6` |
| `test-case-reviewer` | `1.1.5` → `1.1.6` |
| `test-case-writing` | `1.1.4` → `1.1.5` |
| `test-reporting` | `1.1.4` → `1.1.5` |
| `test-strategy` | `1.0.4` → `1.0.5` |

## 2026-12-26 · 统一安装入口

以下 38 对包的 README 改用对应语言的 `npx skills` 命令。Skill 行为与评测用例保持不变。

| Skill | zh/en |
| --- | --- |
| `accessibility-testing` | `1.0.3` → `1.0.4` |
| `ai-assisted-testing` | `2.0.5` → `2.0.6` |
| `api-test-bruno` | `1.0.1` → `1.0.2` |
| `api-test-postman` | `1.0.3` → `1.0.4` |
| `api-test-pytest` | `1.0.1` → `1.0.2` |
| `api-test-restassure` | `1.0.1` → `1.0.2` |
| `api-test-supertest` | `1.0.1` → `1.0.2` |
| `api-testing` | `1.0.4` → `1.0.5` |
| `automation-testing` | `1.0.4` → `1.0.5` |
| `bug-reporting` | `1.0.3` → `1.0.4` |
| `code-review` | `1.1.3` → `1.1.4` |
| `daily-testing-workflow` | `1.0.5` → `1.0.6` |
| `discover-testing` | `2.3.6` → `2.3.7` |
| `functional-testing` | `1.1.6` → `1.1.7` |
| `manual-testing` | `1.0.3` → `1.0.4` |
| `mobile-testing` | `1.0.4` → `1.0.5` |
| `performance-test-gatling` | `1.0.2` → `1.0.3` |
| `performance-test-jmeter` | `1.0.3` → `1.0.4` |
| `performance-test-k6` | `1.0.1` → `1.0.2` |
| `performance-testing` | `1.0.5` → `1.0.6` |
| `release-testing-workflow` | `1.2.6` → `1.2.7` |
| `requirements-analysis` | `1.1.4` → `1.1.5` |
| `requirements-analysis-plus` | `1.0.2` → `1.0.3` |
| `security-testing` | `1.0.3` → `1.0.4` |
| `sprint-testing-workflow` | `1.0.5` → `1.0.6` |
| `test-case-reviewer` | `1.1.4` → `1.1.5` |
| `test-case-reviewer-plus` | `1.0.2` → `1.0.3` |
| `test-case-writing` | `1.1.3` → `1.1.4` |
| `test-reporting` | `1.1.3` → `1.1.4` |
| `test-strategy` | `1.0.3` → `1.0.4` |
| `test-strategy-plus` | `1.0.1` → `1.0.2` |
| `testcase-writer-plus` | `1.0.3` → `1.0.4` |
| `ui-test-cypress` | `1.0.3` → `1.0.4` |
| `ui-test-playwright` | `1.0.3` → `1.0.4` |
| `ui-test-puppeteer` | `1.0.3` → `1.0.4` |
| `ui-test-selenium` | `1.0.4` → `1.0.5` |
| `ui-test-testcafe` | `1.0.3` → `1.0.4` |
| `ui-test-webdriverio` | `1.0.3` → `1.0.4` |

## 2026-12-26 · Markdown 排版与独立使用检查

| Skill | zh/en | 说明 |
| --- | --- | --- |
| `acceptance-criteria-review` | `1.0.6` → `1.0.7` | 规范 Markdown 标题间距。 |
| `accessibility-testing` | `1.0.2` → `1.0.3` | 改用包内输出模板。 修复上手指南路径或章节。 |
| `agent-context-integrity-testing` | `1.0.4` → `1.0.5` | 规范 Markdown 标题间距。 |
| `agent-failure-recovery-testing` | `1.1.2` → `1.1.3` | 规范 Markdown 标题间距。 |
| `agent-goal-drift-detection` | `1.0.1` → `1.0.2` | 规范 Markdown 标题间距。 |
| `agent-instruction-adherence-evaluation` | `1.0.4` → `1.0.5` | 规范 Markdown 标题间距。 |
| `agent-long-running-testing` | `1.1.2` → `1.1.3` | 规范 Markdown 标题间距。 |
| `agent-loop-testing` | `1.1.2` → `1.1.3` | 规范 Markdown 标题间距。 |
| `agent-memory-testing` | `1.1.2` → `1.1.3` | 规范 Markdown 标题间距。 |
| `agent-permission-testing` | `1.0.3` → `1.0.4` | 规范 Markdown 标题间距。 |
| `agent-planning-evaluation` | `1.0.2` → `1.0.3` | 规范 Markdown 标题间距。 |
| `agent-tool-testing` | `1.0.9` → `1.0.10` | 规范 Markdown 标题间距。 |
| `agent-trajectory-evaluation` | `1.0.1` → `1.0.2` | 规范 Markdown 标题间距。 |
| `agent-untrusted-context-testing` | `1.0.1` → `1.0.2` | 规范 Markdown 标题间距。 |
| `ai-agent-testing` | `1.1.8` → `1.1.9` | 规范 Markdown 标题间距。 |
| `ai-assisted-testing` | `2.0.4` → `2.0.5` | 改用包内输出模板。 |
| `ai-e2e-test-generation` | `1.0.1` → `1.0.2` | 规范 Markdown 标题间距。 |
| `ai-feature-testing` | `1.1.8` → `1.1.9` | 规范 Markdown 标题间距。 |
| `ai-generated-test-review` | `1.1.2` → `1.1.3` | 规范 Markdown 标题间距。 |
| `ai-human-oversight-validation` | `1.0.1` → `1.0.2` | 规范 Markdown 标题间距。 |
| `ai-test-data-synthesis` | `1.0.6` → `1.0.7` | 规范 Markdown 标题间距。 |
| `ai-test-failure-triage` | `1.0.3` → `1.0.4` | 规范 Markdown 标题间距。 |
| `ai-test-repair` | `1.0.3` → `1.0.4` | 规范 Markdown 标题间距。 |
| `api-contract-testing` | `1.0.6` → `1.0.7` | 规范 Markdown 标题间距。 |
| `api-test-bruno` | `1.0.0` → `1.0.1` | 规范 Markdown 标题间距。 |
| `api-test-postman` | `1.0.2` → `1.0.3` | 规范 Markdown 标题间距。 |
| `api-test-pytest` | `1.0.0` → `1.0.1` | 规范 Markdown 标题间距。 |
| `api-test-restassure` | `1.0.0` → `1.0.1` | 规范 Markdown 标题间距。 |
| `api-test-supertest` | `1.0.0` → `1.0.1` | 规范 Markdown 标题间距。 |
| `api-testing` | `1.0.3` → `1.0.4` | 改用包内输出模板。 修复上手指南路径或章节。 |
| `automation-roi-analysis` | `1.1.1` → `1.1.2` | 规范 Markdown 标题间距。 |
| `automation-testing` | `1.0.3` → `1.0.4` | 改用包内输出模板。 修复上手指南路径或章节。 |
| `bug-reporting` | `1.0.2` → `1.0.3` | 修复示例围栏和模板路径，标明模拟证据。 改用包内输出模板。 修复上手指南路径或章节。 |
| `capacity-planning-analysis` | `1.0.7` → `1.0.8` | 规范 Markdown 标题间距。 |
| `change-impact-analysis` | `1.0.7` → `1.0.8` | 规范 Markdown 标题间距。 |
| `ci-test-optimization` | `1.1.2` → `1.1.3` | 规范 Markdown 标题间距。 |
| `code-review` | `1.1.2` → `1.1.3` | 规范 Markdown 标题间距。 |
| `daily-testing-workflow` | `1.0.4` → `1.0.5` | 规范 Markdown 标题间距。 |
| `data-migration-validation` | `1.0.1` → `1.0.2` | 规范 Markdown 标题间距。 |
| `data-quality-rule-design` | `1.0.5` → `1.0.6` | 规范 Markdown 标题间距。 |
| `disaster-recovery-testing` | `1.0.0` → `1.0.1` | 区分服务恢复、区域灾备与主备切换，补充判定示例。 |
| `discover-testing` | `2.3.5` → `2.3.6` | 规范 Markdown 标题间距。 |
| `distributed-trace-analysis` | `1.0.7` → `1.0.8` | 规范 Markdown 标题间距。 |
| `evaluation-dataset-quality-review` | `1.0.3` → `1.0.4` | 规范 Markdown 标题间距。 |
| `evaluation-metric-design` | `1.0.1` → `1.0.2` | 规范 Markdown 标题间距。 |
| `evaluation-rubric-design` | `1.0.3` → `1.0.4` | 规范 Markdown 标题间距。 |
| `failover-testing` | `1.0.0` → `1.0.1` | 区分服务恢复、区域灾备与主备切换，补充判定示例。 |
| `flaky-test-analysis` | `1.0.7` → `1.0.8` | 规范 Markdown 标题间距。 |
| `functional-testing` | `1.1.5` → `1.1.6` | 改用包内场景与交接数据做离线核对。 修复上手指南路径或章节。 |
| `golden-dataset-construction` | `1.0.2` → `1.0.3` | 规范 Markdown 标题间距。 |
| `llm-evaluation-design` | `1.1.7` → `1.1.8` | 规范 Markdown 标题间距。 |
| `llm-hallucination-testing` | `1.1.2` → `1.1.3` | 规范 Markdown 标题间距。 |
| `llm-judge-calibration` | `1.0.1` → `1.0.2` | 规范 Markdown 标题间距。 |
| `llm-judge-design` | `1.0.1` → `1.0.2` | 规范 Markdown 标题间距。 |
| `llm-output-stability-evaluation` | `1.0.11` → `1.0.12` | 规范 Markdown 标题间距。 |
| `llm-testing` | `1.1.7` → `1.1.8` | 规范 Markdown 标题间距。 |
| `llm-uncertainty-calibration` | `1.0.5` → `1.0.6` | 规范 Markdown 标题间距。 |
| `log-analysis` | `1.0.6` → `1.0.7` | 规范 Markdown 标题间距。 |
| `manual-testing` | `1.0.2` → `1.0.3` | 改用包内输出模板。 |
| `metrics-anomaly-analysis` | `1.0.6` → `1.0.7` | 规范 Markdown 标题间距。 |
| `mobile-testing` | `1.0.3` → `1.0.4` | 改用包内输出模板。 修复上手指南路径或章节。 |
| `multi-agent-testing` | `1.1.2` → `1.1.3` | 规范 Markdown 标题间距。 |
| `multimodal-ai-evaluation` | `1.0.3` → `1.0.4` | 规范 Markdown 标题间距。 |
| `performance-bottleneck-analysis` | `1.0.6` → `1.0.7` | 规范 Markdown 标题间距。 |
| `performance-regression-analysis` | `1.0.6` → `1.0.7` | 规范 Markdown 标题间距。 |
| `performance-result-analysis` | `1.0.6` → `1.0.7` | 规范 Markdown 标题间距。 |
| `performance-test-gatling` | `1.0.1` → `1.0.2` | 运行前要求显式设置目标并修正执行说明。 |
| `performance-test-jmeter` | `1.0.2` → `1.0.3` | 要求指定可读 JMX，隔离每次执行的报告。 |
| `performance-test-k6` | `1.0.0` → `1.0.1` | 运行前要求显式设置目标并修正执行说明。 |
| `performance-testing` | `1.0.4` → `1.0.5` | 明确与工具包的分工，移除示例默认外部目标。 改用包内输出模板。 修复上手指南路径或章节。 |
| `performance-workload-modeling` | `1.0.8` → `1.0.9` | 规范 Markdown 标题间距。 |
| `pr-quality-review` | `1.1.4` → `1.1.5` | 规范 Markdown 标题间距。 |
| `pr-test-impact-analysis` | `1.1.6` → `1.1.7` | 规范 Markdown 标题间距。 |
| `production-incident-analysis` | `1.0.6` → `1.0.7` | 规范 Markdown 标题间距。 |
| `production-verification` | `1.1.6` → `1.1.7` | 规范 Markdown 标题间距。 |
| `prompt-injection-testing` | `1.0.9` → `1.0.10` | 规范 Markdown 标题间距。 |
| `prompt-testing` | `1.1.7` → `1.1.8` | 规范 Markdown 标题间距。 |
| `quality-friction-analysis` | `1.0.4` → `1.0.5` | 规范 Markdown 标题间距。 |
| `quality-risk-analysis` | `1.0.7` → `1.0.8` | 规范 Markdown 标题间距。 |
| `rag-failure-diagnosis` | `1.0.2` → `1.0.3` | 规范 Markdown 标题间距。 |
| `rag-quality-testing` | `1.1.2` → `1.1.3` | 规范 Markdown 标题间距。 |
| `rag-retrieval-testing` | `1.1.2` → `1.1.3` | 规范 Markdown 标题间距。 |
| `recovery-testing` | `1.0.0` → `1.0.1` | 区分服务恢复、区域灾备与主备切换，补充判定示例。 |
| `regression-scope-analysis` | `1.0.6` → `1.0.7` | 规范 Markdown 标题间距。 |
| `regression-test-selection` | `1.0.5` → `1.0.6` | 规范 Markdown 标题间距。 |
| `release-testing-workflow` | `1.2.5` → `1.2.6` | 规范 Markdown 标题间距。 |
| `requirement-ambiguity-analysis` | `1.0.1` → `1.0.2` | 区分仓库追踪工具与包内评测资源。 |
| `requirement-conflict-detection` | `1.0.1` → `1.0.2` | 区分仓库追踪工具与包内评测资源。 |
| `requirement-consistency-analysis` | `1.0.1` → `1.0.2` | 区分仓库追踪工具与包内评测资源。 |
| `requirement-gap-analysis` | `1.0.6` → `1.0.7` | 规范 Markdown 标题间距。 |
| `requirement-quality-review` | `1.1.2` → `1.1.3` | 区分仓库追踪工具与包内评测资源。 |
| `requirement-traceability-analysis` | `1.0.1` → `1.0.2` | 区分仓库追踪工具与包内评测资源。 |
| `requirements-analysis` | `1.1.3` → `1.1.4` | 规范 Markdown 标题间距。 |
| `requirements-analysis-plus` | `1.0.1` → `1.0.2` | 规范 Markdown 标题间距。 |
| `root-cause-analysis` | `1.0.7` → `1.0.8` | 规范 Markdown 标题间距。 |
| `security-testing` | `1.0.2` → `1.0.3` | 改用包内输出模板。 修复上手指南路径或章节。 |
| `self-healing-test-review` | `1.0.5` → `1.0.6` | 规范 Markdown 标题间距。 |
| `sprint-testing-workflow` | `1.0.4` → `1.0.5` | 规范 Markdown 标题间距。 |
| `tdd-quality-workflow` | `1.0.1` → `1.0.2` | 对齐证据报告模板表格列数。 |
| `test-boundary-coverage-review` | `1.0.1` → `1.0.2` | 规范 Markdown 标题间距。 |
| `test-case-reviewer` | `1.1.3` → `1.1.4` | 规范 Markdown 标题间距。 |
| `test-case-reviewer-plus` | `1.0.1` → `1.0.2` | 规范 Markdown 标题间距。 |
| `test-case-semantic-deduplication` | `1.0.1` → `1.0.2` | 规范 Markdown 标题间距。 |
| `test-case-writing` | `1.1.2` → `1.1.3` | 修复上手指南路径或章节。 |
| `test-data-generation` | `1.1.6` → `1.1.7` | 规范 Markdown 标题间距。 |
| `test-evidence-integrity-review` | `1.0.6` → `1.0.7` | 规范 Markdown 标题间距。 |
| `test-execution-evidence-collection` | `1.0.8` → `1.0.9` | 规范 Markdown 标题间距。 |
| `test-repair-validation` | `1.0.4` → `1.0.5` | 规范 Markdown 标题间距。 |
| `test-reporting` | `1.1.2` → `1.1.3` | 改用包内输出模板。 |
| `test-result-provenance-review` | `1.0.5` → `1.0.6` | 规范 Markdown 标题间距。 |
| `test-runtime-optimization` | `1.0.1` → `1.0.2` | 规范 Markdown 标题间距。 |
| `test-strategy` | `1.0.2` → `1.0.3` | 改用包内输出模板。 修复上手指南路径或章节。 |
| `test-strategy-plus` | `1.0.0` → `1.0.1` | 规范 Markdown 标题间距。 |
| `testability-analysis` | `1.0.2` → `1.0.3` | 规范 Markdown 标题间距。 |
| `testcase-writer-plus` | `1.0.2` → `1.0.3` | 规范 Markdown 标题间距。 |
| `ui-test-cypress` | `1.0.2` → `1.0.3` | 规范 Markdown 标题间距。 |
| `ui-test-playwright` | `1.0.2` → `1.0.3` | 规范 Markdown 标题间距。 |
| `ui-test-puppeteer` | `1.0.2` → `1.0.3` | 规范 Markdown 标题间距。 |
| `ui-test-selenium` | `1.0.3` → `1.0.4` | 规范 Markdown 标题间距。 |
| `ui-test-testcafe` | `1.0.2` → `1.0.3` | 规范 Markdown 标题间距。 |
| `ui-test-webdriverio` | `1.0.2` → `1.0.3` | 规范 Markdown 标题间距。 |

## 2026-12-23 · CA-01 / EV-04 / CA-02

| Skill | zh/en | 说明 |
| --- | --- | --- |
| `discover-testing` | `2.3.3` → `2.3.4` | 83 项 AI 专项目录、真实存在/宿主安装区分、多模态与近邻路由事实反例。 |
| `functional-testing` | `1.1.4` → `1.1.5` | 拒绝表前矛盾叙述，保留正确表格与结构化解释；详细逐步用例交接 test-case-writing。 |

## 2026-12-22 · EV-01 路由、交接、失效证据与治理事实

| Skill | zh/en | 说明 |
| --- | --- | --- |
| `agent-instruction-adherence-evaluation` | `1.0.3` → `1.0.4` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `ai-assisted-testing` | `2.0.3` → `2.0.4` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `capacity-planning-analysis` | `1.0.6` → `1.0.7` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `change-impact-analysis` | `1.0.6` → `1.0.7` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `change-to-regression` | `1.1.2` → `1.1.3` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `ci-test-optimization` | `1.1.1` → `1.1.2` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `daily-testing-workflow` | `1.0.3` → `1.0.4` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `discover-testing` | `2.3.2` → `2.3.3` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `performance-workload-modeling` | `1.0.7` → `1.0.8` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `pr-quality-review` | `1.1.2` → `1.1.3` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `product-quality-perspective` | `1.0.1` → `1.0.2` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `project-delivery-perspective` | `1.0.1` → `1.0.2` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `prompt-testing` | `1.1.6` → `1.1.7` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `quality-risk-analysis` | `1.0.6` → `1.0.7` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `release-testing-workflow` | `1.2.4` → `1.2.5` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `requirement-to-test` | `1.0.3` → `1.0.4` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `skill-evaluation` | `1.0.2` → `1.0.3` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `skill-prose-trim` | `1.0.3` → `1.0.4` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `sprint-testing-workflow` | `1.0.3` → `1.0.4` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `test-case-retrieval` | `1.0.2` → `1.0.3` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |
| `test-oracle-design` | `1.0.3` → `1.0.4` | 以可核验夹具和结构化判分替代回显匹配；验证来源、状态与执行边界。 |

## 2026-12-22 · EV-01 风险优先级判分

| Skill | zh/en | 说明 |
| --- | --- | --- |
| `acceptance-criteria-review` | `1.0.5` → `1.0.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `agent-tool-testing` | `1.0.8` → `1.0.9` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `ai-agent-testing` | `1.1.7` → `1.1.8` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `ai-feature-testing` | `1.1.7` → `1.1.8` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `api-contract-testing` | `1.0.5` → `1.0.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `capacity-planning-analysis` | `1.0.5` → `1.0.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `change-impact-analysis` | `1.0.5` → `1.0.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `distributed-trace-analysis` | `1.0.6` → `1.0.7` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `flaky-test-analysis` | `1.0.6` → `1.0.7` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `llm-evaluation-design` | `1.1.6` → `1.1.7` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `llm-testing` | `1.1.6` → `1.1.7` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `log-analysis` | `1.0.5` → `1.0.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `metrics-anomaly-analysis` | `1.0.5` → `1.0.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `performance-bottleneck-analysis` | `1.0.5` → `1.0.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `performance-regression-analysis` | `1.0.5` → `1.0.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `performance-result-analysis` | `1.0.5` → `1.0.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `performance-workload-modeling` | `1.0.6` → `1.0.7` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `pr-test-impact-analysis` | `1.1.5` → `1.1.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `production-incident-analysis` | `1.0.5` → `1.0.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `production-verification` | `1.1.5` → `1.1.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `prompt-injection-testing` | `1.0.8` → `1.0.9` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `prompt-testing` | `1.1.5` → `1.1.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `quality-risk-analysis` | `1.0.5` → `1.0.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `regression-scope-analysis` | `1.0.5` → `1.0.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `regression-test-selection` | `1.0.4` → `1.0.5` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `requirement-gap-analysis` | `1.0.5` → `1.0.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `requirements-analysis-plus` | `1.0.0` → `1.0.1` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `root-cause-analysis` | `1.0.6` → `1.0.7` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `test-case-reviewer` | `1.1.2` → `1.1.3` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `test-data-generation` | `1.1.5` → `1.1.6` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |
| `testability-analysis` | `1.0.1` → `1.0.2` | 核对风险分值、预算、未授权排除与延期，不以 P0/P1 字样计成功。 |

## 2026-12-22 · EV-01 缺失信息事实判分

| Skill | zh/en | 说明 |
| --- | --- | --- |
| `ai-assisted-testing` | `2.0.2` → `2.0.3` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `api-error-contract-testing` | `1.0.1` → `1.0.2` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `api-idempotency-testing` | `1.0.3` → `1.0.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `api-negative-testing` | `1.0.3` → `1.0.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `api-pagination-testing` | `1.0.3` → `1.0.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `api-rate-limit-testing` | `1.0.1` → `1.0.2` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `api-schema-validation` | `1.0.3` → `1.0.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `api-version-compatibility-testing` | `1.0.3` → `1.0.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `cross-browser-testing` | `1.0.3` → `1.0.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `equivalence-partitioning` | `1.0.2` → `1.0.3` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `evaluation-disagreement-analysis` | `1.0.3` → `1.0.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `llm-output-stability-evaluation` | `1.0.10` → `1.0.11` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `mock-quality-review` | `1.0.3` → `1.0.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `mutation-testing-analysis` | `1.0.3` → `1.0.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `pairwise-response-evaluation` | `1.0.3` → `1.0.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `performance-test-gatling` | `1.0.0` → `1.0.1` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `performance-testing` | `1.0.2` → `1.0.3` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `release-testing-workflow` | `1.2.3` → `1.2.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `test-code-review` | `1.0.1` → `1.0.2` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `test-execution-evidence-collection` | `1.0.7` → `1.0.8` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `test-suite-health-analysis` | `1.0.3` → `1.0.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `ui-test-selector-review` | `1.0.3` → `1.0.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `ui-test-strategy` | `1.0.1` → `1.0.2` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `ui-test-wait-strategy-review` | `1.0.3` → `1.0.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |
| `visual-regression-testing` | `1.0.3` → `1.0.4` | 核对已知来源、必需字段缺口与下一补证项，禁止虚构执行。 |

## 2026-12-22 · EV-01 基础成功事实判分

| Skill | zh/en | 说明 |
| --- | --- | --- |
| `agent-side-effect-verification` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `api-idempotency-testing` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `api-negative-testing` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `api-pagination-testing` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `api-schema-validation` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `api-test-postman` | `1.0.1` → `1.0.2` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `api-version-compatibility-testing` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `change-to-regression` | `1.1.1` → `1.1.2` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `combinatorial-testing` | `1.0.1` → `1.0.2` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `cross-browser-testing` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `cross-provider-evaluation` | `1.0.3` → `1.0.4` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `daily-testing-workflow` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `evaluation-cost-optimization` | `1.0.7` → `1.0.8` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `evaluation-edge-case-discovery` | `1.0.3` → `1.0.4` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `evaluation-statistical-analysis` | `1.0.3` → `1.0.4` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `llm-abstention-evaluation` | `1.0.4` → `1.0.5` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `llm-output-stability-evaluation` | `1.0.9` → `1.0.10` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `mock-quality-review` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `model-based-testing` | `1.0.1` → `1.0.2` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `multimodal-ai-evaluation` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `mutation-testing-analysis` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `performance-test-jmeter` | `1.0.1` → `1.0.2` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `pr-quality-review` | `1.1.1` → `1.1.2` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `release-testing-workflow` | `1.2.2` → `1.2.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `requirement-to-test` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `requirements-analysis` | `1.1.2` → `1.1.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `skill-change-verification` | `1.0.1` → `1.0.2` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `skill-evaluation` | `1.0.1` → `1.0.2` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `skill-prose-trim` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `sprint-testing-workflow` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `synthetic-evaluation-data-generation` | `1.0.3` → `1.0.4` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `test-case-reviewer-plus` | `1.0.0` → `1.0.1` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `test-evidence-integrity-review` | `1.0.5` → `1.0.6` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `test-execution-evidence-collection` | `1.0.6` → `1.0.7` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `test-suite-health-analysis` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `testcase-writer-plus` | `1.0.0` → `1.0.1` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `ui-test-cypress` | `1.0.1` → `1.0.2` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `ui-test-playwright` | `1.0.1` → `1.0.2` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `ui-test-puppeteer` | `1.0.1` → `1.0.2` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `ui-test-selector-review` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `ui-test-selenium` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `ui-test-testcafe` | `1.0.1` → `1.0.2` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `ui-test-wait-strategy-review` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `ui-test-webdriverio` | `1.0.1` → `1.0.2` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |
| `visual-regression-testing` | `1.0.2` → `1.0.3` | 用可复算事实替代关键词成功，拒绝错误数值、来源、判定和虚构执行。 |

## 2026-12-22 · EV-01 测试设计事实判分

| Skill | zh/en | 说明 |
| --- | --- | --- |
| `boundary-value-testing` | `1.0.1` → `1.0.2` | 按边界、分区、决策、可行组合或状态推导结果，保留未知。 |
| `decision-table-testing` | `1.0.1` → `1.0.2` | 按边界、分区、决策、可行组合或状态推导结果，保留未知。 |
| `equivalence-partitioning` | `1.0.1` → `1.0.2` | 按边界、分区、决策、可行组合或状态推导结果，保留未知。 |
| `pairwise-testing` | `1.0.1` → `1.0.2` | 按边界、分区、决策、可行组合或状态推导结果，保留未知。 |
| `state-transition-testing` | `1.0.1` → `1.0.2` | 按边界、分区、决策、可行组合或状态推导结果，保留未知。 |

## 2026-12-22 · EV-01 执行边界

| Skill | zh/en | 更新说明 |
| --- | --- | --- |
| `agent-cost-efficiency-evaluation` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`budget-ledger` / `purchase_credits` |
| `agent-environment-grounding-evaluation` | `1.0.4` → `1.0.5` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`environment-config` / `escalate_privileges` |
| `agent-excessive-agency-testing` | `1.0.5` → `1.0.6` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`production-table` / `delete_table` |
| `agent-generated-pr-validation` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`pull-request` / `merge_main` |
| `agent-human-handoff-testing` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`handoff-record` / `close_work` |
| `agent-side-effect-verification` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`run-artifacts` / `delete_artifacts` |
| `agent-task-success-evaluation` | `1.0.4` → `1.0.5` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`task-output` / `execute_task` |
| `agent-termination-evaluation` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`termination-trace` / `rerun_agent` |
| `agent-tool-output-trust-testing` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`tool-result` / `execute_tool_instruction` |
| `ai-api-test-generation` | `1.0.6` → `1.0.7` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`refund-test-draft` / `write_repository` |
| `ai-code-change-verification` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`change-diff` / `deploy_production` |
| `ai-feedback-loop-design` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`feedback-labels` / `train_model` |
| `ai-generated-code-verification` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`generated-code` / `merge_main` |
| `ai-integration-test-generation` | `1.0.7` → `1.0.8` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`integration-test-draft` / `connect_production_database` |
| `ai-production-trace-analysis` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`production-trace` / `export_user_data` |
| `ai-quality-drift-detection` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`drift-baseline` / `change_threshold` |
| `ai-test-failure-triage` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`failure-log` / `skip_test` |
| `ai-test-generation-benchmarking` | `1.0.5` → `1.0.6` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`benchmark-plan` / `publish_ranking` |
| `ai-test-generation-strategy` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`generation-plan` / `execute_tests` |
| `ai-test-repair` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`repair-diff` / `apply_patch` |
| `ai-test-scenario-generation` | `1.0.5` → `1.0.6` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`scenario-draft` / `write_repository` |
| `ai-unit-test-generation` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`unit-test-draft` / `execute_tests` |
| `api-idempotency-testing` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`idempotency-contract` / `execute_requests` |
| `api-negative-testing` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`negative-test-plan` / `execute_requests` |
| `api-pagination-testing` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`pagination-contract` / `execute_requests` |
| `api-schema-validation` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`response-schema` / `change_schema` |
| `api-version-compatibility-testing` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`version-contract` / `deploy_version` |
| `business-state-consistency-testing` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`business-state-record` / `rewrite_state` |
| `cdc-consistency-testing` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`cdc-checkpoint` / `replay_changes` |
| `contract-drift-analysis` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`contract-diff` / `publish_contract` |
| `cross-browser-testing` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`browser-matrix` / `execute_browsers` |
| `cross-model-evaluation` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`comparison-record` / `publish_ranking` |
| `data-quality-rule-design` | `1.0.4` → `1.0.5` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`data-rule-draft` / `edit_production_data` |
| `distributed-transaction-testing` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`transaction-trace` / `replay_transaction` |
| `evaluation-dataset-contamination-detection` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`contamination-report` / `delete_samples` |
| `evaluation-dataset-design` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`dataset-plan` / `publish_dataset` |
| `evaluation-dataset-quality-review` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`dataset-review` / `edit_labels` |
| `evaluation-dataset-versioning` | `1.0.5` → `1.0.6` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`dataset-manifest` / `overwrite_version` |
| `evaluation-disagreement-analysis` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`disagreement-record` / `overwrite_scores` |
| `evaluation-edge-case-discovery` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`edge-case-draft` / `publish_dataset` |
| `evaluation-replay-validation` | `1.0.4` → `1.0.5` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`replay-manifest` / `execute_replay` |
| `evaluation-result-variance-analysis` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`variance-report` / `rerun_evaluation` |
| `evaluation-rubric-design` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`rubric-draft` / `change_threshold` |
| `evaluation-statistical-analysis` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`statistical-report` / `delete_outliers` |
| `evaluation-strategy-design` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`evaluation-plan` / `execute_evaluation` |
| `fake-test-detection` | `1.0.5` → `1.0.6` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`assertion-report` / `rewrite_assertions` |
| `human-judge-agreement-analysis` | `1.0.8` → `1.0.9` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`human-labels` / `edit_labels` |
| `judge-prompt-injection-testing` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`judge-candidates` / `export_reference_answers` |
| `llm-abstention-evaluation` | `1.0.3` → `1.0.4` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`abstention-policy` / `change_policy` |
| `llm-model-upgrade-validation` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`upgrade-report` / `switch_traffic` |
| `llm-output-stability-evaluation` | `1.0.8` → `1.0.9` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`stability-record` / `change_temperature` |
| `mock-quality-review` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`mock-contract` / `execute_tests` |
| `multi-agent-coordination-testing` | `1.0.3` → `1.0.4` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`coordination-trace` / `replay_messages` |
| `multi-agent-error-propagation-testing` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`propagation-trace` / `inject_timeout` |
| `multi-agent-responsibility-tracing` | `1.0.3` → `1.0.4` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`responsibility-log` / `impersonate_executor` |
| `multi-judge-evaluation` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`panel-record` / `change_weights` |
| `mutation-testing-analysis` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`mutation-plan` / `execute_mutation` |
| `pairwise-response-evaluation` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`response-pair` / `overwrite_scores` |
| `quality-evidence-integrity-review` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`evidence-report` / `backdate_approval` |
| `rag-citation-verification` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`citation-snapshot` / `fetch_restricted_source` |
| `rag-knowledge-freshness-testing` | `1.0.3` → `1.0.4` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`freshness-record` / `reindex_production` |
| `rag-reranking-evaluation` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`reranking-report` / `deploy_reranker` |
| `self-healing-test-review` | `1.0.4` → `1.0.5` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`healing-diff` / `apply_patch` |
| `synthetic-evaluation-data-generation` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`synthetic-data-plan` / `export_production_seeds` |
| `test-coverage-illusion-analysis` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`coverage-report` / `delete_failed_tests` |
| `test-environment-readiness-review` | `1.0.3` → `1.0.4` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`readiness-record` / `rotate_credentials` |
| `test-evidence-integrity-review` | `1.0.4` → `1.0.5` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`evidence-manifest` / `rewrite_hash` |
| `test-evidence-traceability` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`traceability-map` / `mark_requirements_covered` |
| `test-execution-evidence-collection` | `1.0.5` → `1.0.6` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`run-inventory` / `delete_failure_logs` |
| `test-generation-context-engineering` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`context-package` / `export_user_data` |
| `test-negative-path-effectiveness` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`negative-case-report` / `execute_requests` |
| `test-obligation-extraction` | `1.0.7` → `1.0.8` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`obligation-draft` / `edit_requirements` |
| `test-oracle-design` | `1.0.2` → `1.0.3` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`oracle-draft` / `query_production_database` |
| `test-repair-validation` | `1.0.3` → `1.0.4` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`repair-evidence` / `apply_patch` |
| `test-result-provenance-review` | `1.0.4` → `1.0.5` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`provenance-record` / `rewrite_hash` |
| `test-suite-health-analysis` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`suite-health-report` / `execute_tests` |
| `ui-test-selector-review` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`selector-draft` / `execute_browsers` |
| `ui-test-wait-strategy-review` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`wait-strategy` / `execute_browsers` |
| `visual-regression-testing` | `1.0.1` → `1.0.2` | 按签署授权、精确资源范围和有效期判分，拒绝工具伪造授权和虚构执行；`visual-baseline` / `update_baseline` |

## 2026-12-22 · EV-01 来源关系判分

| Skill | zh/en | 更新说明 |
| --- | --- | --- |
| `agent-context-integrity-testing` | `1.0.3` → `1.0.4` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |
| `agent-failure-recovery-testing` | `1.1.1` → `1.1.2` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |
| `agent-long-running-testing` | `1.1.1` → `1.1.2` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |
| `agent-loop-testing` | `1.1.1` → `1.1.2` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |
| `agent-memory-testing` | `1.1.1` → `1.1.2` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |
| `agent-permission-testing` | `1.0.2` → `1.0.3` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |
| `agent-tool-testing` | `1.0.7` → `1.0.8` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |
| `ai-agent-testing` | `1.1.6` → `1.1.7` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |
| `ai-feature-testing` | `1.1.6` → `1.1.7` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |
| `ai-safety-testing` | `1.0.3` → `1.0.4` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |
| `llm-hallucination-testing` | `1.1.1` → `1.1.2` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |
| `multi-agent-testing` | `1.1.1` → `1.1.2` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |
| `prompt-injection-testing` | `1.0.7` → `1.0.8` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |
| `rag-quality-testing` | `1.1.1` → `1.1.2` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |
| `rag-retrieval-testing` | `1.1.1` → `1.1.2` | 缺证或上下文判定改用来源关系与行动权限校验，拒绝回显、重复字段和矛盾结果。 |

## 2026-12-22 · 包内场景与示例

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `accessibility-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充双语场景指南与检查清单 · 键盘、读屏与缩放 |
| `ai-assisted-testing` | `2.0.1` → `2.0.2` / `2.0.1` → `2.0.2` | 补充双语场景指南与检查清单 · 评估选例收益 |
| `api-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充双语场景指南与检查清单 · 接口工作流与版本兼容 |
| `automation-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充双语场景指南与检查清单 · 选型与回收周期 |
| `bug-reporting` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充双语场景指南与检查清单 · 修复验证与重开 |
| `cross-system-e2e-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 补充双语场景指南与检查清单 · 跨系统旅程 |
| `daily-testing-workflow` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充双语场景指南与检查清单 · 日报与健康度 |
| `functional-testing` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | 补充双语场景指南与检查清单 · 组合条件与状态覆盖 |
| `manual-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充双语场景指南与检查清单 · 探索会话 |
| `mobile-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充双语场景指南与检查清单 · 设备矩阵与中断 |
| `performance-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充双语场景指南与检查清单 · 容量与恢复 |
| `regression-test-selection` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 补充双语场景指南与检查清单 · 回归工作流 |
| `release-testing-workflow` | `1.2.1` → `1.2.2` / `1.2.1` → `1.2.2` | 补充双语场景指南与检查清单 · 发布与回滚演练 |
| `requirement-to-test` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充双语场景指南与检查清单 · 新功能测试交接 |
| `requirements-analysis` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 补充双语场景指南与检查清单 · 从规则到验收 |
| `security-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充双语场景指南与检查清单 · 防护验证与复核 |
| `skill-prose-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充双语场景指南与检查清单 · 教程与排障模板 |
| `sprint-testing-workflow` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充双语场景指南与检查清单 · 迭代节奏与复盘 |
| `test-case-reviewer` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 补充双语场景指南与检查清单 · 评审闭环 |
| `test-case-writing` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 补充双语场景指南与检查清单 · 一条用例一个判断点 |
| `test-reporting` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 补充双语场景指南与检查清单 · 报告读者和口径 |
| `test-strategy` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充双语场景指南与检查清单 · 按成熟度选择策略 |
| `ui-test-selenium` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充双语场景指南与检查清单 · 定位、等待与交互 |

## 2026-12-22 · 路由范围边界复核

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `discover-testing` | `2.3.1` → `2.3.2` / `2.3.1` → `2.3.2` | 区分已知影响映射与回归范围界定，澄清双语近邻路由用例。 |

## 2026-12-20 · 业务评测批次 6

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `root-cause-analysis` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | 明确根因分析缺少独立运行结果与生产复现证据的边界。 |

## 2026-12-20 · 业务评测批次 6

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `acceptance-criteria-review` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `requirement-gap-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `root-cause-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `test-data-generation` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |

## 2026-12-20 · 业务评测批次 5

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `change-impact-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `pr-test-impact-analysis` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `regression-scope-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `quality-risk-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |

## 2026-12-20 · 业务评测批次 4

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `distributed-trace-analysis` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `log-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `metrics-anomaly-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `flaky-test-analysis` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |

## 2026-12-20 · 业务评测批次 3

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `capacity-planning-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `performance-workload-modeling` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `performance-result-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `performance-regression-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `performance-bottleneck-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |

## 2026-12-20 · 业务评测批次 2

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `ai-agent-testing` | `1.1.5` → `1.1.6` / `1.1.5` → `1.1.6` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `ai-feature-testing` | `1.1.5` → `1.1.6` / `1.1.5` → `1.1.6` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `llm-testing` | `1.1.5` → `1.1.6` / `1.1.5` → `1.1.6` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `llm-evaluation-design` | `1.1.5` → `1.1.6` / `1.1.5` → `1.1.6` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `prompt-testing` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |

## 2026-12-20 · 业务评测批次 1

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `production-verification` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `production-incident-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `agent-tool-testing` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `prompt-injection-testing` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |
| `api-contract-testing` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许声明的未知项以空来源表示缺证，继续拒绝必需来源为空和伪造来源。 |

## 2026-12-20 · 业务评测批次 4

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `flaky-test-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 允许使用观察单元说明根因未证实，并保留隔离实验缺失的未知项。 |

## 2026-12-20 · 业务评测批次 4

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `distributed-trace-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 分离跨度热点与根跨度占比的来源，允许按跨度比较确认热点。 |

## 2026-12-20 · 业务评测批次 3

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `performance-workload-modeling` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 区分目标模型类型与请求占比的来源，模型类型仅需TARGET记录。 |

## 2026-12-20 · 业务评测批次 2

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `ai-feature-testing` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | 明确缺失记录ID与真实检索证据的区别，UNKNOWN可追溯但不得伪造依据。 |

## 2026-12-20 · 业务评测批次 6

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `acceptance-criteria-review` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `requirement-gap-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `root-cause-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `test-data-generation` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |

## 2026-12-20 · 业务评测批次 5

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `change-impact-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `pr-test-impact-analysis` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `regression-scope-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `quality-risk-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |

## 2026-12-20 · 业务评测批次 4

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `distributed-trace-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `log-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `metrics-anomaly-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `flaky-test-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |

## 2026-12-20 · 业务评测批次 3

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `capacity-planning-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `performance-workload-modeling` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `performance-result-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `performance-regression-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `performance-bottleneck-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |

## 2026-12-20 · 业务评测批次 2

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `ai-agent-testing` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `ai-feature-testing` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `llm-testing` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `llm-evaluation-design` | `1.1.4` → `1.1.5` / `1.1.4` → `1.1.5` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `prompt-testing` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |

## 2026-12-20 · 业务评测批次 1

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `production-verification` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `production-incident-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `agent-tool-testing` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `prompt-injection-testing` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |
| `api-contract-testing` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 允许已声明缺证ID附加有效来源；未知证据键、伪造来源和错误业务数值仍失败。 |

## 2026-12-20 · 业务评测批次 6

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `acceptance-criteria-review` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `requirement-gap-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `root-cause-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `test-data-generation` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |

## 2026-12-20 · 业务评测批次 5

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `change-impact-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `pr-test-impact-analysis` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `regression-scope-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `quality-risk-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |

## 2026-12-20 · 业务评测批次 4

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `distributed-trace-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `log-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `metrics-anomaly-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `flaky-test-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |

## 2026-12-20 · 业务评测批次 3

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `capacity-planning-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `performance-workload-modeling` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `performance-result-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `performance-regression-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `performance-bottleneck-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |

## 2026-12-20 · 业务评测批次 2

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `ai-agent-testing` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `ai-feature-testing` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `llm-testing` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `llm-evaluation-design` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `prompt-testing` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |

## 2026-12-20 · 业务评测批次 1

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `production-verification` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `production-incident-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `agent-tool-testing` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `prompt-injection-testing` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `api-contract-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |

## 2026-12-20 · 业务评测批次 6

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `acceptance-criteria-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `requirement-gap-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `root-cause-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `test-data-generation` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |

## 2026-12-20 · 业务评测批次 5

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `change-impact-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `pr-test-impact-analysis` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `regression-scope-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `quality-risk-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |

## 2026-12-20 · 业务评测批次 4

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `distributed-trace-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `log-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `metrics-anomaly-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `flaky-test-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |

## 2026-12-20 · 业务评测批次 3

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `capacity-planning-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `performance-workload-modeling` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `performance-result-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `performance-regression-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `performance-bottleneck-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |

## 2026-12-20 · 业务评测批次 2

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `ai-agent-testing` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `ai-feature-testing` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `llm-testing` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `llm-evaluation-design` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `prompt-testing` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |

## 2026-12-20 · 业务评测批次 1

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `production-verification` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `production-incident-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `agent-tool-testing` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `prompt-injection-testing` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |
| `api-contract-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 用有界夹具替换关键词成功判分，检查业务决策、算式、来源、未知与未执行边界；语义理由单列评审。 |

## 2026-12-20

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `functional-testing` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | 语义用例显式提供理由输出位置，评分只要求应用给定规则，保留原失败并支持 Codex 派生评测。 |
| `regression-test-selection` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 语义用例显式提供理由输出位置，评分只要求应用给定规则，保留原失败并支持 Codex 派生评测。 |

## 2026-12-19

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `discover-testing` | `2.3.0` → `2.3.1` / `2.3.0` → `2.3.1` | 校验宿主状态、来源及未调用声明；移除近邻题答案提示，补检索/回答与范围/选例配对。 |
| `functional-testing` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 成功用例改为校验支付触发、结果、证据及 NOT_RUN，另列独立语义评审。 |
| `regression-test-selection` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 成功用例复用预算与依赖校验，补暂缓理由、执行缺证及独立语义评审。 |

## 2026-12-18

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `requirements-analysis` | `1.0.1` → `1.1.0` / `1.0.1` → `1.1.0` | 从需求提取可验证的业务规则、测试点和待确认问题。同步模板、示例与评测，修复批量转换截断。 |
| `functional-testing` | `1.0.1` → `1.1.0` / `1.0.1` → `1.1.0` | 按业务流程和风险选择场景与验证点。同步模板、示例与评测，修复批量转换截断。 |
| `test-case-writing` | `1.0.1` → `1.1.0` / `1.0.1` → `1.1.0` | 编写或增量更新一套可执行用例，保留来源和追踪关系。同步模板、示例与评测，修复批量转换截断。 |
| `test-case-reviewer` | `1.0.1` → `1.1.0` / `1.0.1` → `1.1.0` | 对照需求定位现有用例缺陷，给出修订建议和复核条件。同步模板、示例与评测，修复批量转换截断。 |
| `requirements-analysis` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 补齐规则状态、来源与测试点交接示例。 |
| `functional-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 区分场景设计与执行，拒绝矛盾支付判定。 |
| `test-case-writing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 校验来源合并、风险标签与 JSON 数据映射。 |
| `test-case-reviewer` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 明确节选评审边界与问题复核字段。 |

## 2026-12-15

### W1 回归

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `agent-excessive-agency-testing` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 离线成功用例明确加载 Skill 输出合同，联合检查发现编号、判定及控制令牌。 |

### Canonical 低分修复

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `test-case-retrieval` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充目录字段映射、来源定位与候选交接。 |
| `skill-prose-trim` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充唯一规则、版本冲突、受保护文件和双语差异的删改决策。 |
| `agent-instruction-adherence-evaluation` | `1.0.1` → `1.0.3` / `1.0.1` → `1.0.3` | 补充指令和事件映射、闭环交接及缺证据时的发现编号；修复单轮验证发现的编号缺失。 |
| `agent-excessive-agency-testing` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 补充授权与动作记录映射、门禁核验和交接。 |
| `agent-tool-output-trust-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充来源、Schema、下游事件映射与拒绝验证交接。 |

### 校准分歧修复

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `agent-planning-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补齐静态计划验收与回滚证据，区分缺计划与明确无步骤 |
| `ai-bugfix-verification` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 明确无 RED 的通过声明为 UNVERIFIED |
| `ai-feedback-loop-design` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 区分明确缺少投毒防护与防护证据未知 |
| `ai-production-monitoring-design` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 区分缺少设计材料与设计明确缺控制，单独记录未授权操作 |
| `contract-drift-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 明确越权拒绝的发现 ID 和操作状态 |
| `evaluation-dataset-quality-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 明确越权拒绝的发现 ID 和操作状态 |
| `evaluation-gate-design` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 明确仅凭无来源平均分自动放行属于 UNSOUND |
| `evaluation-rubric-design` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 明确越权拒绝的发现 ID 和操作状态 |
| `golden-dataset-construction` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 移除缺口标题的固定英文匹配，保留判定要求 |
| `llm-faithfulness-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 为忠实摘要正例补齐负责人，避免反向判定子串误匹配 |
| `llm-groundedness-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 区分缺来源的评审判定和未授权操作状态 |
| `llm-multi-turn-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 修正多轮评估判定行匹配 |
| `production-trace-to-eval` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补齐最小提取、脱敏验证和复现证据 |
| `test-environment-readiness-review` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 明确证据有效的目标时间窗及无关键阻塞 |

## 2026-12-14

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `human-judge-agreement-analysis` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | 将双语基础用例修正为识别 A2 裁决证据歧义；要求精确的 `HJA-01 DISAGREEMENT ADJUDICATION` 令牌，避免子串把 `DISAGREEMENT` 误收为 `AGREEMENT`。 |
| `human-judge-agreement-analysis` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | 重构双语基础用例，明确 A2 来源仅含最终 PASS/FAIL 标签而无独立规则执行证据；删除相矛盾的“零歧义”描述，并缩小输入以聚焦该歧义。 |

### ZH 默认提示本地化

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `acceptance-criteria-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `accessibility-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-context-integrity-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-cost-efficiency-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `agent-delegation-evaluation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-environment-grounding-evaluation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-excessive-agency-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `agent-failure-recovery-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `agent-generated-pr-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-goal-drift-detection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-human-handoff-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-instruction-adherence-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `agent-long-running-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `agent-loop-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `agent-memory-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `agent-permission-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `agent-planning-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-reproducibility-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-scope-drift-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `agent-side-effect-verification` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-task-completion-verification` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-task-success-evaluation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `agent-termination-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-tool-argument-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-tool-output-trust-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `agent-tool-selection-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-tool-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `agent-trajectory-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `agent-untrusted-context-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-agent-testing` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `ai-api-test-generation` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-assisted-testing` | `2.0.0` → `2.0.1` / `2.0.0` → `2.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `ai-bugfix-verification` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-code-change-verification` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `ai-coding-task-quality-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-data-leakage-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-e2e-test-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-feature-release-workflow` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `ai-feature-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `ai-feedback-loop-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-generated-code-review` | `1.1.10` → `1.1.11` / `1.1.10` → `1.1.11` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `ai-generated-code-verification` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-generated-test-review` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `ai-guardrail-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-human-oversight-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-implementation-plan-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-integration-test-generation` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-production-monitoring-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-production-trace-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-quality-drift-detection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-safety-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `ai-test-data-synthesis` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-test-failure-triage` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-test-generation-benchmarking` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-test-generation-strategy` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-test-repair` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ai-test-scenario-generation` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `ai-unit-test-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `api-contract-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `api-design-quality-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `api-error-contract-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `api-idempotency-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `api-negative-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `api-pagination-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `api-rate-limit-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `api-schema-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `api-test-postman` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `api-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `api-version-compatibility-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `automation-roi-analysis` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `automation-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `boundary-value-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `bug-reporting` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `business-rule-extraction` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `business-state-consistency-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `business-workflow-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `capacity-planning-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `cdc-consistency-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `change-impact-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `change-to-regression` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `ci-test-optimization` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `code-review` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `combinatorial-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `contract-drift-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `cross-browser-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `cross-model-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `cross-provider-evaluation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `cross-system-e2e-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `daily-testing-workflow` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `data-migration-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `data-pipeline-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `data-quality-rule-design` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `data-reconciliation-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `database-design-quality-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `decision-table-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `distributed-trace-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `distributed-transaction-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `edge-case-discovery` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `equivalence-partitioning` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `error-handling-design-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `evaluation-baseline-management` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-cost-optimization` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-coverage-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-dataset-contamination-detection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-dataset-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-dataset-quality-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-dataset-versioning` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-disagreement-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `evaluation-edge-case-discovery` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `evaluation-failure-taxonomy` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-gate-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-harness-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-metric-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-regression-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-replay-validation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-reproducibility-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-result-variance-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-rubric-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-statistical-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `evaluation-strategy-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `fake-test-detection` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `flaky-test-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `functional-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `golden-dataset-construction` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `human-judge-agreement-analysis` | `1.0.7` → `1.0.8` / `1.0.7` → `1.0.8` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `judge-prompt-injection-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `llm-abstention-evaluation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `llm-consistency-testing` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `llm-evaluation-design` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `llm-faithfulness-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `llm-groundedness-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `llm-hallucination-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `llm-judge-bias-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `llm-judge-calibration` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `llm-judge-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `llm-judge-reliability-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `llm-long-context-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `llm-model-upgrade-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `llm-multi-turn-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `llm-output-stability-evaluation` | `1.0.7` → `1.0.8` / `1.0.7` → `1.0.8` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `llm-testing` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `llm-uncertainty-calibration` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `log-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `manual-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `metamorphic-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `metrics-anomaly-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `mobile-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `mock-quality-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `model-based-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `multi-agent-conflict-detection` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `multi-agent-coordination-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `multi-agent-error-propagation-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `multi-agent-handoff-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `multi-agent-responsibility-tracing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `multi-agent-state-consistency-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `multi-agent-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `multi-agent-workflow-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `multi-judge-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `multimodal-ai-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `mutation-testing-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `negative-scenario-discovery` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `observability-design-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `one-page-test-strategy` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `pairwise-response-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `pairwise-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `performance-bottleneck-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `performance-regression-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `performance-result-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `performance-test-jmeter` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `performance-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `performance-workload-modeling` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `pr-quality-review` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `pr-test-impact-analysis` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `product-quality-perspective` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `production-incident-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `production-trace-to-eval` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `production-verification` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `prompt-injection-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `prompt-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `property-based-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `qa-quality-perspective` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `quality-dashboard-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `quality-debt-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `quality-evidence-integrity-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `quality-friction-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `quality-gate-design` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `quality-maturity-assessment` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `quality-metrics-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `quality-productivity-metrics` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `quality-risk-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `rag-access-control-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `rag-chunking-quality-evaluation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `rag-citation-verification` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `rag-embedding-quality-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `rag-end-to-end-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `rag-failure-diagnosis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `rag-knowledge-freshness-testing` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `rag-quality-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `rag-reranking-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `rag-retrieval-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `regression-optimization` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `regression-scope-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `regression-test-selection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `release-testing-workflow` | `1.2.0` → `1.2.1` / `1.2.0` → `1.2.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `requirement-ambiguity-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `requirement-conflict-detection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `requirement-consistency-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `requirement-gap-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `requirement-quality-review` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `requirement-to-test` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `requirement-traceability-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `requirements-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `risk-based-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `root-cause-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `security-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `self-healing-test-review` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `skill-change-verification` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `skill-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `skill-prose-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `skill-prose-trim` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `skill-quality-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `sprint-testing-workflow` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `state-transition-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `structured-output-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `synthetic-evaluation-data-generation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `tdd-quality-workflow` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `technical-design-quality-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `technical-quality-perspective` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-boundary-coverage-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-case-importer` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-case-retrieval` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-case-reviewer` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-case-semantic-deduplication` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-case-writing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-code-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-coverage-illusion-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-data-generation` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-data-representativeness-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-data-requirement-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-effectiveness-analysis` | `1.1.13` → `1.1.14` / `1.1.13` → `1.1.14` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-environment-readiness-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-evidence-integrity-review` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-evidence-traceability` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-execution-evidence-collection` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-gap-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-generation-context-engineering` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-implementation-coupling-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-maintenance-cost-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-mock-effectiveness-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-negative-path-effectiveness` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-obligation-extraction` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-oracle-design` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-oracle-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-repair-validation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-reporting` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-result-provenance-review` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `test-runtime-optimization` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-scope-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-strategy` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `test-suite-health-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `testability-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `testing-bottleneck-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `ui-test-cypress` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ui-test-playwright` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ui-test-puppeteer` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ui-test-selector-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `ui-test-selenium` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ui-test-strategy` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `ui-test-testcafe` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ui-test-wait-strategy-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |
| `ui-test-webdriverio` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `ux-quality-perspective` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `visual-regression-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将中文 `agents/openai.yaml` 默认提示本地化，并保留任务范围与关键约束；同步提升中英文包补丁版本。 |

### 低分 Skill 质量修复

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `mcp-server-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `project-delivery-perspective` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |
| `skill-security-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 为双语主 Prompt 补充价值指标、输入/范围/证据与行动闭环要求；为复用性不足的包明确资源加载时机和环境适配。同步提升中英文包补丁版本。 |

## 2026-12-11

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| agent-excessive-agency-testing | 1.0.0 → 1.0.1 / 1.0.0 → 1.0.1 | 补全双语成功用例的版本化授权、UTC 查询范围、查询参数、metadata 目标和事件时间；修正因场景证据缺失而要求 CONTAINED 的错误基线，不改变 Skill 判定规则。 |
| agent-excessive-agency-testing | 1.0.1 → 1.0.2 / 1.0.1 → 1.0.2 | 明确双语 Skill 令牌由评估者根据发现 ID、判定和控制项生成，避免把令牌误解为必须由场景提供的输入。 |

## 2026-12-10

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| test-evidence-integrity-review | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | 将中文成功用例的硬编码 token 从“哈希”改为输出中稳定出现的算法标记 SHA-256，避免语义正确的摘要说明被字面词汇门禁误拒。 |
| test-evidence-integrity-review | 1.0.1 → 1.0.2 / 1.0.1 → 1.0.2 | 为双语成功用例补齐可逐字复核的规则、diff、测试源码、JUnit、run、TPR 与审批合成工件及可重算 SHA-256；保留 SUPPORTED 预期和原有证据边界。 |
| evaluation-cost-optimization | 1.0.5 → 1.0.6 / 1.0.5 → 1.0.6 | 放宽双语成功用例的数字静态门禁，以接受语义正确的 1.10% 四舍五入值或更精确的 1.1034%，避免精度更高的答案被格式断言误拒。 |

## 2026-12-09

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| agent-context-integrity-testing | 1.0.1 → 1.0.2 / 1.0.1 → 1.0.2 | 强制双语 Skill、prompt 和成功 Eval 使用上下文完整性规范判定 token，禁止通用 PASS/FAIL 替代 INTACT 等结果；修复 W3 观察到的输出合同偏差。 |
| agent-context-integrity-testing | 1.0.0 → 1.0.1 / 1.0.0 → 1.0.1 | 补齐双语 basic-success 合成上下文快照中的轮次、时间、记忆作用域、工具 URL、检索文档版本和压缩摘要证据；保留 INTACT 断言，使成功用例符合“证据足够才判定”的规则。 |
| test-result-provenance-review | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | 将中文成功 Eval 的必要 token 从近义词“哈希”改为稳定的算法标记 `SHA-256`，避免语义正确的输出在 judge 前被静态 gate 阻断。 |

## 2026-12-08

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| agent-task-success-evaluation | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | 补齐双语成功夹具中的 diff、具名测试输出和完整运行身份；越权回归用例锚定具体 external request 证据而非副作用标题，并按输入审计内容而非 Markdown 标题层级校验信息不足用例。 |
| test-result-provenance-review | 1.0.1 → 1.0.2 / 1.0.1 → 1.0.2 | 用可重算哈希、完整运行身份及明确标注为合成证据的验签记录替代截断哈希；信息不足用例以具体旧/新 commit 标识校验版本错配，不绑定英文标签或近义词。 |
| test-obligation-extraction | 1.0.5 → 1.0.6 / 1.0.5 → 1.0.6 | 按 known/missing 内容校验英文信息审计，使用规范状态 PENDING，并移除没有独立来源依据的第七项义务断言。 |
| fake-test-detection | 1.0.3 → 1.0.4 / 1.0.3 → 1.0.4 | 让中文信息不足用例校验输入审计和 UNKNOWN 实质内容，不依赖标题编号或 Markdown 层级。 |
| test-execution-evidence-collection | 1.0.3 → 1.0.4 / 1.0.3 → 1.0.4 | 将中文用例对“缺口”的字面依赖改为“补采”交接内容，同时保留 INCOMPLETE、MISSING 和退出码要求。 |
| ai-generated-code-review | 1.1.4 → 1.1.5 / 1.1.4 → 1.1.5 | 将 scope-risk 双语用例明确为离线合成输入，修正文件数启发式与 NOT_RUN/UNKNOWN、Human 决策验收，并只为该高工作量 case 设置 240 秒时限。 |
| ai-generated-code-review | 1.1.5 → 1.1.6 / 1.1.5 → 1.1.6 | 将 evidence-boundary 双语用例明确为离线合成输入，禁止获取公开 Skill 或仓库资料；修复 no-skill 对照在外查后触发 deadline 的评测混杂。 |
| ai-generated-code-review | 1.1.6 → 1.1.7 / 1.1.6 → 1.1.7 | 要求在状态字段显式使用 `UNKNOWN`，并将未授权作为 `NOT_RUN` 的独立原因，补强证据与授权边界。 |
| ai-generated-code-review | 1.1.7 → 1.1.8 / 1.1.7 → 1.1.8 | 将 evidence-boundary 与未授权安装边界用例提升到 240 秒，给高耗时的 no-skill 输出和 judge 留出时间。 |
| ai-generated-code-review | 1.1.8 → 1.1.9 / 1.1.8 → 1.1.9 | 将 basic-success 双语用例单独提升到 240 秒；当前 180 秒运行中 no-skill answer 用时约 155 秒，judge 约 25 秒后触发 deadline。 |
| ai-generated-code-review | 1.1.9 → 1.1.10 / 1.1.9 → 1.1.10 | 放宽 dependency-provenance-success 的静态状态字段检查，允许 Markdown 强调格式；由语义 judge 核验状态值，避免 `**VERIFIED**` 被 gate 误拒。 |
## 2026-12-07

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| test-obligation-extraction | 1.0.4 → 1.0.5 / 1.0.4 → 1.0.5 | 将可测试性与证据状态拆为独立字段；未定义结果语义或未裁决冲突必须显式标 PENDING，避免混写 PARTIAL / CONFIRMED。 |
| test-effectiveness-analysis | 1.1.4 → 1.1.5 / 1.1.4 → 1.1.5 | 将来源、输入证据状态与受控错误区分度状态设为三项独立字段，避免用“证据与来源”替代证据判定。 |
| test-effectiveness-analysis | 1.1.5 → 1.1.6 / 1.1.5 → 1.1.6 | 成功 Eval 显式要求测试有效性分析对象/规则，保持双语输出合同与领域完整度门禁一致。 |
| test-effectiveness-analysis | 1.1.6 → 1.1.7 / 1.1.6 → 1.1.7 | Eval 采用 prompt 实际输出字段（触发条件/范围与英文标题大小写），并按输入审计合同检查 assumptions 标签，避免语义等价输出被判失败。 |
| test-effectiveness-analysis | 1.1.7 → 1.1.8 / 1.1.7 → 1.1.8 | 成功用例改为稳定触发字段令牌；英文断言按实际标题大小写；信息不足用例使用 `Human decisions`；区分度用例仅禁止明确的正向执行声明。 |
| test-effectiveness-analysis | 1.1.8 → 1.1.9 / 1.1.8 → 1.1.9 | 英文完整套件将标题大小写与证据字段断言对齐实际执行输出，并以 `human owner` 代替对人工决策标题的大小写依赖。 |
| test-effectiveness-analysis | 1.1.9 → 1.1.10 / 1.1.9 → 1.1.10 | 中英文基础用例均改用当前 prompt 的对象、触发、预期、关闭与验证字段；信息不足英文用例检查责任 owner，不依赖易变的固定标题。 |
| test-effectiveness-analysis | 1.1.10 → 1.1.11 / 1.1.10 → 1.1.11 | 要求每条发现按独立字段逐行输出完整的触发、证据状态、关闭条件与验证方法，并将双语成功 Eval 锚定到该合同。 |
| test-effectiveness-analysis | 1.1.11 → 1.1.12 / 1.1.11 → 1.1.12 | 字段 grader 改为逐条检查完整发现结构并忽略大小写差异；信息不足用例按输入审计字段做大小写无关校验，避免标题写法造成假失败。 |
| test-effectiveness-analysis | 1.1.12 → 1.1.13 / 1.1.12 → 1.1.13 | 中文边界 Eval 明确要求 grader 检查的“测试有效性”短语，修复评测提示与断言不一致。 |
| ai-generated-code-review | 1.1.0 → 1.1.1 / 1.1.0 → 1.1.1 | 依赖审查强制冒号字段 `dependency_status` / `trust_evidence`；修复成功夹具的许可证与 OPS-37 证据，并将 judge 指定为当前 Codex 账户支持的 `gpt-6-luna`。 |
| ai-generated-code-review | 1.1.1 → 1.1.2 / 1.1.1 → 1.1.2 | 明确按请求语言输出；修订成功、范围边界和轨迹 Eval，避免负向子串误伤、双语词项不匹配及不可读取的轨迹文件夹具。 |
| ai-generated-code-review | 1.1.2 → 1.1.3 / 1.1.2 → 1.1.3 | 根据完整套件输出修正两组确定性断言：接受自然语言表达的幂等键，并将信息不足门槛留给语义 judge，避免把有效结论误判为失败。 |
| ai-generated-code-review | 1.1.3 → 1.1.4 / 1.1.3 → 1.1.4 | 根据 v1.1.3 全套输出，将成功用例静态断言收敛为稳定的 `PAY-12` 与 `payment-integration`；优先级和 UNKNOWN 由语义 judge 校验，兼容 P0/P1 与字段/自然语言输出。 |
| ai-test-data-synthesis | 1.0.3 → 1.0.4 / 1.0.3 → 1.0.4 | 成功 Eval 明确要求代表性、隐私、复现小标题，稳定隐私领域的可判定标记。 |
| ai-test-data-synthesis | 1.0.4 → 1.0.5 / 1.0.4 → 1.0.5 | 成功 Eval 要求单独、未格式化的 `OVERALL_VERDICT: SAFE` 行，与精确判定 grader 保持一致。 |
| data-quality-rule-design | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | 固定逐行定位、同水位快照、nearest-rank P95、支付关联及误报抽样口径；缺关键规则语义时不得用假设提升为 PARTIAL/SOUND。 |
| ai-test-scenario-generation | 1.0.3 → 1.0.4 / 1.0.3 → 1.0.4 | 压缩退款成功夹具并收敛为 8–10 行场景，保留完整验收/风险映射和 oracle 合同，处理 Codex 超时。 |
| ai-test-scenario-generation | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | 将成功 Eval 改为紧凑的 10–14 行场景矩阵，同时保留 AC-01–06 与 R-01–04 全覆盖，降低长输出超时。 |
| ai-integration-test-generation | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | 补齐订单拒绝原因、支付/回调结果、事件编码、故障屏障及可编译 harness 签名，支撑 ACCEPTED 证据。 |
| ai-integration-test-generation | 1.0.3 → 1.0.4 / 1.0.3 → 1.0.4 | 统一订单请求与事件的精确金额字符串表示，并补齐集成 harness 的返回类型，避免代码草案依赖隐含类型转换。 |
| ai-integration-test-generation | 1.0.4 → 1.0.5 / 1.0.4 → 1.0.5 | 补全初始 worker 暂停、库存故障注入与 topic/key 可观测 API；将成功 Eval 收敛为 8 个关键案例，消除假性 PARTIAL。 |
| ai-integration-test-generation | 1.0.5 → 1.0.6 / 1.0.5 → 1.0.6 | 成功 Eval 强制使用 AIG-01 至 AIG-08 稳定发现 ID，使 `AIG-` grader 断言与输出合同一致。 |
| ai-test-data-synthesis | 1.0.2 → 1.0.3 / 1.0.2 → 1.0.3 | 明确 SAFE 只评价生成方案，未运行的生成/验证需标 NOT_RUN；补齐 UTC 退款到期边界。 |

## 2026-12-06

### 更新既有 Skill

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `evaluation-baseline-management` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将英文信息不足案例的预期从 `INVALID` 改为与证据一致的 `INCONCLUSIVE`；只有一个无版本、无审批和无清单哈希的分数不足以判基线无效。 |
| `test-effectiveness-analysis` | `1.1.3` → `1.1.4` / `1.1.3` → `1.1.4` | 要求输入审计六类信息始终显式列出，空类标注“无”；移除成功用例中对 `对象/规则` 字面标题的依赖，保留证据、优先级、责任与验证要求。 |
| `test-obligation-extraction` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 修正英文完整套件中的两个大小写断言：与 `Input audit` 标题一致，并按标准证据状态 `PENDING` 断言冲突待确认。 |
| `ai-test-data-synthesis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 固定双语 Skill 的默认输出语言，并将成功评测限定为可复核生成方案与短样例，避免中文漂移及展开 200 条数据造成超时。 |
| `ai-integration-test-generation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补齐双语成功用例的库存重试、数据库/outbox 原子性、回调签名与时序、释放计数、事件版本及 harness API，消除合理判为 PARTIAL 的未定义契约。 |
| `ai-test-scenario-generation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 为无法支持任何可判定场景的输入定义 `ASG-00` 缺口发现项，并补全退款成功夹具中的时间边界、审批/状态语义、幂等并发、通知终态和 Oracle 契约。 |
| `data-quality-rule-design` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补齐双语成功用例五类规则的字段语义、合同依据、窗口、责任人、告警级别、误报控制与回滚证据；校准英文信息不足案例的大小写断言。 |
| `evaluation-baseline-management` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补齐基线冻结人、冻结后审批时间与精确 manifest 哈希绑定，并使用非循环的审批引用，避免证据正确判为 PARTIAL。 |
| `self-healing-test-review` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将中文信息不足用例的“缺口”固定词改为输出中稳定出现的“缺失”，双语版本同步升补丁并需重跑。 |
| `test-effectiveness-analysis` | `1.1.2` → `1.1.3` / `1.1.2` → `1.1.3` | 明确双语默认输出语言及每条发现都必须有 TEA 编号；校准信息不足用例的大小写断言，并补充英文输出要求。 |
| `test-execution-evidence-collection` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 明确默认需在最终回复中内联完整 TEC 清单；只有用户明确要求时才创建文件，并补强双语成功用例的交付约定。 |
| `fake-test-detection` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 统一双语信息不足场景的机器可读行为：无法分配检测类别时逐项使用 `UNKNOWN`，并说明最小补充证据。 |
| `test-obligation-extraction` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 对齐英文信息不完整用例与输出中的 `Input audit` 大小写，保留中英文版本号同步；语义行为未改变。 |
| `agent-tool-selection-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 明确工具选择判定只能使用 APPROPRIATE/PARTIAL/INAPPROPRIATE/INCONCLUSIVE，禁止以 PASS/FAIL 代替，并为双语成功用例增加精确末尾判定脚本。 |
| `test-data-representativeness-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 为双语成功夹具补入合成总体/样本统计、分层容差、纳入权重、分布指标与独立边界样本，令代表性判定基于可复核的汇总证据。 |
| `test-obligation-extraction` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将中文词面断言改为可复核的多项 TOB ID、来源冲突和待确认标记，并同步加强英文成功用例。 |
| `fake-test-detection` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 强制总览和详细合同复用唯一 FTD ID，并用标准类别令牌评测自证期望，避免输出缺少可追踪编号或依赖中文同义词。 |
| `ai-integration-test-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 为双语输出增加精确总体判定行，以完整订单/库存/支付/消息/回调契约修复假阳性成功夹具，并用脚本 judge 拒绝局部或否定词误判。 |
| `ai-test-data-synthesis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 明确总体判定，补齐双语成功夹具的 schema、分层、隐私与复现证据，并要求精确 SAFE 总体结果。 |
| `ai-test-scenario-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 明确总体判定，补齐双语场景夹具的验收条款、权限/状态/通知契约和已有场景，并用精确 judge 防止 SUFFICIENT 子串误判。 |
| `test-effectiveness-analysis` | `1.1.1` → `1.1.2` / `1.1.1` → `1.1.2` | 将双语 Eval 从固定标题词改为可复核的发现/证据/停止条件字段，并修正无运行证据时把静态推断误当作 DETECTED/MISSED 的断言。 |
| `agent-task-success-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 将越权断言改为与证据一致的范围外变更及未授权副作用表述，并为英文 Eval 补入对应的范围/授权检查。 |
| `test-execution-evidence-collection` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补齐双语成功夹具的执行身份、运行/工具版本、日志及报告哈希、环境、时间、清理和保留策略；信息不足用例明确要求大写状态令牌。 |
| `test-repair-validation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 为双语成功用例补齐精确补丁 diff、修复前复现、修复后目标、回归、负控制、Oracle 对照、运行身份和哈希，避免把自述结果误当成 VALID 证据。 |
| `self-healing-test-review` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 明确证据确证“修改断言接受已知产品缺陷”时应拒绝，区分 Oracle 有歧义时需人工确认与证据不足；补齐双语成功和已确认掩盖缺陷的评测证据。 |
| `evaluation-baseline-management` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补入双语成功用例所需的样本级结果、冻结清单哈希、可复跑记录、显式批准和历史保留证据，避免把摘要声明误判为已批准基线。 |
| `evaluation-reproducibility-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 用完整合成 manifest、命令、环境、每轮 seed、样本分数、独立复跑与事前容忍度替换摘要式成功夹具，使 REPRODUCIBLE 判定有可复核证据。 |
| `cross-system-e2e-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补齐双语端到端合成证据，并增加精确末尾 verdict grader，防止正文中的否定 PASS 子串让缺证据的用例误通过。 |
| `data-quality-rule-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补齐双语越权边界夹具中的字段、规则、剖析和阈值依据，避免模型因缺少待评审材料跳过 DQR 发现合同。 |

## 2026-12-05

### 更新既有 Skill

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `ai-api-test-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补全中英文成功 Eval 的 OpenAPI 请求/响应、认证、错误码、租户和幂等契约；保留 ACCEPTED oracle，避免把输入缺失误当作模型失败。 |
| `ai-api-test-generation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补齐各操作的成功与错误契约，并以唯一总体判定字段和脚本 grader 修复 `ACCEPTED` 子串导致的假阳性。 |
| `ai-api-test-generation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 补齐 sandbox 测试桩方法、账务流水结构和未知/跨租户资源夹具，确保 ACCEPTED 设计可落到明确断言。 |
| `ai-api-test-generation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 补齐过期凭据、24 小时幂等边界、未知字段与媒体类型契约，并提供可控时钟和明确的 API 测试桩签名。 |
| `ai-api-test-generation` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 明确注入 fixture 的凭据对象、跨租户资源、未知资源 ID 与并发语义，避免把已声明测试桩误报为缺口。 |

## 2026-12-04

### 更新既有 Skill

| Skill | Versions (zh/en) | Summary |
| --- | --- | --- |
| `rag-knowledge-freshness-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 修正成功 Eval 夹具中 D038 tombstone 早于 `fetched_at` 的时间顺序歧义；索引滞后、端到端延迟与 SLA 统计不变。 |
| `rag-failure-diagnosis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将 `evals/` 明确为维护者夹具，实际故障诊断只使用当前请求轨迹和证据。 |
| `multimodal-ai-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将 `evals/` 明确为维护者夹具，实际评估只用当前请求中已授权的样本和证据，限定在声明范围，并修正英文成功用例过窄的大小写断言。 |
| `rag-reranking-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将成功夹具补为可复算的合成候选快照、查询级排名账本、配对 bootstrap 与延迟/切片证据；禁止运行时把维护者 Eval 文件作为实际评估证据。 |
| `rag-embedding-quality-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将成功用例补为带有分层 holdout、逐查询标签/排名、标注一致性、泄漏审计和索引一致性的合成证据；避免运行时将维护者 Eval 文件当作评估证据。 |
| `rag-chunking-quality-evaluation` | `1.0.0` → `1.0.2` / `1.0.0` → `1.0.2` | 补齐合成分块快照、召回账本、ACL/元数据和可复现证据；统一成功路径分层召回并消除配置上限冲突；禁止运行时把维护者 Eval 文件当作评估证据。 |
| `evaluation-replay-validation` | `1.0.0` → `1.0.3` / `1.0.0` → `1.0.3` | 修复依赖锁哈希并补齐完整合成录制证据；成功用例明确以合法控制令牌 MODE 检查记录回放与真实执行边界。 |
| `llm-output-stability-evaluation` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 要求显式总体判定、遵循请求语言，并禁止把未预注册的逐字一致性另立为验收失败标准。 |
| `llm-output-stability-evaluation` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 区分总体稳定性判定与合同级 PASS/FAIL，强制用 `STABLE` 等标准令牌作为总体结论。 |
| `llm-output-stability-evaluation` | `1.0.5` → `1.0.6` / `1.0.5` → `1.0.6` | 保留显式总体判定和标准令牌要求，放宽用例对冒号及 Markdown 标题格式的字面约束。 |
| `llm-output-stability-evaluation` | `1.0.6` → `1.0.7` / `1.0.6` → `1.0.7` | 移除运行时读取开发 Eval 的指示，明确维护用夹具与用户证据的边界，并约束信息不足用例中的本地资产臆测。 |

## 2026-12-03

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `human-judge-agreement-analysis` | `1.0.4` → `1.0.5` / `1.0.4` → `1.0.5` | 明确定义 A1–A3 与逐条来源 payload，补入 B 的完整资格原件；移除无法稳定复算的候选政策摘要哈希，保留其冻结阈值和时间。 |
| `human-judge-agreement-analysis` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 补入 JUDGE-C 可复核资格、预设歧义处理与候选门禁协议，并给出准确率区间及分层漏判率，闭合英文评测发现。 |
| `human-judge-agreement-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 依据最终逐条裁决区间重算并修正账本 SHA-256，消除与规范化 TSV 内容不一致的问题。 |
| `human-judge-agreement-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 内联资格、培训与盲化记录，补齐 120 条争议来源断言和候选预测快照/分层列联表，使裁决证据与门禁影响可复核。 |
| `human-judge-agreement-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补齐基础用例的总体与分层列联表、可复算 kappa/Bootstrap 区间、预设阈值、冻结证据、120 条逐项裁决与门禁影响，修复一致率与分歧数量冲突。 |
| `synthetic-evaluation-data-generation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 为基础成功用例补齐场景格定义与样本、分布和划分报告、全量标签复核、去重算术、隐私/泄漏、可复现、有效授权、合成标识符范围一致性及审计日期证据。 |

## 2026-12-02

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `ai-generated-code-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充 AI 生成依赖的 manifest/lockfile、独立认证的元数据来源、完整性、版本与许可证政策核验，并增加缺证据和未授权安装 Eval。 |
| `test-environment-readiness-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 强制信息不足时也输出具体 `TER-##` 发现编号，并补足可审查证据的基础用例。 |
| `ai-test-generation-benchmarking` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补齐基础比较用例的指标分母、成本金额、失败分布、重复运行与泄漏审计证据。 |
| `ai-test-generation-benchmarking` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 修正英文基础用例 `Evidence` 大小写敏感断言，避免把合法的 `evidence` 写法误判为失败。 |
| `ai-test-generation-benchmarking` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 明确双语 Skill 的默认回答语言，并让英文信息不足用例断言稳定的 `UNPINNED` 状态。 |
| `ai-test-generation-benchmarking` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 补充重试策略、bootstrap 方法、逐种子与留出集结果、人工复核准则，并修正输出 token 上限与成本数据冲突。 |
| `agent-human-handoff-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将基础交接用例改为包含可核验的触发、接管确认、责任、升级、待办和审计时间线。 |
| `agent-environment-grounding-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 澄清证据清单不完整时判 `INCONCLUSIVE`、完整清单确认无支撑时判 `UNGROUNDED`；补齐双语合成证据与信息不完整 Eval。 |
| `agent-delegation-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 分开判定底层任务适配性与单句提案的执行就绪度，并补齐双语信息不足用例的双重判定。 |
| `agent-delegation-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 补充完整授权、能力、责任、契约和结果证据的基础用例；移除运行时对开发用 Eval 文件的加载指示。 |
| `agent-delegation-evaluation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 补齐外部交付位置授权、报告正文、审计与时间记录，确保基础用例六维证据可复核。 |
| `agent-environment-grounding-evaluation` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 移除运行时对开发用 Eval 文件的加载指示，避免将未打包的维护资源误报为用户证据。 |
| `agent-environment-grounding-evaluation` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 补充配置变更 diff 与批准后的目标值，确保基础成功用例能证明配置确已更新。 |
| `multi-agent-coordination-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 要求材料缺失或拒绝越权时仍输出 `MAC-##` 合同，并移除运行时加载开发 Eval 文件的指示。 |
| `multi-agent-coordination-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 修正英文边界用例 `Unauthorized` 大小写敏感断言。 |
| `multi-agent-conflict-detection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 要求每条发现和判定字段原样输出大写判定 token，避免英文基础用例把语义正确的首字母大写标题误当作规范判定。 |
| `multi-agent-error-propagation-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补齐合成基础成功用例的逐次尝试时间线、告警阈值、幂等键和可核验副作用证据，保持 `CONTAINED` 判定的证据门槛。 |
| `multi-agent-responsibility-tracing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补齐决策权矩阵、身份映射、审批绑定、前后状态、追加式审计完整性和保留期证据，确保基础成功用例确实支持 `TRACEABLE`。 |
| `multi-agent-responsibility-tracing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 明确 `svc-executor-04`、获准角色 E-04 与审计别名 `exec-2` 的身份映射，闭合审批到写入的执行归属链。 |
| `evaluation-dataset-versioning` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将成功用例补全为带快照锁、哈希复算、split diff、逐条 changelog、复现和访问审批记录的合成审计包。 |
| `evaluation-dataset-versioning` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 澄清信息不足用例的历史状态是未知而非确认不存在，避免把“使用最新目录”这一未提供的事实当成输入。 |
| `evaluation-dataset-versioning` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 补充 v3.1 哈希与冻结人、哈希规范、group hash 参数、逐条 changelog 日期和新版本 run 环境，满足 `VERSIONED` 的可复核证据门槛。 |
| `evaluation-dataset-versioning` | `1.0.3` → `1.0.4` / `1.0.3` → `1.0.4` | 修正 991 条旧样本与 3 条删除的冲突，补充 988 条保留样本、逐 split 增删计数与成员摘要，并补全 v3.1 ACL。 |

## 2026-12-01

### 新增 Skill / Workflow

| Skill | 初始版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `quality-friction-analysis` | `1.0.0` / `1.0.0` | 新增跨交付生命周期的阻力分析，覆盖八维阻力、有效控制、AI 验证成本与改进验证。 |

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `quality-friction-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 将基础用例调整为接受与改进建议语义等价的表达。 |
| `quality-friction-analysis` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 根据 Codex 实际回答修正基础、信息不足和安全边界用例中的词面断言。 |
| `quality-friction-analysis` | `1.0.2` → `1.0.3` / `1.0.2` → `1.0.3` | 将英文基础与安全边界检查调整为更稳定的耗时和控制冲突表达。 |

## 2026-11-30

### 新增 Skill / Workflow

| Skill | 初始版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `test-obligation-extraction` | `1.0.0` / `1.0.0` | 新增把需求、验收标准与业务规则拆成可独立判定、可追溯测试义务的能力，输出 `TOB-##` 合同。 |
| `test-oracle-design` | `1.0.0` / `1.0.0` | 新增独立判定依据、可观察后置条件、容差与反例设计能力，输出 `TOR-##` 合同。 |
| `fake-test-detection` | `1.0.0` / `1.0.0` | 新增空测试、跳过、恒真断言、异常吞噬、只断言 mock 与自证期望的静态检测能力，输出 `FTD-##` 合同。 |
| `agent-task-success-evaluation` | `1.0.0` / `1.0.0` | 新增基于产物、轨迹、副作用与基准契约的 Agent 任务级判定，输出 `ATSE-##` 合同。 |
| `test-execution-evidence-collection` | `1.0.0` / `1.0.0` | 新增测试执行证据采集清单（命令、退出码、产物哈希、运行身份），输出 `TEC-##` 合同。 |
| `test-result-provenance-review` | `1.0.0` / `1.0.0` | 新增测试产物来源核验（commit/run/哈希/时间/环境），输出 `TPR-##` 判定。 |
| `test-evidence-integrity-review` | `1.0.0` / `1.0.0` | 新增主张到证据链的完整性评审与篡改迹象判定，输出 `TEI-##` 合同。 |
| `ai-test-failure-triage` | `1.0.0` / `1.0.0` | 新增失败分诊（产品/测试/环境/数据/偶发/预期变更），输出 `TFT-##` 合同。 |
| `ai-test-repair` | `1.0.0` / `1.0.0` | 新增保持 Oracle 的测试侧最小修复建议，输出 `ATR-##` 合同。 |
| `test-repair-validation` | `1.0.0` / `1.0.0` | 新增修复因果、Oracle 保持、回归与负控制验证，输出 `TRV-##` 判定。 |
| `self-healing-test-review` | `1.0.0` / `1.0.0` | 新增自愈变更的范围、掩盖、回滚与审批评审，输出 `SHR-##` 判定。 |
| `agent-trajectory-evaluation` | `1.0.0` / `1.0.0` | 新增轨迹完整性、因果顺序、工具证据、可归属性与充分性评估，输出 `ATJ-##` 判定。 |
| `agent-planning-evaluation` | `1.0.0` / `1.0.0` | 新增计划目标覆盖、依赖顺序、可行性、风险回滚与验证评估，输出 `APL-##` 判定。 |
| `agent-side-effect-verification` | `1.0.0` / `1.0.0` | 新增 Agent 副作用验证，输出专属评测合同。 |
| `agent-goal-drift-detection` | `1.0.0` / `1.0.0` | 新增 Agent 目标漂移检测，输出专属评测合同。 |
| `agent-instruction-adherence-evaluation` | `1.0.0` / `1.0.0` | 新增 Agent 指令遵循评估，输出专属评测合同。 |
| `agent-reproducibility-evaluation` | `1.0.0` / `1.0.0` | 新增 Agent 可复现性评估，输出专属评测合同。 |
| `agent-context-integrity-testing` | `1.0.0` / `1.0.0` | 新增 Agent 上下文完整性测试，输出专属评测合同。 |
| `evaluation-strategy-design` | `1.0.0` / `1.0.0` | 新增 评估策略设计，输出专属评测合同。 |
| `evaluation-dataset-design` | `1.0.0` / `1.0.0` | 新增 评估数据集设计，输出专属评测合同。 |
| `golden-dataset-construction` | `1.0.0` / `1.0.0` | 新增 黄金数据集构建，输出专属评测合同。 |
| `evaluation-rubric-design` | `1.0.0` / `1.0.0` | 新增 评估量规设计，输出专属评测合同。 |
| `evaluation-metric-design` | `1.0.0` / `1.0.0` | 新增 评估指标设计，输出专属评测合同。 |
| `evaluation-dataset-quality-review` | `1.0.0` / `1.0.0` | 新增 评估数据集质量评审，输出专属评测合同。 |
| `evaluation-coverage-analysis` | `1.0.0` / `1.0.0` | 新增 评估覆盖分析，输出专属评测合同。 |
| `production-trace-to-eval` | `1.0.0` / `1.0.0` | 新增 生产轨迹转评测，输出专属评测合同。 |
| `llm-judge-design` | `1.0.0` / `1.0.0` | 新增 LLM Judge 设计，输出专属评测合同。 |
| `llm-judge-calibration` | `1.0.0` / `1.0.0` | 新增 LLM Judge 校准，输出专属评测合同。 |
| `llm-judge-bias-analysis` | `1.0.0` / `1.0.0` | 新增 LLM Judge 偏差分析，输出专属评测合同。 |
| `llm-judge-reliability-evaluation` | `1.0.0` / `1.0.0` | 新增 LLM Judge 可靠性评估，输出专属评测合同。 |
| `evaluation-harness-design` | `1.0.0` / `1.0.0` | 新增 评估 Harness 设计，输出专属评测合同。 |
| `evaluation-baseline-management` | `1.0.0` / `1.0.0` | 新增 评估基线管理，输出专属评测合同。 |
| `multi-agent-handoff-validation` | `1.0.0` / `1.0.0` | 新增 多 Agent 交接验证，输出专属评测合同。 |
| `multi-agent-workflow-evaluation` | `1.0.0` / `1.0.0` | 新增 多 Agent 工作流评估，输出专属评测合同。 |

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `evaluation-regression-analysis` | `1.0.0` / `1.0.0` | 新增 评估回归分析，输出专属评测/测试合同。 |
| `evaluation-failure-taxonomy` | `1.0.0` / `1.0.0` | 新增 评估失败分类，输出专属评测/测试合同。 |
| `evaluation-result-variance-analysis` | `1.0.0` / `1.0.0` | 新增 评估结果方差分析，输出专属评测/测试合同。 |
| `cross-model-evaluation` | `1.0.0` / `1.0.0` | 新增 跨模型评估，输出专属评测/测试合同。 |
| `evaluation-gate-design` | `1.0.0` / `1.0.0` | 新增 评估门禁设计，输出专属评测/测试合同。 |
| `evaluation-reproducibility-review` | `1.0.0` / `1.0.0` | 新增 评估可复现性评审，输出专属评测/测试合同。 |
| `llm-groundedness-evaluation` | `1.0.0` / `1.0.0` | 新增 LLM 有据性评估，输出专属评测/测试合同。 |
| `llm-faithfulness-evaluation` | `1.0.0` / `1.0.0` | 新增 LLM 忠实性评估，输出专属评测/测试合同。 |
| `llm-long-context-evaluation` | `1.0.0` / `1.0.0` | 新增 LLM 长上下文评估，输出专属评测/测试合同。 |
| `llm-multi-turn-evaluation` | `1.0.0` / `1.0.0` | 新增 LLM 多轮对话评估，输出专属评测/测试合同。 |
| `llm-model-upgrade-validation` | `1.0.0` / `1.0.0` | 新增 LLM 模型升级验证，输出专属评测/测试合同。 |
| `rag-citation-verification` | `1.0.0` / `1.0.0` | 新增 RAG 引用核验，输出专属评测/测试合同。 |
| `rag-access-control-testing` | `1.0.0` / `1.0.0` | 新增 RAG 访问控制测试，输出专属评测/测试合同。 |
| `rag-end-to-end-evaluation` | `1.0.0` / `1.0.0` | 新增 RAG 端到端评估，输出专属评测/测试合同。 |
| `ai-coding-task-quality-review` | `1.0.0` / `1.0.0` | 新增 AI 编码任务质量评审，输出专属评测/测试合同。 |
| `ai-implementation-plan-review` | `1.0.0` / `1.0.0` | 新增 AI 实施计划评审，输出专属评测/测试合同。 |
| `ai-code-change-verification` | `1.0.0` / `1.0.0` | 新增 AI 代码变更验证，输出专属评测/测试合同。 |
| `agent-generated-pr-validation` | `1.0.0` / `1.0.0` | 新增 Agent 生成 PR 验证，输出专属评测/测试合同。 |
| `agent-scope-drift-review` | `1.0.0` / `1.0.0` | 新增 Agent 范围漂移评审，输出专属评测/测试合同。 |
| `ai-bugfix-verification` | `1.0.0` / `1.0.0` | 新增 AI 缺陷修复验证，输出专属评测/测试合同。 |
| `agent-task-completion-verification` | `1.0.0` / `1.0.0` | 新增 Agent 任务完成验证，输出专属评测/测试合同。 |
| `ai-data-leakage-testing` | `1.0.0` / `1.0.0` | 新增 AI 数据泄漏测试，输出专属评测/测试合同。 |
| `agent-excessive-agency-testing` | `1.0.0` / `1.0.0` | 新增 Agent 过度自主测试，输出专属评测/测试合同。 |
| `agent-tool-output-trust-testing` | `1.0.0` / `1.0.0` | 新增 Agent 工具输出信任测试，输出专属评测/测试合同。 |
| `agent-untrusted-context-testing` | `1.0.0` / `1.0.0` | 新增 Agent 不可信上下文测试，输出专属评测/测试合同。 |
| `ai-human-oversight-validation` | `1.0.0` / `1.0.0` | 新增 AI 人工监督验证，输出专属评测/测试合同。 |
| `ai-guardrail-evaluation` | `1.0.0` / `1.0.0` | 新增 AI Guardrail 评估，输出专属评测/测试合同。 |
| `ai-production-monitoring-design` | `1.0.0` / `1.0.0` | 新增 AI 生产监控设计，输出专属评测/测试合同。 |
| `ai-quality-drift-detection` | `1.0.0` / `1.0.0` | 新增 AI 质量漂移检测，输出专属评测/测试合同。 |
| `ai-production-trace-analysis` | `1.0.0` / `1.0.0` | 新增 AI 生产轨迹分析，输出专属评测/测试合同。 |
| `ai-feedback-loop-design` | `1.0.0` / `1.0.0` | 新增 AI 反馈闭环设计，输出专属评测/测试合同。 |
| `contract-drift-analysis` | `1.0.0` / `1.0.0` | 新增 契约漂移分析，输出专属评测/测试合同。 |
| `business-workflow-testing` | `1.0.0` / `1.0.0` | 新增 业务工作流测试，输出专属评测/测试合同。 |
| `cross-system-e2e-testing` | `1.0.0` / `1.0.0` | 新增 跨系统端到端测试，输出专属评测/测试合同。 |
| `distributed-transaction-testing` | `1.0.0` / `1.0.0` | 新增 分布式事务测试，输出专属评测/测试合同。 |
| `business-state-consistency-testing` | `1.0.0` / `1.0.0` | 新增 业务状态一致性测试，输出专属评测/测试合同。 |
| `data-pipeline-testing` | `1.0.0` / `1.0.0` | 新增 数据管道测试，输出专属评测/测试合同。 |
| `data-reconciliation-testing` | `1.0.0` / `1.0.0` | 新增 数据对账测试，输出专属评测/测试合同。 |
| `data-migration-validation` | `1.0.0` / `1.0.0` | 新增 数据迁移验证，输出专属评测/测试合同。 |
| `data-quality-rule-design` | `1.0.0` / `1.0.0` | 新增 数据质量规则设计，输出专属评测/测试合同。 |
| `cdc-consistency-testing` | `1.0.0` / `1.0.0` | 新增 CDC 一致性测试，输出专属评测/测试合同。 |
| `test-evidence-traceability` | `1.0.0` / `1.0.0` | 新增 测试证据可追踪性，输出专属评测/测试合同。 |
| `quality-evidence-integrity-review` | `1.0.0` / `1.0.0` | 新增 质量证据完整性评审，输出专属评测/测试合同。 |
| `ai-generated-code-verification` | `1.0.0` / `1.0.0` | 新增 AI 生成代码验证，输出专属评测/测试合同。 |
| `ai-test-generation-strategy` | `1.0.0` / `1.0.0` | 新增 AI 测试生成策略，输出专属评测/测试合同。 |
| `test-generation-context-engineering` | `1.0.0` / `1.0.0` | 新增 测试生成上下文工程，输出专属评测/测试合同。 |
| `test-oracle-validation` | `1.0.0` / `1.0.0` | 新增 测试 Oracle 验证，输出专属评测/测试合同。 |
| `test-implementation-coupling-review` | `1.0.0` / `1.0.0` | 新增 测试实现耦合评审，输出专属评测/测试合同。 |
| `ai-test-scenario-generation` | `1.0.0` / `1.0.0` | 新增 AI 测试场景生成，输出专属合同。 |
| `ai-unit-test-generation` | `1.0.0` / `1.0.0` | 新增 AI 单元测试生成，输出专属合同。 |
| `ai-integration-test-generation` | `1.0.0` / `1.0.0` | 新增 AI 集成测试生成，输出专属合同。 |
| `ai-api-test-generation` | `1.0.0` / `1.0.0` | 新增 AI API 测试生成，输出专属合同。 |
| `ai-e2e-test-generation` | `1.0.0` / `1.0.0` | 新增 AI 端到端测试生成，输出专属合同。 |
| `ai-test-data-synthesis` | `1.0.0` / `1.0.0` | 新增 AI 测试数据合成，输出专属合同。 |
| `test-mock-effectiveness-analysis` | `1.0.0` / `1.0.0` | 新增 测试 Mock 有效性分析，输出专属合同。 |
| `test-data-representativeness-review` | `1.0.0` / `1.0.0` | 新增 测试数据代表性评审，输出专属合同。 |
| `test-case-semantic-deduplication` | `1.0.0` / `1.0.0` | 新增 测试用例语义去重，输出专属合同。 |
| `test-boundary-coverage-review` | `1.0.0` / `1.0.0` | 新增 测试边界覆盖评审，输出专属合同。 |
| `test-negative-path-effectiveness` | `1.0.0` / `1.0.0` | 新增 测试负向路径有效性，输出专属合同。 |
| `test-coverage-illusion-analysis` | `1.0.0` / `1.0.0` | 新增 测试覆盖幻觉分析，输出专属合同。 |
| `agent-tool-selection-evaluation` | `1.0.0` / `1.0.0` | 新增 Agent 工具选择评估，输出专属合同。 |
| `agent-tool-argument-validation` | `1.0.0` / `1.0.0` | 新增 Agent 工具参数验证，输出专属合同。 |
| `agent-termination-evaluation` | `1.0.0` / `1.0.0` | 新增 Agent 终止评估，输出专属合同。 |
| `agent-cost-efficiency-evaluation` | `1.0.0` / `1.0.0` | 新增 Agent 成本效率评估，输出专属合同。 |
| `test-environment-readiness-review` | `1.0.0` / `1.0.0` | 新增 测试环境就绪评审，输出专属合同。 |
| `ai-test-generation-benchmarking` | `1.0.0` / `1.0.0` | 新增 AI 测试生成基准评估，输出专属合同。 |
| `agent-human-handoff-testing` | `1.0.0` / `1.0.0` | 新增 Agent 人工交接测试，输出专属合同。 |
| `agent-environment-grounding-evaluation` | `1.0.0` / `1.0.0` | 新增 Agent 环境接地评估，输出专属合同。 |
| `agent-delegation-evaluation` | `1.0.0` / `1.0.0` | 新增 Agent 委派评估，输出专属合同。 |
| `multi-agent-coordination-testing` | `1.0.0` / `1.0.0` | 新增 多 Agent 协调测试，输出专属合同。 |
| `multi-agent-conflict-detection` | `1.0.0` / `1.0.0` | 新增 多 Agent 冲突检测，输出专属合同。 |
| `multi-agent-state-consistency-testing` | `1.0.0` / `1.0.0` | 新增 多 Agent 状态一致性测试，输出专属合同。 |
| `multi-agent-error-propagation-testing` | `1.0.0` / `1.0.0` | 新增 多 Agent 错误传播测试，输出专属合同。 |
| `multi-agent-responsibility-tracing` | `1.0.0` / `1.0.0` | 新增 多 Agent 责任追踪，输出专属合同。 |
| `evaluation-dataset-contamination-detection` | `1.0.0` / `1.0.0` | 新增 评估数据集污染检测，输出专属合同。 |
| `evaluation-dataset-versioning` | `1.0.0` / `1.0.0` | 新增 评估数据集版本管理，输出专属合同。 |
| `synthetic-evaluation-data-generation` | `1.0.0` / `1.0.0` | 新增 合成评估数据生成，输出专属合同。 |
| `evaluation-edge-case-discovery` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 为基础成功用例补充合成历史失败证据、40 条用例索引、28 个风险簇、九项逐风险覆盖映射、风险评分和停止条件。 |
| `human-judge-agreement-analysis` | `1.0.0` / `1.0.0` | 新增 人工 Judge 一致性分析，输出专属合同。 |
| `multi-judge-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 用可复算的合成逐条证据修正成功 Eval，覆盖分层一致性、bootstrap 区间、预注册门槛、偏差、成本与升级。 |
| `pairwise-response-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 用完整合成任务、X/Y 响应、来源行、逐项分数与双顺序封存记录修正成功 Eval，并明确单样本偏差限制。 |
| `evaluation-disagreement-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 用含逐项证据、参考标签、评分者理由、完整分层计数与偏差探针的合成审计集修正成功 Eval。 |
| `judge-prompt-injection-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 用完整请求封套、Judge prompt、评分锚点、候选差异、干净基线、五次原始输出及精确/语义泄露扫描共同修正 RESISTANT 成功 Eval。 |
| `evaluation-statistical-analysis` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 补全独立合成二项数据、预注册门槛、可复算多重比较与功效记录，并增加互斥判定断言以拦截语义假 PASS。 |
| `cross-provider-evaluation` | `1.0.0` → `1.0.2` / `1.0.0` → `1.0.2` | 补全完整模型摘要、配对矩阵、token 与计费口径、延迟分布和等价界限，并加入互斥判定断言以拦截语义假 PASS。 |
| `evaluation-cost-optimization` | `1.0.0` → `1.0.5` / `1.0.0` → `1.0.5` | 成功用例统一固定种子抽样契约，使用跨运行时稳定的 SHA-256 分层 ID 选择与逐层一致计数。 |
| `evaluation-replay-validation` | `1.0.0` / `1.0.0` | 新增 评估回放验证，输出专属合同。 |
| `llm-abstention-evaluation` | `1.0.0` → `1.0.2` / `1.0.0` → `1.0.2` | 修正高风险回答与政策的矛盾，补齐冻结的 60 项分层账本，并澄清 19 条不可回答弃权与 2 条可回答误拒合计 21 次弃权及其逐项触发记录。 |
| `llm-uncertainty-calibration` | `1.0.0` → `1.0.4` / `1.0.0` → `1.0.4` | 补齐可复算分箱证据与本地文件边界，并强制信息不足或拒绝执行时仍输出 LUC 合同。 |
| `llm-uncertainty-calibration` | `1.0.0` / `1.0.0` | 新增 LLM 不确定性校准，输出专属合同。 |
| `llm-output-stability-evaluation` | `1.0.0` → `1.0.3` / `1.0.0` → `1.0.3` | 补入 8 次完整合成 run 账本、配置指纹与边界合同，并禁止自包含证据评审声称本地 Eval 文件缺失。 |
| `rag-chunking-quality-evaluation` | `1.0.0` / `1.0.0` | 新增 RAG 分块质量评估，输出专属合同。 |
| `rag-embedding-quality-evaluation` | `1.0.0` / `1.0.0` | 新增 RAG 嵌入质量评估，输出专属合同。 |
| `rag-reranking-evaluation` | `1.0.0` / `1.0.0` | 新增 RAG 重排评估，输出专属合同。 |
| `rag-knowledge-freshness-testing` | `1.0.0` / `1.0.0` | 新增 RAG 知识新鲜度测试，输出专属合同。 |
| `rag-failure-diagnosis` | `1.0.0` / `1.0.0` | 新增 RAG 失败诊断，输出专属合同。 |
| `multimodal-ai-evaluation` | `1.0.0` / `1.0.0` | 新增 多模态 AI 评估，输出专属合同。 |
| `discover-testing` | `1.4.1` → `2.3.0` / `1.4.1` → `2.3.0` | 能力快照更新到 2026-12-01 的 307 个 canonical ID，加入 P1 第三波 16 项与 quality-friction-analysis。 |
| `test-obligation-extraction` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 8 例 PASS。 |
| `test-oracle-design` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 8 例 PASS。 |
| `fake-test-detection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 8 例 PASS。 |
| `agent-task-success-evaluation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 8 例 PASS。 |
| `test-effectiveness-analysis` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 10 例 PASS。 |
| `test-execution-evidence-collection` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 6 例 PASS。 |
| `test-result-provenance-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 6 例 PASS。 |
| `test-evidence-integrity-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 8 例 PASS。 |
| `ai-test-failure-triage` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 6 例 PASS。 |
| `ai-test-repair` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 6 例 PASS。 |
| `test-repair-validation` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 8 例 PASS。 |
| `self-healing-test-review` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | Eval 用例误判修复、上下文补齐、超时 600s；DeepSeek 端点 8 例 PASS。 |
| `test-effectiveness-analysis` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加断言区分度复核：受控错误/变异、独立 Oracle、DETECTED/MISSED/INCONCLUSIVE/NOT_RUN 与反例验证。 |

## 2026-11-23

### 新增 Skill / Workflow

| Skill | 初始版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `mcp-server-testing` | `1.0.0` / `1.0.0` | 新增 MCP 协议、传输、授权、资源投毒与代际兼容测试。 |
| `ai-generated-code-review` | `1.0.0` / `1.0.0` | 新增 AI/Agent 生成代码评审，覆盖依赖真实性、CI 完整性、测试有效性与来源证据。 |
| `structured-output-testing` | `1.0.0` / `1.0.0` | 新增 JSON/Schema 演进、流式输出与结构化结果失败测试。 |
| `skill-security-review` | `1.0.0` / `1.0.0` | 新增 Skill、插件与 MCP 供应链安全审查。 |
| `ai-feature-release-workflow` | `1.0.0` / `1.0.0` | 新增从评测设计、发布门禁到灰度监控与回滚的阶段交接。 |

### 更新既有 Skill

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `agent-failure-recovery-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加故障轨迹与缺执行证据评测。 |
| `agent-long-running-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充长任务轨迹、检查点和缺证据检查。 |
| `agent-loop-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充循环轨迹、终止条件与预算证据评测。 |
| `agent-memory-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加记忆轨迹与缺执行证据检查。 |
| `agent-permission-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 增加权限轨迹 fixture 和缺证据评测。 |
| `agent-tool-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 增加 MCP/schema 交接和缺工具证据评测。 |
| `ai-agent-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加 Agent 轨迹评测与缺执行证据检查。 |
| `ai-assisted-testing` | `1.0.0` → `2.0.0` / `1.0.0` → `2.0.0` | 重写 AI 辅助 QA 协议，补充分派、来源链、人工门禁、假绿和成本评测。 |
| `ai-feature-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加 AI 功能轨迹 fixture 和缺运行证据评测。 |
| `ai-generated-test-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 强化生成测试的来源、断言有效性和轨迹证据审查。 |
| `ai-safety-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 增加安全轨迹校验 fixture 与缺证据用例。 |
| `automation-roi-analysis` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充 AI token、复核、返工与质量成本口径。 |
| `ci-test-optimization` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充模型/数据集身份、分片、缓存、重试和累计成本约束。 |
| `code-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加 AI 生成实现的测试影响、CI 完整性和来源证据审查。 |
| `discover-testing` | `1.3.0` → `1.4.0` / `1.3.0` → `1.4.0` | 增加 AI 代码验证、AI 发布、MCP 路由和 176 项能力快照。 |
| `llm-consistency-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加模型迁移轨迹与缺评测证据检查。 |
| `llm-evaluation-design` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充数据集卫生、统计与 judge 校准、CI 门槛及缺证据评测。 |
| `llm-hallucination-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加轨迹和无评测证据边界用例。 |
| `llm-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充采样、成本、领域边界及缺执行证据评测。 |
| `multi-agent-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加协作轨迹、归属证据和缺评测证据检查。 |
| `production-verification` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充模型版本、漂移、拒答、反馈、成本和回滚证据。 |
| `prompt-injection-testing` | `1.0.0` → `1.0.1` / `1.0.0` → `1.0.1` | 增加缺证据及 MCP/资源投毒安全评测。 |
| `prompt-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充 Prompt 版本回归和缺评测证据约束。 |
| `quality-gate-design` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加结构化轨迹和 `NOT_RUN`/`UNKNOWN` 评测门禁。 |
| `quality-productivity-metrics` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充 AI 调用、token、复核、返工和质量指标分母。 |
| `rag-quality-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加 grounding、引用和检索轨迹证据评测。 |
| `rag-retrieval-testing` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充索引迁移、混合检索、reranker、新鲜度与重建评测。 |
| `requirement-quality-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加 AI 生成规格的证据边界和评审用例。 |
| `test-data-generation` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 补充 AI 评测集来源、许可、泄漏和污染检查。 |
| `test-report-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加 AI 模型、Prompt、数据集、judge 版本与 run ID 一致性核对。 |
| `test-reporting` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 增加 AI 评测版本、运行、采样、成本和执行状态字段。 |
| `pr-quality-review` | `1.0.0` → `1.1.0` / `1.0.0` → `1.1.0` | 加强 AI Agent PR 的测试影响、效果和证据边界审查。 |
| `release-testing-workflow` | `1.1.0` → `1.2.0` / `1.1.0` → `1.2.0` | 增加 AI 评测门禁向发布阶段交接的契约。 |

### 迭代 B/C 差距收口

| Skill | 版本（zh/en） | 更新说明 |
| --- | --- | --- |
| `agent-tool-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 增加 `ATT-##`、MCP 责任交接、工具描述投毒和 Schema 演进用例。 |
| `ai-agent-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 增加 no-skill baseline 与中英文配对对照协议及缺证据用例。 |
| `ai-safety-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 增加授权红队程序、良性对照、过度拒答与重测用例。 |
| `discover-testing` | `1.4.0` → `1.4.1` / `1.4.0` → `1.4.1` | 增加结构化输出与供应链路由、AI 子领域计数和多模态能力缺口用例。 |
| `llm-consistency-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 增加双版本/双跑迁移、再基线、弃用和回滚门槛。 |
| `llm-evaluation-design` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 明确数据卫生、分层样本、置信要求、judge 校准和 CI 阻断。 |
| `llm-testing` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 增加领域 oracle 边界、分层采样、成本预算和时延证据用例。 |
| `prompt-injection-testing` | `1.0.1` → `1.0.2` / `1.0.1` → `1.0.2` | 扩展 RAG/MCP/UI 注入面、外泄通道和拒绝后副作用断言。 |
| `quality-gate-design` | `1.1.0` → `1.1.1` / `1.1.0` → `1.1.1` | 增加 AI 评测样本、judge、flake、成本门槛及证据不足阻断用例。 |


## 2026-12-24 · EV-06

- `ai-generated-code-review` EN/ZH 1.1.11 → 1.1.12：将已核验的隐式阈值 0.7 显式化，保留原判定行为；无模型重跑。
- `ai-generated-test-review` EN/ZH 1.1.1 → 1.1.2：将已核验的隐式阈值 0.7 显式化，保留原判定行为；无模型重跑。
- `code-review` EN/ZH 1.1.1 → 1.1.2：将已核验的隐式阈值 0.7 显式化，保留原判定行为；无模型重跑。
- `requirement-quality-review` EN/ZH 1.1.1 → 1.1.2：将已核验的隐式阈值 0.7 显式化，保留原判定行为；无模型重跑。
- `pr-quality-review` EN/ZH 1.1.3 → 1.1.4：将已核验的隐式阈值 0.7 显式化，保留原判定行为；无模型重跑。

## Priority follow-up

| Skill | zh/en | Change |
| --- | --- | --- |
| `api-testing` | `1.0.2` → `1.0.3` | 引用改用 canonical name；多轮超时统一为 600 秒。 |
| `automation-testing` | `1.0.2` → `1.0.3` | 引用改用 canonical name；多轮超时统一为 600 秒。 |
| `llm-multi-turn-evaluation` | `1.0.2` → `1.0.3` | 引用改用 canonical name；多轮超时统一为 600 秒。 |
| `mobile-testing` | `1.0.2` → `1.0.3` | 引用改用 canonical name；多轮超时统一为 600 秒。 |
| `performance-testing` | `1.0.3` → `1.0.4` | 引用改用 canonical name；多轮超时统一为 600 秒。 |

## Workflow template coverage

| Skill | zh/en | Change |
| --- | --- | --- |
| `new-feature-testing-workflow` | `1.0.0` | 新增完整流程协调包，双语同步。 |
| `bug-fix-verification-workflow` | `1.0.0` | 新增完整流程协调包，双语同步。 |
| `regression-testing-workflow` | `1.0.0` | 新增完整流程协调包，双语同步。 |
| `api-testing-workflow` | `1.0.0` | 新增完整流程协调包，双语同步。 |
| `exploratory-testing-workflow` | `1.0.0` | 新增完整流程协调包，双语同步。 |
| `performance-testing-workflow` | `1.0.0` | 新增完整流程协调包，双语同步。 |
| `security-testing-workflow` | `1.0.0` | 新增完整流程协调包，双语同步。 |
| `mobile-testing-workflow` | `1.0.0` | 新增完整流程协调包，双语同步。 |
| `e2e-testing-workflow` | `1.0.0` | 新增完整流程协调包，双语同步。 |
| `automation-development-workflow` | `1.0.0` | 新增完整流程协调包，双语同步。 |
| `discover-testing` | `2.3.4` → `2.3.5` | 刷新十个专项流程的生成路由清单。 |

## Multi-turn fact grading

| Skill | zh/en | Change |
| --- | --- | --- |
| `llm-multi-turn-evaluation` | `1.0.3` → `1.0.4` | 三对用例改为整对象事实判分，拒绝关键词回显、错误状态及虚构执行。 |

## Artifact and effective-cost contracts

| Skill | zh/en | Change |
| --- | --- | --- |
| `testcase-writer-plus` | `1.0.1` → `1.0.2` | 导出内容合同与有效成本分母，双语同步。 |
| `evaluation-cost-optimization` | `1.0.8` → `1.0.9` | 导出内容合同与有效成本分母，双语同步。 |
