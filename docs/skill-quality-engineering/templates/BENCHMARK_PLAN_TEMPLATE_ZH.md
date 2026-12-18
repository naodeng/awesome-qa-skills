<div align="right"><strong>🇨🇳 中文</strong> | <a href="./BENCHMARK_PLAN_TEMPLATE.md">🇬🇧 English</a></div>

# Benchmark 实验计划

- Skill / 包哈希 / 声明范围
- 对比类型及独立判定依据
- Case ID / 任务来源 / 关键行为
- 宿主 / 模型 / 工具 / 环境 / rubric 版本
- 变体 / 顺序 / 重复次数 / 预算 / 停止条件

| Case | 变体 | Run ID | 质量结果 | 成本 | 中断与限制 |
|---|---|---|---|---|---|

- 结论与不支持的声明

## 增益声明记录

在每条 `controlled_uplift` 观察中记录 `metadata.task_id`、`with_run_id`、`without_run_id` 以及带哈希的原始产物。Q5 或 uplift PASS 还需 `comparison`，例如：

```json
{
  "metric": "critical_behavior_coverage",
  "rubric": "rubric-v1",
  "direction": "higher",
  "without_skill": 0.5,
  "with_skill": 0.8
}
```

以上为示意数值。记录成本、波动、未完成运行及其他指标的退化，说明主指标与最小有意义变化如何预先确定。
