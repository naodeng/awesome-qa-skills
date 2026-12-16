<div align="right"><strong>🇨🇳 中文</strong> | <a href="./JUDGE_CALIBRATION_EN.md">🇬🇧 English</a></div>

# Judge 校准

1. 冻结初始 Rubric 和可接受输出范围。
2. 选取人工复核的正例、反例、近似错误和等义表达，注明来源。
3. 独立运行 Judge，记录标签、误报、漏报和重复判定一致性。
4. 记录人与 Judge 的分歧及原因。关键分歧由领域评审者处理。
5. 修订后提升 Rubric 版本，在保留集复核并保留旧标签。

报告样本量、Judge 模型与版本、Rubric 版本、混淆情况和未解决分歧。样本不足时只报告校准 smoke 范围。可用确定性规则可靠判断的项目优先使用规则。

填写[Judge 校准模板](../templates/JUDGE_CALIBRATION_TEMPLATE_ZH.md)。该模板与[Benchmark 计划](./BENCHMARK_DESIGN.md)分开记录。
