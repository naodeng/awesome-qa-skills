<div align="right"><strong>🇨🇳 中文</strong> | <a href="./README_EN.md">🇬🇧 English</a></div>

# Skill Quality Engineering Toolkit（SQET）

> 版本：1.1<br>
> 核心模型：Skill Quality Evaluation Model（SQEM）<br>
> 当前状态：Pilot validation

SQET 是 Awesome QA Skills 的 Skill 质量工程方法层，用于设计、评估、验证、演进和审查 Agent Skill。它定义质量声明、评测契约、风险和证据边界；它不是一个可安装的 Skill，也不是第二套 Eval Engine。

## 文档入口

- [Skill Quality Evaluation Model（SQEM）](./SKILL_QUALITY_EVALUATION_MODEL.md)：七个质量域、L1-L4 验证层级、E1-E4 证据层级和 Quality Claim Gate。
- [Skill Eval Contract](./SKILL_EVAL_CONTRACT.md)：Case 类型、Judge、运行元数据、失败分类和证据状态。
- [SQEM Pilot](./SKILL_QUALITY_PILOT.md)：五个 SQEM 方法论 Pilot 候选及阶段、指标和退出条件。

从[Quick Start](./QUICK_START.md)开始，按风险、行为、用例和证据完成一次评审。

[实践指南](./PRACTICE_GUIDE.md)汇总完整流程，各专题规则见[指南目录](./guides/README.md)。


[分析型案例](./examples/analytical-skill.md)连接行为、用例与历史证据。

[评测设计](./EVALUATION_DESIGN.md)

[执行型案例](./examples/executable-skill.md) · [Router 案例](./examples/router-skill.md)

### 模板

- [Behavior Contract](./templates/SKILL_BEHAVIOR_CONTRACT_TEMPLATE_ZH.md)
- [Evidence Report](./templates/SKILL_EVIDENCE_REPORT_TEMPLATE_ZH.md)
- [Quality CI Guide](./templates/SKILL_QUALITY_CI_GUIDE_ZH.md)
- [Quality Profile](./templates/SKILL_QUALITY_PROFILE_TEMPLATE_ZH.md)
- [Quality Profile JSON Starter](./templates/SKILL_QUALITY_PROFILE_STARTER.json)：校验器可读取的语言无关档案起始结构。
- [Risk Profile](./templates/SKILL_RISK_PROFILE_TEMPLATE_ZH.md)

- [BENCHMARK_PLAN_TEMPLATE](./templates/BENCHMARK_PLAN_TEMPLATE_ZH.md)
- [JUDGE_CALIBRATION_TEMPLATE](./templates/JUDGE_CALIBRATION_TEMPLATE_ZH.md)
- [PILOT_DECISION_TEMPLATE](./templates/PILOT_DECISION_TEMPLATE_ZH.md)

## 离线校验工具

`scripts/check_skill_quality_profile.py` 校验质量档案、声明、证据哈希与包版本关联，也可生成人类可读摘要、按 Git 变更推荐复核范围、生成 Skill 包指纹并比较历史文件清单。工具只验证结构和来源，评审结论仍由评审者负责。

```bash
python3 scripts/check_skill_quality_profile.py validate-all
python3 scripts/check_skill_quality_profile.py summary docs/governance/data/skill-quality-profiles/functional-testing-zh.json
python3 scripts/check_skill_quality_profile.py impact --base main
```

## 与仓库其他层的关系

- `skills/{zh,en}/skill-engineering/` 存放可被 Agent 调用的 Skill；SQET 文档只描述质量方法和标准，不替代这些 Skill。
- 各 Skill 在 `skills/{zh,en}/.../evals/` 维护自己的配置和用例。跨 Skill 测试输入存放在 `scripts/tests/fixtures/`，注明来源、维护方、适用范围和验证方式。Skill 安装与运行不得依赖这些夹具。
- 治理维护的 [BM-01/BM-03 样例](../../scripts/tests/fixtures/v39-m0/fixtures.json)根据审查包的合成设计构建，供两个 Skill 的专项对照使用。它们不替代 Skill-local Eval。运行 `python3 scripts/run_v39_m0_spike.py` 可核对参考断言与记录状态，Codex 输入可用 `python3 scripts/render_v39_m0_codex_input.py BM-03-P01-r2` 生成。结果与限制见 [M0 证据补充](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs/reviews/2026-12-15-v39-m0-evidence-followup.md)。
- `docs/governance/data/skill-quality-profiles/` 保存绑定包指纹的质量档案；没有运行证据时保持 `NOT_RUN`、`BLOCKED`、`UNASSESSED`、`NOT_SCORED` 或 `INSUFFICIENT_EVIDENCE`。
- 站点文章属于网站内容，不作为本 Toolkit 的方法论入口。

## 现有事实来源

SQET 复用仓库已有治理契约，不重新定义同名规则：

- [Quality Score 与最低 Eval 契约](../governance/QUALITY_SCORE_EVAL_CONTRACT.md) 负责上游静态 Quality Score、旧九维记录的历史边界和最低 Eval 要求；新任务不再手工赋九维分。
- [Skill Evaluation Contract](../governance/SKILL_EVALUATION_CONTRACT.md) 负责运行证据状态、失败分类和 Router `skill.selection` / `selected_skills` 结构化选择证据。
- [Skill Evaluation Quality Loop](../governance/SKILL_EVALUATION_DESIGN.md) 负责现有 `skill-up`、本地 trace 规则和评测工作流边界。
- [现有 Skill Evaluation Pilots](../governance/SKILL_EVALUATION_CONTRACT.md#pilot-contracts) 记录 `requirements-analysis`、`ui-test-playwright` 和 `discover-testing` 的既有 Pilot。

因此，当前 SQET 结论是 **Pilot validation**，不是全仓库 runtime quality 证明、跨模型兼容性证明、业务验收或 release approval。核心规则是：

```text
Quality Claim <= Available Evidence
```

在没有真实 Agent、目标环境、跨模型或业务验收证据时，文档和报告必须明确限制，不得把静态门禁或 `skill-up validate` 写成运行效果结论。

## 证据与适用范围

用[证据报告模板](./templates/SKILL_EVIDENCE_REPORT_TEMPLATE_ZH.md)记录包版本、用例、环境、请求与实际模型、判定及限制。未知字段填 `unknown`。原始运行目录留在已忽略的 `.skill-up-workspaces/` 或受限 CI 产物中。仓库只保留脱敏、可复核的结论和必要基线。

- 将单个包复制到空目录，检查本地导入、模板和命令。静态检查无法证明宿主中的实际行为。
- 用正确结果、关键词回显和错误决策对照验证判分。对生成文件核对输入、内容、结构与失败路径。仅在变更需要且已获授权时抽样验证行为。
- [流程映射](../../scripts/tests/fixtures/workflows/workflow-template-coverage.json)和[规则回放](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-22-ev01-final.json)仅覆盖指定离线检查。[历史模型样本](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/2026-12-20-v22-business-batches/luna-max/index.json)与[产物验证](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-quality/artifact-cost-batch1/validation.json)仅适用于记录中的版本和用例，保留失败和未测项。
- [十月试验与复测](https://github.com/naodeng/awesome-qa-skills/tree/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/evidence/skill-quality)仅保留在 Git。五个 Skill 的十个语言包在[快照复核](https://github.com/naodeng/awesome-qa-skills/blob/ef49d0da844cbb2f1f7e20964896e59d4872c1bc/docs/skill-quality-engineering/CURRENT_EVIDENCE_REVIEW.md)时均已变化。三个中文任务的重复采样不能证明当前效果或统计增益。
