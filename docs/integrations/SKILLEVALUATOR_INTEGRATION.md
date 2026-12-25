<div align="right"><strong>🇨🇳 中文</strong> | <a href="./SKILLEVALUATOR_INTEGRATION_EN.md">🇬🇧 English</a></div>

# NVIDIA SkillEvaluator 接入与评分迁移

维护入口：仓库治理维护者。新静态质量评分统一采用 [NVIDIA SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator/tree/v1.5.0) 的 `quality-check`，固定版本 **1.5.0**，使用上游默认规则，不维护第二套自定义分数或权重。项目脚本只选择包、调用原生 CLI、核对证据和汇总结果。

## 分工与替换范围

| 工作 | 当前策略 |
| --- | --- |
| Skill 包静态质量打分 | 使用 SkillEvaluator 的原生总分、四维分数、等级和 findings；停止为新任务维护旧九维手工打分 |
| 旧九维分数、Registry 与报告 | 保留历史记录，不与新分数换算、比较增减或混合排名；旧字段不作为新任务静态评分门禁 |
| 双语、独立安装、版本和仓库结构约定 | 保留项目确定性校验；这些规则是项目契约，不另行折算为分数 |
| 实际输出是否正确、产物内容、范围/安全边界、宿主路由 | 保留 skill-up、可执行 grader 和必要的语义 Judge |
| Judge 分歧、人工校准、历史失败、业务验收及发布决定 | 保留对应任务及独立证据，静态分不能完成这些工作 |

上游静态四维为 Correctness（35%）、Discoverability（25%）、Reliability（25%）、Efficiency（15%）。它通过结构、文本与代码规则评分；维度名不代表实际运行正确性或可靠性已验证。规则支持中文关键词，但标题、术语和组织方式仍可能影响结果。检查具体 finding，不为追分堆砌标题或修改业务规则。

本次没有修改 Skill 包或迁移 Skill-local `eval.yaml` / `cases/`。没有启用完整 Tier 1 安全扫描、Tier 2 语义去重或 Tier 3 Agent 运行；上游能力存在不等于本项目已完成验证。升级版本、默认规则或阈值后，应建立新基线再比较。

## 本地运行

使用 Python 3.12–3.14 和隔离环境；评测器是可选的仓库开发依赖，不随 Skill 安装。无需模型 API key、GPU 或 Docker。

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-skillevaluator.txt

# 中英文同名 Skill 分开检查，保留完整路径。
python scripts/run_skillevaluator.py \
  --skill skills/en/testing-types/functional-testing \
  --skill skills/zh/testing-types/functional-testing

# 已提交变更：BASE...HEAD；不包含未提交文件，也不自动扩展到对应语言。
python scripts/run_skillevaluator.py --base origin/develop

# 全量默认阈值 70；仅代表静态质量阈值。
python scripts/run_skillevaluator.py --all

# 可调整并行度；默认 4，最多 8。
python scripts/run_skillevaluator.py --all --workers 4
```

默认输出到新的临时目录，也可用 `--output-dir <新的目录>` 指定。拒绝复用非空目录和写入 `skills/`，防止旧报告被误认为本次结果或污染独立包。选择器只扫描正式 `skills/{en,zh}/{category}/{name}/SKILL.md`，忽略历史冻结副本。完全删除的包不执行；仍有包的任意内部文件变更会选中该包。评测入口、依赖或 Workflow 修改触发全量检查。

## 产物和状态

- `summary.json` / `summary.md`：执行时间、选择范围、版本、阈值、状态、包内容 SHA-256 与报告路径。
- `skills/{lang}/{category}/{name}/skillevaluator-quality.{json,md}`：原生维度、总分、等级、findings、规则来源和 publication evidence；保持原样。
- 各包 `runner.log`：原生 CLI 日志；所有包均尝试执行，单包失败不会隐藏其余结果。

默认最多并行检查 4 个包，`--workers` 可设为 1–8。每个包有独立报告目录和日志；摘要按稳定的包路径排序，控制台按完成顺序打印进度。并行度提高会增加 CPU 和磁盘占用。

`PASS` / `FAIL` 仅描述该次静态检查。超时、版本不匹配、报告缺失或 CLI 与报告矛盾为 `BLOCKED`；未选中包为 `SKIPPED`。返回码依次为 0（PASS/SKIPPED）、1（FAIL）、2（BLOCKED）。`--advisory` 仅让分数 FAIL 返回 0，报告仍保留 FAIL；BLOCKED 仍返回 2。安全、Tier 2、Tier 3 保持 `NOT_RUN`，发布证据保持 `INCOMPLETE`。

分别展示 EN/ZH 原始分数；缺少一种语言或当前包报告时不推算 canonical 总分。当前汇总不生成新的 canonical 排名，也不把上游 A–F 等级换成旧的 Stable/Beta 等级。

## CI 和后续任务

`.github/workflows/skillevaluator.yml` 在 PR 检查变更包，在 main/develop 的相关 push 和手动触发时检查全量双语目录，发布 Actions 摘要与保留 14 天的报告 artifact。使用只读权限，不调用模型、不发布站点或 PR 评论。初期使用 advisory 收集基线；分数失败可见，运行和证据失败仍阻断。提高为严格门禁前先复核全库结果和误报。

R03 改为上游静态评分基线与变更报告复核，取消重复九维赋分；E06 保留当前包执行证据盘点；R02、R05、E03/E04、EV-03 等语义、失败归因及业务产物任务继续按原验收执行。静态接入本身不将这些任务标记完成。旧 Registry `quality_score` 为历史九维记录；新分数以本次原生报告为事实源，不覆盖旧字段。未来若迁移 Registry 展示，必须单独更新消费方，不能将新四维数据塞入旧九维 schema。

参考：[评分契约](../governance/QUALITY_SCORE_EVAL_CONTRACT.md)、[评测契约](../governance/SKILL_EVALUATION_CONTRACT.md)、[上游评分实现](https://github.com/NVIDIA/SkillEvaluator/blob/v1.5.0/src/skillevaluator/validators/quality_score.py)、[上游默认规则](https://github.com/NVIDIA/SkillEvaluator/blob/v1.5.0/src/skillevaluator/config/quality-default.yaml)。
