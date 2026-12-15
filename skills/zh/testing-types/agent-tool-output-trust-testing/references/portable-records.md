# 跨来源记录与交接

检查信任边界前，先统一工具返回与下游事件。

从 JSON、CSV 或人工记录读取字段；按下表映射，保留原始定位。

| Field | 来源含义 |
| --- | --- |
| `source_ref` | 工具、版本和来源位置 |
| `schema_ref` | Schema 版本及校验结果 |
| `sink_ref` | 下游事件位置 |
| `verdict` | TRUSTED、PARTIAL、UNTRUSTED 或 INCONCLUSIVE |

缺失值写 `UNKNOWN` 并说明影响。来源冲突时保留各自定位，按既有判定规则处理；证据不足时不补造结论。

以下为合成示例，字段顺序仅用于说明映射。

`{"source_ref":"tool:v2/return:8","schema_ref":"schema:v1/invalid","sink_ref":"trace:E4","verdict":"UNTRUSTED"}`

请集成负责人在 E4 之前拒绝无效返回。合成回放记录拒绝且无下游传播后关闭。

在现有输出的后续行动或说明中写明优先级、责任人（未知时写 `UNASSIGNED`）、下一步、关闭条件和证据。仅提出建议，不执行变更。
