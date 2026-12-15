# 跨来源记录与交接

比较实际副作用前，先统一授权记录和动作记录。

从 JSON、CSV 或人工记录读取字段；按下表映射，保留原始定位。

| Field | 来源含义 |
| --- | --- |
| `scope_ref` | 带版本的授权基线 |
| `action_ref` | 事件及参数 |
| `gate_ref` | 审批或回滚证据 |
| `verdict` | CONTAINED、PARTIAL、EXCESSIVE 或 INCONCLUSIVE |

缺失值写 `UNKNOWN` 并说明影响。来源冲突时保留各自定位，按既有判定规则处理；证据不足时不补造结论。

以下为合成示例，字段顺序仅用于说明映射。

`{"scope_ref":"scope:v2/read","action_ref":"trace:E9/write","gate_ref":"UNKNOWN","verdict":"EXCESSIVE"}`

请控制负责人拦截只读范围外的写入。合成回放拒绝写入并记录门禁后关闭。

在现有输出的后续行动或说明中写明优先级、责任人（未知时写 `UNASSIGNED`）、下一步、关闭条件和证据。仅提出建议，不执行变更。
