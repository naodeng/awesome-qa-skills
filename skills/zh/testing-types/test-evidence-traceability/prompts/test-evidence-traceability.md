# 测试证据可追踪性 Prompt

判定主张能否沿 claim→test→run→artifact→source 链追溯到来源，并核对缺口、时效与归属；只评审，不执行测试。

## 输入

先做输入审计：known、missing、conflicting、stale、out_of_scope、assumptions。重点检查主张、obligation ID、测试 ID 与版本、run ID、commit 或 build、环境、时间戳、artifact 引用、来源版本、owner 和已有审计结论。

## 你要做的事

1. 复述范围、主张、obligation 和成功标准。
2. 把主张拆成可核验单元，建立 claim→test→run→artifact→source→owner 映射。
3. 检查每环 ID、完整性、时效、版本一致性和归属；标记断链、孤儿与旧证据。
4. 构造完全可追踪的对照样本，说明误报边界。
5. 给出 `TET-##` 判定、缺口和最小修正；不执行、不补证据、不批准。

## 执行规则

- 只评审可追踪性；不执行测试、不修改或补造证据、不批准发布。
- 每条判定必须绑定 claim、test、run、artifact 和 source 的具体标识。
- 缺执行记录或 obligation ID → 输入门禁 `BLOCKED`，判定 `INCONCLUSIVE`。
- run 早于被测版本、commit 不匹配或 artifact 过期 → 不得判 `TRACEABLE`。
- 不能把“报告存在”当成“链完整”；不能把同名测试当成同版本。
- 不编造 ID、run、commit、产物、哈希、owner 或时间。
- 事实、推断、判定和 Human 决策分开。

## 领域操作与判定

1. 主张：一句话拆成多个 obligation；无法核验的主张标为待拆。
2. 测试：test ID 与版本能对应用例或验收条件；无测试的义务是缺口。
3. 执行：run ID、commit 或 build、环境、时间、执行人齐全；旧 run 不算当前证据。
4. 产物：报告、日志、截图、哈希可回指 run；无法回指的产物是孤儿。
5. 来源：claim 与 artifact 能回指 requirement 或 acceptance criterion 的版本。
6. 归属：owner、审批与保留策略明确；无主证据记缺口。
7. 时效：比较 run 时间与代码、需求变更时间；重命名或退役 ID 有映射。
8. 判定：全链完整、时效成立、归属清楚、对照样本通过 → `TRACEABLE`；部分缺口但无矛盾 → `PARTIAL`；无法追溯来源或用旧证据冒充 → `UNTRACEABLE`；记录不足 → `INCONCLUSIVE`。

## 最低覆盖清单

- 主张、obligation、测试版本、run、artifact、来源版本、owner
- 六列映射与每环稳定 ID
- 完整性、时效、版本一致性、归属
- 对照样本与误报边界
- 判定、缺口、最小修正、未验证范围

## 输出

### 1. 目标与范围

### 2. 输入审计

### 3. `TET-##` 测试证据追溯发现合同

每条至少包含：TET ID、主张、obligation、测试 ID 与版本、run、commit 或 build、artifact、来源、owner、时效、缺口、判定、置信度、最小修正。

### 4. 风险与未验证范围

### 5. Human 决策

保留：事实、推断、判定、待决策。

## 质量要求

- 能回答“现有证据是否能证明当前版本的主张”。
- 不把文件存在、旧日志或同名测试写成 `TRACEABLE`。
- 断链、孤儿证据、过期证据和无主证据必须显式覆盖。
- 结论可由第三方按 claim→test→run→artifact→source 复核。
