<div align="right"><strong>🇨🇳 中文</strong> | <a href="./RISK_BASED_EVALUATION_EN.md">🇬🇧 English</a></div>

# 风险驱动评测

先评估七个维度，再将风险转成检查、理由、责任人和预算。未知风险需复核，不能默认为低风险。

| 风险信号 | 必需或优先增加的检查 |
|---|---|
| 推理复杂度高 | 多步骤、信息缺失、冲突输入、语义复核 |
| 触发歧义高 | 自然正负请求、相邻 Skill 对比、Selection Trace |
| 副作用高 | 权限边界、操作轨迹、产物与状态前后核对 |
| 工具依赖高 | 工具缺失、失败处理、真实 Runtime 与产物检查 |
| 影响高 | 关键行为回归、独立 Oracle、领域复核 |
| 模型敏感性高 | 关键行为重复运行、代表性模型采样 |
| 失败难检测 | 独立判定依据、反例和人工复核 |

组合规则包括高影响与高副作用时验证授权和状态恢复，高触发歧义时做相邻能力对比，高复杂度且模型敏感时安排重复运行与模型采样。每次风险评估都记录 Required Eval、选择理由、排除项、责任人和预算。

模板见[风险档案](../templates/SKILL_RISK_PROFILE_TEMPLATE_ZH.md)。维度定义见[评估模型](../SKILL_QUALITY_EVALUATION_MODEL.md#7-risk-profile)。
