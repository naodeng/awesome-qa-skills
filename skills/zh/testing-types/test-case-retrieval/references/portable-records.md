# 跨来源记录与交接

将目录导出映射为候选记录，并保留来源查询及分页边界。

从 JSON、CSV 或人工记录读取字段；按下表映射，保留原始定位。

| Field | 来源含义 |
| --- | --- |
| `case_id` | 来源 ID |
| `location` | 目录路径或记录定位 |
| `expected` | 断言行为 |
| `rank` | 来源提供的排序 |

缺失值写 `UNKNOWN` 并说明影响。来源冲突时保留各自定位，按既有判定规则处理；证据不足时不补造结论。

以下为合成示例，字段顺序仅用于说明映射。

`{"case_id":"TC-A1","location":"catalog/auth/TC-A1","expected":"lock after five failures","rank":2}`

保持 CANDIDATES_ONLY。请测试负责人核对锁定阈值与当前需求，断言与需求一致后关闭。

在现有输出的后续行动或说明中写明优先级、责任人（未知时写 `UNASSIGNED`）、下一步、关闭条件和证据。仅提出建议，不执行变更。
