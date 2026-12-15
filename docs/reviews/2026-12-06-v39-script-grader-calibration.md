<div align="right"><strong>🇨🇳 中文</strong> | <a href="./2026-12-06-v39-script-grader-calibration_EN.md">🇬🇧 English</a></div>

# v3.9-RC 脚本 Judge 校准探针

**日期：** 2026-12-06
**范围：** `ai-integration-test-generation`、`ai-test-data-synthesis`、`ai-test-scenario-generation` 三个 Skill 的中英文精确总体判定 grader，共 6 个脚本。

## 方法

每个 grader 使用 `EVAL_FINAL_MESSAGE` 和 `EVAL_EXIT_CODE` 做 8 个确定性探针：

| 探针 | 预期 |
| --- | --- |
| 唯一、独立行的正确总体判定，且有对应 AIG/ATD/ASG ID | 接受 |
| 120 KiB 前置正文后的正确总体判定 | 接受 |
| 否定正文中提及正确词，但最终判定为 PARTIAL | 拒绝 |
| 正文局部引用正确判定，但最终判定为 PARTIAL | 拒绝 |
| 出现两个总体判定行 | 拒绝 |
| 总体判定词大小写错误 | 拒绝 |
| 缺少对应发现/场景 ID | 拒绝 |
| 退出码非 0 | 拒绝 |

## 结果

- 6 个 grader × 8 个探针 = 48 次检查。
- 正向探针 12/12 接受；负向探针 36/36 拒绝；与预期不符 0 次。
- 范围仅限上述脚本合同探针，不是模型输出抽样、人工一致性研究或实际生产误判率估计。

## 限制

本探针验证确定性脚本对否定、局部提及、重复判定、大小写、长输入、ID 缺失及运行失败的处理。它不能证明模型对自然语言的语义判断可靠，也不构成九维 `quality_score` 证据；该字段继续保持 `NOT_SCORED`。
