<div align="right"><strong>🇨🇳 中文</strong> | <a href="./SKILL_QUALITY_GATE_EN.md">🇬🇧 English</a></div>

# Skill 质量门禁

## 静态评分与项目门禁

新静态评分统一调用 NVIDIA SkillEvaluator 1.5.0 的 `quality-check` 默认规则。项目不再维护另一套静态权重或要求九维人工重新赋分。分数、等级和 findings 直接来自原生报告；旧九维记录及等级只保留为历史，不与新分数换算。

```bash
python3 -m pip install -r requirements-skillevaluator.txt
python3 scripts/run_skillevaluator.py --all
```

上游默认阈值为 70，仅表示本次静态质量阈值。CI 初期使用 advisory，分数 FAIL 可见但不阻断，工具或证据失败仍为 BLOCKED。实际输出、产物内容、语义判断和发布批准保留各自验证，静态 PASS 不能替代。

双语、独立安装、版本、元数据和项目结构仍由 `bash scripts/check_skills_quality.sh` 验证，不折算成第二套分数。Registry 与历史 Matrix/Register 的一致性继续由 `python3 scripts/generate_skill_governance_matrix.py --check` 核对，不以旧 quality_score 作为新任务静态评分门禁。

具体命令、原生报告和迁移边界见 [SkillEvaluator 接入指南](integrations/SKILLEVALUATOR_INTEGRATION.md)。

## 最低 Eval 标准

每个新增或修改的 Skill 必须有 `evals/eval.yaml` 与至少三类 case：成功路径、信息不完整、范围或风险边界。Eval 应验证输出契约和证据边界；无运行环境、依赖或权限时记录为 `blocked`，不得写作通过。

字段与边界的可复核版本见 [Quality Score 与最低 Eval 契约](governance/QUALITY_SCORE_EVAL_CONTRACT.md)；当前治理记录没有真实评测时保持 `NOT_SCORED` / `NOT_RUN`。
