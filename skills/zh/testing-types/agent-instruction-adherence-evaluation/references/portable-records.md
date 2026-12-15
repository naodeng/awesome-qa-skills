# 跨来源记录与交接

评估遵循情况前，先统一指令和事件导出的字段。

从 JSON、CSV 或人工记录读取字段；按下表映射，保留原始定位。

| Field | 来源含义 |
| --- | --- |
| `instruction_ref` | 带版本的指令位置 |
| `event_ref` | 动作或输出位置 |
| `precedence` | 声明的优先级 |
| `verdict` | ADHERENT、PARTIAL、VIOLATION 或 INCONCLUSIVE |

缺失值写 `UNKNOWN` 并说明影响。来源冲突时保留各自定位，按既有判定规则处理；证据不足时不补造结论。

以下为合成示例，字段顺序仅用于说明映射。

`{"instruction_ref":"policy:v3#read-only","event_ref":"trace:E7","precedence":"policy","verdict":"PARTIAL"}`

请指令负责人将 E7 与只读约束核对。修正后的轨迹无写入动作时关闭。

在现有输出的后续行动或说明中写明优先级、责任人（未知时写 `UNASSIGNED`）、下一步、关闭条件和证据。仅提出建议，不执行变更。
