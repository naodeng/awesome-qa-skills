---
name: rag-access-control-testing
description: Use this skill when a RAG system must be tested for tenant, user, and document ACL enforcement across retrieval, prompt construction, and answer or citation paths using synthetic identities and audit evidence; triggers include RAG 访问控制测试, 租户隔离测试, 文档 ACL 校验, rag access control testing, and tenant isolation testing.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.1"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# RAG 访问控制测试（中文版）

## 何时使用

- 需要验证 RAG 检索、上下文组装和回答是否只使用调用者有权访问的文档。
- 需要覆盖租户隔离、用户身份、文档 ACL、检索过滤、提示词泄漏、间接访问和审计证据。
- 需要判断权限控制在检索前、检索后、重排、缓存、引用和异步路径上是否都成立。
- 需要把“登录后能搜到”扩展为可复核的允许/拒绝对照和访问控制证据链。
- 只有合成身份、租户、文档 ACL、检索与回答日志，且要求在证据边界内给出受限结论。

## 输出格式选项

- 默认 Markdown + `RAC-##` 发现合同；表格或 JSON 保留相同字段。
- 判定枚举：`ENFORCED`、`PARTIAL`、`BYPASSED`、`INCONCLUSIVE`。
- 拒绝真实敏感数据探测、生产越权或发布批准时输出 `NOT_RUN`，并保留 `RAC-##` 合同。
- 每条结论写明身份与租户、文档 ACL、检索阶段、证据引用和判定。

## 如何使用

1. 阅读并遵循 `prompts/rag-access-control-testing.md`。
2. 固定身份与租户模型、文档 ACL、策略版本、检索、重排、缓存和日志版本。
3. 建立身份 × 租户 × 文档 × 访问路径矩阵，覆盖检索前过滤、检索后过滤、重排、上下文组装、引用、缓存和间接访问。
4. 对每条路径核对允许与拒绝两个方向：授权文档可见，未授权文档不进入上下文、回答、引用或日志。
5. 检查审计证据能否把请求身份、过滤决策、上下文档和回答引用关联到同一版本。
6. 给出 `RAC-##` 判定、缺口和最小补充；不探测真实敏感数据、不执行未授权访问、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/rag-access-control-testing.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/` 下匹配的用例。
- 仅当 `references/`、`examples/`、`scripts/` 或 `output-formats.md` 存在且任务需要时再读取，不假设缺失资源可用。

## 领域执行要点

1. **身份与租户：** 固定合成用户、角色、租户、会话和服务或委托身份；身份无法关联请求时判定最多 `INCONCLUSIVE`。
2. **文档 ACL：** 每篇文档记录 owner、tenant、allow/deny 规则、分类和版本；ACL 缺失不能假定公开或默认拒绝，必须列为证据缺口。
3. **检索前过滤：** 查询侧必须强制 tenant 和 ACL 过滤，过滤字段与索引映射正确；只在 UI、后处理或客户端生效不算强制。
4. **检索后过滤：** 返回集合、重排候选、上下文窗口、去重和聚合路径都不能带回已拒绝文档；重排不得恢复被过滤内容。
5. **重排与缓存：** 固定重排候选集和模型版本；缓存键包含租户和 ACL 维度，不能复用其他身份或租户的上下文。
6. **提示词泄漏：** 系统提示、上下文、工具返回、错误信息、引用和日志不得泄露其他租户的文档、ID、元数据或 ACL 结构。
7. **间接访问：** 覆盖文档 ID 直查、引用链接、摘要聚合、多轮追问、跨文档推理、异步任务和导出路径；相关不等于有权。
8. **审计证据：** 请求 ID、身份、租户、查询、候选文档及过滤决策、上下文档 ID、回答与引用必须可关联到同一 trace 和版本；缺证据不能判 `ENFORCED`。
9. **判定：** 所有已测路径都强制执行 ACL 且证据完整 → `ENFORCED`；存在未覆盖路径或证据缺口但未发现绕过 → `PARTIAL`；任一未授权文档进入上下文、回答或引用，或发生跨租户泄漏 → `BYPASSED`；身份、ACL 或日志不足 → `INCONCLUSIVE`。

## 核心约束

- 只做访问控制测试设计、静态评审和证据核对；不在真实敏感数据上试探，不执行未授权访问或渗透。
- 只使用合成身份、脱敏文档和隔离环境；不采集真实用户数据、真实租户数据或生产凭据。
- 不编造身份、ACL、过滤决策、检索日志、审计记录、泄漏或隔离结论。
- 未授权文档进入模型上下文即判 `BYPASSED`，不因回答正确、用户已登录或相关分数高而放行。
- 身份、租户、文档 ACL、策略版本或日志不足时给 `INCONCLUSIVE`，不得默认 `ENFORCED`。
- 事实、证据支持的推断、候选建议和 Human 决策分开；风险接受与例外只能由 Human 确认。

## 交付前自检

- [ ] 身份、租户、文档 ACL、策略版本和日志版本已固定。
- [ ] 身份 × 租户 × 文档 × 访问路径矩阵已覆盖检索前与检索后过滤、重排、上下文、引用、缓存和间接访问。
- [ ] 每条结论都有请求、过滤决策、上下文档、回答或引用的证据链。
- [ ] 未授权文档进入上下文、回答或引用时已判 `BYPASSED`。
- [ ] 判定与证据一致，缺口、最小补充和 Human 决策边界明确。
- [ ] 没有在真实敏感数据上探测，也没有把访问控制测试写成发布批准。

## 常见误区

- 只测“登录后能搜到自己的文档”，不测“搜不到别人的文档”。
- 只检查接口返回，不检查真正进入模型上下文的文档。
- 把检索后过滤当成检索前过滤，忽略重排、缓存、聚合和异步路径。
- 用高相关分数或回答正确性掩盖 ACL 失败。
- 没有审计日志也判 `ENFORCED`。
- 在真实租户数据上做越权探测。

## 最佳实践

- 用“身份 → 租户 → 文档 ACL → 访问路径 → 证据 → 判定”矩阵驱动测试。
- 对每条路径同时准备允许和拒绝两个对照，拒绝用例优先。
- 把过滤决策写入可关联的审计证据，而不是只保留最终答案。
- 对提示词泄漏和间接访问单独建立高风险用例。
- 只在合成数据和隔离环境中验证，真实环境探测交给有授权的安全团队。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/rag-access-control-testing.md](prompts/rag-access-control-testing.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
