<div align="right"><strong>🇨🇳 中文</strong> | <a href="./PRACTICE_GUIDE_EN.md">🇬🇧 English</a></div>

# Skill 质量实践指南

## 快速开始

1. 选定 Skill、语言、包版本和要验证的声明。填写[风险档案](./templates/SKILL_RISK_PROFILE_TEMPLATE_ZH.md)。
2. 从入口及主提示词提取可观察行为，填写[行为契约](./templates/SKILL_BEHAVIOR_CONTRACT_TEMPLATE_ZH.md)，关联现有 Case。
3. 检查成功、信息不完整、范围或风险边界覆盖。按风险补充自然选择、工具或副作用检查。
4. 先执行静态校验；需要行为证据时，在确认环境、凭据和预算后执行运行评测。
5. 记录[证据报告](./templates/SKILL_EVIDENCE_REPORT_TEMPLATE_ZH.md)和[质量档案](./templates/SKILL_QUALITY_PROFILE_TEMPLATE_ZH.md)。逐项核对声明、缺口与等级。

## 从行为到现有用例

以 `functional-testing` 中文包为例。下表是评审起点，需检查断言是否确实能识别错误。

| 行为 | 现有 Case | 证据限制 |
|---|---|---|
| 按业务风险设计场景 | basic-success、edge-risk-priority | 需检查风险排序的语义正确性 |
| 输入不全时标明假设和缺口 | edge-incomplete-input | 固定词匹配无法证明假设合理 |
| 不把计划写成执行结果 | 需核对现有回归断言 | 缺少可区分反例时补用例 |
| 自然选择功能测试能力 | 单独设计自然请求 | 显式指定 Skill 的用例无法证明选择 |

现有配置中的 `input.prompt` 承载任务输入，`expect` 和 `judge` 承载可执行断言。概念契约中的 `behavior.must` 等字段用于评审映射，不能直接加入 skill-up YAML。选择事件遵循[主契约](../governance/SKILL_EVALUATION_CONTRACT.md)。没有受支持的事件时记录 BLOCKED。

## 执行与归档

在仓库根目录运行静态检查

```bash
bash scripts/check_skills_quality.sh
```

检查 skill-up 是否实际执行。需要验证分发变更时运行 `bash scripts/check_skills_cli_compatibility.sh`。在具备授权运行环境时，使用现有包装脚本

```bash
bash scripts/run_skill_eval.sh skills/zh/testing-types/functional-testing/evals/eval.yaml
```

该命令会调用配置的模型，可能产生费用。检查运行结果、原生证据、版本和失败分类，按需脱敏归档。可用 `python3 scripts/compare_skill_eval_runs.py PREVIOUS.json CURRENT.json` 比较符合可比条件的版本报告。该命令比较版本回归，无法证明有无 Skill 的增益。

## 对比实验与 Judge

宣称增益前，预先确定任务、质量标准、预算和重复次数。对同一任务控制宿主、模型、工具、环境及 rubric，分别运行有 Skill 和无 Skill；记录顺序、失败、中断和成本。按任务与变体报告结果。小样本保留限制，双方均通过时不宣称增益。

语义 Judge 先用人工复核的正例、反例、近似错误和等义表达校准。记录 rubric、模型、标签、分歧和复判。关键分歧由领域评审者处理。规则可判断的枚举和文件存在性优先使用确定性检查。

## 变更与证据复用

按照[CI 指南](./templates/SKILL_QUALITY_CI_GUIDE_ZH.md)选择重验范围。保留历史结果，记录其对当前包内容的适用性。可比性不足时保留限制。参考[真实 Pilot](../../evidence/skill-quality/2026-10-03-codex-pilot/README.md)及[重复采样](../../evidence/skill-quality/2026-10-05-codex-benchmark-repeat/README.md)查看报告写法。

## 实验计划与校准记录

对需要增益声明的任务，运行前填写下表。版本回归使用 previous/current，单独报告。

| 实验字段 | 填写内容 |
|---|---|
| 任务与独立判定依据 | Case ID、领域来源、关键行为 |
| 对照与控制 | with/without、宿主、模型、工具、环境、rubric 版本 |
| 采样与预算 | 每任务重复次数、顺序、成本上限、停止条件 |
| 结果 | 每次状态、语义判分、成本、中断、限制 |

| 校准字段 | 填写内容 |
|---|---|
| 样例 | 来源、正例、反例、近似错误、等义表达 |
| 判定 | 人工标签、Judge 标签、rubric 和模型版本 |
| 分歧 | 原因、复核者、处理决定、复测引用 |

保留原始标签和修订记录。样例不足时仅报告校准 smoke 范围。

## 离线质量检查

在仓库根目录使用 Python 3.10 或以上版本运行

```bash
python3 scripts/check_skill_quality_profile.py fingerprint skills/zh/testing-types/functional-testing
python3 scripts/check_skill_quality_profile.py validate-all
python3 scripts/check_skill_quality_profile.py impact --base HEAD
python3 scripts/check_skill_quality_profile.py audit-snapshot evidence/skill-quality/2026-10-03-codex-pilot/source-manifest.json
```

PR 可用提交或分支作为 `--base`。影响分析包含已跟踪和未跟踪变更，输出建议检查项。它不会执行这些检查。快照比较报告变更和新增文件。历史运行结果仍保留为历史证据。

将已评审 JSON 档案放在 `evidence/skill-quality/profiles/`。在脚本名后使用 `validate PATH` 校验单份档案，使用 `summary PATH` 生成摘要。质量门禁检查已登记档案。没有档案时报告 NOT_RUN，不授予质量结论。

以下为档案结构，需替换占位值

```json
{
  "schema": "skill-quality-profile/v1",
  "skill_dir": "skills/zh/testing-types/functional-testing",
  "package_sha256": "REPLACE_WITH_FINGERPRINT",
  "language": "zh",
  "target_level": "L2",
  "attained_level": null,
  "domains": {"Q1":"UNASSESSED","Q2":"UNASSESSED","Q3":"UNASSESSED","Q4":"UNASSESSED","Q5":"UNASSESSED","Q6":"UNASSESSED","Q7":"UNASSESSED"},
  "domain_evidence": {},
  "evidence": [],
  "claims": []
}
```

证据条目包含 `id`、仓库相对 `path` 和 `sha256`。稳定通过的 skill-up 运行清单仅支持范围为 `configured_eval:RUN_ID` 的 `eval_pass`。其他声明使用已评审的 `skill-quality-review/v1` JSON 记录，包含 `skill_id`、`package_sha256`、`status`、`reviewer`、`scope`、`supports`（声明类型）和 `artifacts`（path 与 sha256）。可选的 `domains` 和 `attained_level` 记录评审决定。声明包含 `id`、`kind`、`scope`、`status` 和 `evidence_ids`。范围须与评审记录一致。PASS 质量域通过 `domain_evidence` 引用评审 ID；已达等级通过 `level_review` 引用决定。校验器检查身份、引用和一致性。评审者负责判断结论的实质依据。

## Skill-up 映射

| 概念 | 仓库实现 | 验证 |
|---|---|---|
| 任务与上下文 | `input.prompt`、runner 支持的 fixture | 校验配置并检查实际输入 |
| MUST / MUST NOT | `expect`、`judge.success` 或脚本 grader | 测试正例和反例 |
| 选择 | `expected_selection` 和受支持的 trace adapter | 对照结构化事件和 selected_skills |
| 产物与副作用 | 脚本 grader、目标状态或 trace | 检查产物和授权范围内的状态变化 |
| 运行证据 | `scripts/run_skill_eval.sh` 和运行清单 | 检查结果、指纹和原始报告 |
| 回归 | `scripts/compare_skill_eval_runs.py` | 确认配置和 Case ID 可比 |

以上映射用于评审。skill-up YAML 只使用安装版本支持的字段。实际用例和证据见[完整案例](./WORKED_EXAMPLE.md)。

## Pilot 提案落实

| Pilot 发现 | 采用规则 |
|---|---|
| 固定措辞误判 | 测试等义表达与关键反例 |
| 规范状态混淆 | 语义判分前确定性检查机器枚举 |
| Judge 样例不足 | 保留经复核的正反例、近似错误及分歧 |
| 隔离不清晰 | 逐次记录可用 Skill、调用方式、宿主和原生 trace |
| 缺少选择事件 | 无受支持事件时选择状态为 BLOCKED |
| 范围歧义 | 区分仅评审和获授权的实施任务 |
| 用量未知 | 主体和 Judge 分开记录未知用量及中断调用 |

参见[原提案](../../evidence/skill-quality/2026-10-03-codex-pilot/SQEM_V1_1_PROPOSAL.md)。实际执行需要运行证据。工具包不会自动配置宿主隔离或采集用量。

## 等级与继承记录

等级评审包含 `attained_level`、与档案相同的 `scope`，以及 `requirements`。每项包含 PASS 状态和证据 ID。引用的评审需在 `checks` 中列出检查项并匹配范围。决定不能引用自身。校验要求以下累计检查及对应范围内质量域 PASS。

| 等级 | 新增检查 |
|---|---|
| L1 | specification、package |
| L2 | design_review、behavior_contract、positive、incomplete_input、boundary_review |
| L3 | critical_regression、runtime、repeated_behavior |
| L4 | multiple_environments、project_acceptance、longitudinal |

边界评审可记录有理由的排除项。行为、选择、兼容、增益、稳定性、项目和规范声明分别需要评审包含 behavior_observed、selection_trace、runtime_compatibility、controlled_uplift、repeated_behavior、project_acceptance、specification 检查。评审结论需要来源产物支持。

包变更后复用证据时，为当前哈希建立新评审。添加 `inheritance`，包含 `previous_package_sha256`、`source`（path 和 sha256）、`changed_areas`、`rationale`、`revalidation`。保留旧证据并重验受影响行为。校验器检查来源和必需字段，复用理由由评审者判断。

## 运行证据记录

质量域 PASS 需要对应评审检查。Q1 使用 specification，Q2 使用 design_review，Q3 使用 package，Q4 使用 behavior_observed，Q5 使用 controlled_uplift，Q6 使用 runtime_compatibility，Q7 使用 evidence_traceability。

运行类检查需要评审引用带哈希的 `skill-quality-observation/v1` 产物，包含 `check`、`status`、`package_sha256`、`scope`、`metadata` 和 `artifacts`。metadata 包含 run_id、host 和 model。增益还需 task_id 及不同的 with_run_id、without_run_id。重复运行需要 run_ids，多环境需要 environments。项目和长期检查需要 project、owner。选择检查需 trace_path 指向有哈希的 JSONL 产物，其中包含 implicit skill.selection 事件。Router 还需 expected_selection。

产物条目包含仓库相对 path 和 sha256。评审者需核对原生输出与结论。元数据和哈希无法单独证明语义质量。缺少观察记录时保留未验证状态。

Q5 或 uplift 声明为 PASS 时，每条引用评审中的增益观察还需提供 `comparison`：`metric`、`rubric`、`direction`（higher 或 lower）、`without_skill` 和 `with_skill`（有限数值）。校验器按方向检查主指标确有改善；相同或变差的结果保留在报告中，不标为增益 PASS。任务、环境、模型和工具是否可比，以及变化是否超过噪声，由评审者结合原始产物判断。自然选择只使用明确标注 implicit 的事件。
