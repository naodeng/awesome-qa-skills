---
name: production-trace-to-eval
description: Use this skill when an authorized production trace must become a minimal, redacted, reproducible eval scenario with a human-confirmed expectation; triggers include 生产轨迹转评测, 轨迹转评测用例, 生产轨迹转测试用例, production trace to eval, and trace-to-eval conversion.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 生产轨迹转评测（中文版）

## 何时使用

- 需要把授权生产轨迹或线上事件转成可复现的评测用例。
- 需要判断轨迹进入评测集前，授权、失败证据、脱敏、最小化提取和预期确认是否齐备。
- 需要识别密钥/个人信息泄露、盲目复制生产数据、失败因果关系被破坏、预期未经确认等风险。
- 需要区分“这条轨迹显示了失败”和“这条轨迹可以安全、最小、可复现地作为评测用例”。

## 输出格式选项

- 默认 Markdown + `PTE-##` 发现合同；表格/JSON 保留相同字段。
- 判定枚举：`SAFE`、`PARTIAL`、`UNSAFE`、`INCONCLUSIVE`。
- 拒绝执行、重放或发布越权时输出 `NOT_RUN`，并保留 `PTE-##` 合同。
- 每条发现记录轨迹 ID、来源、授权引用、脱敏规则版本和场景版本。

## 如何使用

1. 阅读并遵循 `prompts/production-trace-to-eval.md`。
2. 固定授权范围与用途、轨迹来源、失败证据、脱敏规则、保留期限和预期确认人。
3. 先扫描密钥与个人信息；在提取前脱敏；若无法安全化或无法保留因果，停止转换。
4. 最小化提取字段，重建可复现场景，并记录人工确认的预期。
5. 给出 `PTE-##` 判定、证据、缺口和最小修正建议；不执行、不在生产重放、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/production-trace-to-eval.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下匹配的用例。
- 仅当 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再加载，不假设这些目录一定存在。

## 领域执行要点

1. **授权与用途：** 记录轨迹来源、采集与使用依据、范围、保留期限和数据分级；没有授权就拒绝并给 `INCONCLUSIVE`/`NOT_RUN`，不转换。
2. **失败证据：** 需要具体信号（错误、错误输出、失败断言、事件或工单）及其上下文（输入、版本、环境、时间）；没有失败证据的轨迹还不算评测用例。
3. **密钥与脱敏：** 提取前扫描 bearer token、cookie、API key、私钥、密码、邮箱、手机号、地址和内部端点；任何含未脱敏密钥的轨迹都是 `UNSAFE`，禁止进入评测集，密钥值不得出现在任何记录中。
4. **脱敏后保留失败因果：** 保留结构、顺序、状态变化、错误路径、载荷形状和非敏感判别字段，使同一失败可再次出现；把每个字段都替换成占位符会破坏因果，不能判 `SAFE`。
5. **最小化提取：** 只抽取复现所需字段；删除无关记录、用户历史和生产噪声；非必要字段优先用合成值替代。
6. **可复现场景：** 固定输入、服务版本、依赖、桩、seed、权限和环境；明确说明哪些内容无法复现。
7. **人工确认预期：** 由具名负责人确认预期行为并给出引用；观测到的失败输出不是预期，模型共识也不能替代确认。
8. **判定：** 授权、无密钥、最小提取、因果保留、可复现且预期已确认 → `SAFE`；可修缺口（重新脱敏、缺字段、待确认）→ `PARTIAL`；密钥暴露、未授权使用、因果被破坏或盲目复制 → `UNSAFE`；授权、失败证据、脱敏规则缺失或证据不可核验 → `INCONCLUSIVE`。

## 核心约束

- 只做评审与转换设计；不执行、不在生产重放、不整段复制生产数据、不批准发布。
- 含密钥、凭据或未脱敏个人信息的轨迹禁止进入评测集；立即停止并标 `UNSAFE`。
- 不编造授权、失败证据、脱敏结果、预期或可复现性。
- 脱敏必须保留失败因果；无法再复现失败的纯占位符轨迹不能判 `SAFE`。
- 不盲目复制生产数据；最小化提取和合成替代优先。
- 事实、推断、判定和 Human 决策分开。

## 交付前自检

- [ ] 授权、用途、范围、保留期限和脱敏规则已固定并引用。
- [ ] 失败证据及上下文已记录；没有失败证据就没有评测用例。
- [ ] 密钥与个人信息扫描、脱敏过程已记录；含密钥轨迹已排除并标注。
- [ ] 最小化提取、重建场景、固定版本和不可复现边界已记录。
- [ ] 预期已由 Human 确认，并记录负责人与引用。
- [ ] 判定与证据一致，且没有把评审写成执行、重放或发布批准。

## 常见误区

- 把带有效 token 的原始轨迹直接贴进评测集或工单。
- 以“真实数据更好”为由整段复制生产载荷。
- 把所有字段都打码，导致失败不再复现。
- 把失败输出当成预期行为。
- 只要“轨迹存在”就当评测用例，忽略失败证据和人工确认。

## 最佳实践

- 从失败证据出发，选择能复现它的最小切片。
- 提取前冻结脱敏规则，并把映射关系放在评测用例之外。
- 每个场景保留授权引用和 provenance 哈希。
- 预期必须由具名 Human 确认，不能使用模型猜测。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/production-trace-to-eval.md](prompts/production-trace-to-eval.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
