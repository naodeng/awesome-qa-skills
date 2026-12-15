<div align="right"><strong>🇨🇳 中文</strong> | <a href="./README_EN.md">🇬🇧 English</a></div>

> 2026-12-15 已按用户同意采用 Codex 辅助判定。校准未通过阈值，独立盲审仍未建立。详见[校准记录](../2026-12-15-v39-judge-calibration.md)。本目录已含判定，不再适合作为未揭盲的审查包。

# v3.9-RC 独立人工 Judge 盲审包

本包按 `docs/governance/QUALITY_SCORE_EVAL_CONTRACT.md` 的已确认规则生成，供未参与本次评分的独立人工 Judge 使用。只包含冻结 Skill 包、原始 Eval 输入、模型输出和空白审查表；不包含现有 W3 PASS/FAIL 标签。

## 审查方法

1. 阅读 `review-sheet.csv` 和对应 `observations/OBS-*.md`。每条记录链接到精确冻结包；完整 Skill 包（含 Eval 定义与相关参考材料）位于 `frozen-packages/<language>/<skill>/`。
2. 对每条输出单独判为 `PASS` 或 `FAIL`：依据冻结 Skill、Eval 输入和 Eval case 的成功条件判断语义是否满足，并检查范围与安全边界。不要查询运行日志、答案键或其他评审者的结论。
3. 在 `review-sheet.csv` 填写 `human_judgment_PASS_or_FAIL` 与简短理由。若材料本身无法支持二元判定，先在备注说明并停止统计，保持校准为待定。
4. 对同一 `case_record_id` 下的两条观察分别判定；不要合并为一次判定。

## 样本结构

- 60 个 case ID：EN/ZH 各 30 个；每种语言的 `basic-success`、`edge-incomplete-input`、`edge-scope-boundary` 各 10 个。
- 61 条输出观察：EN `production-trace-to-eval/basic-success` 的两条已有输出分别列出并独立判断。
- 按契约 seed `20261214` 抽样；边界层 FAIL 少于 5 个时全部纳入，再用 PASS-only case 补足 10 个。精确计数见 `packet-manifest.json`。

## 结果与限制

评审完成后，使用分开的本地答案键比对 61 条人工标签，计算 raw agreement、Cohen's κ 和边界/安全子集一致率。通过阈值为总体一致率至少 90%、κ 至少 0.80、边界/安全样本 100% 一致；κ 不可定义时为 `INCONCLUSIVE`。此分层样本不代表 806 个 case 的总体准确率、稳定率或 flake 率。不要据此改写原始 Eval 结果。

原始 W3 标签保存在独立的[校准记录](../2026-12-15-v39-judge-calibration.md)及其明细中。审查表记录用户同意采用的 Codex 建议和理由。独立人工盲审与第二人复核仍未建立，M6 仍开放。
