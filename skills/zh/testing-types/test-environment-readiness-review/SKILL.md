---
name: test-environment-readiness-review
description: Use this skill when a test environment must be reviewed for configuration, version, data, access, monitoring, and reset readiness before a test run; triggers include 测试环境就绪评审, 环境就绪检查, test environment readiness review, and environment readiness.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.3"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 测试环境就绪评审（中文版）

## 何时使用

- 在测试执行、回归、性能压测或发布验证前，需要判断目标环境是否具备执行条件。
- 环境涉及配置、版本、数据、访问、监控和重置多个维度，需要逐项给出证据与阻塞项。
- 需要区分“环境能启动”与“环境能支撑本次测试并产生可信结果”。
- 环境变更、迁移、权限调整、数据刷新或依赖升级后，需要重新确认就绪状态。

## 输出格式选项

- 默认 Markdown + `TER-##` 就绪评审合同；表格或 JSON 保留相同字段与判定。
- 判定枚举：`READY`、`PARTIAL`、`NOT_READY`、`INCONCLUSIVE`。
- 阻塞等级：`BLOCKED`（不可执行）、`DEGRADED`（可执行但影响结论）、`NONE`。

## 如何使用

1. 阅读并遵循 `prompts/test-environment-readiness-review.md`。
2. 固定被测系统、测试类型、目标环境、时间窗、允许动作和成功标准。
3. 按配置、版本、数据、访问、监控、重置六个维度收集证据并给出逐项判定。
4. 汇总阻塞项、降级项、未验证项和责任人，给出 `TER-##` 判定与最小修复建议；每次回答都必须包含具体编号（如 `TER-01`），即使结论为 `INCONCLUSIVE` 也不能省略。
5. 只评审就绪状态，不修改环境、不执行测试、不批准发布。

## 参考文件

- 每次执行必须读取 `prompts/test-environment-readiness-review.md`。
- 需要评测时读取 `evals/eval.yaml` 和 `evals/cases/`。
- 只有目录实际存在且任务需要时，才读取 `references/`、`examples/` 或 `scripts/`，不要假设不存在的资产。

## 领域执行要点

1. **配置可核对：** 环境变量、功能开关、服务端点、超时、重试和资源配额都要有期望值与实测值；只写“已配置”不构成证据。
2. **版本可追踪：** 应用构建号、数据库 schema 版本、依赖版本、配置哈希和数据快照版本必须可定位；测试环境与目标版本不一致要显式标出。
3. **数据就绪：** 种子数据、fixture、账号、数据量级、隔离方式和脱敏状态要匹配测试场景；生产数据不得未经授权进入测试环境。
4. **访问就绪：** 身份、角色、权限、令牌引用、网络连通、证书和回调地址要可验证；凭据只引用位置，不输出明文。
5. **监控可观测：** 日志、指标、链路追踪、错误采集、告警路由和关联 ID 要能覆盖本次测试；没有观测手段就无法判定失败归属。
6. **重置可恢复：** 清理脚本、快照恢复、幂等重跑和并发隔离要经过核对；不能重置的环境会污染后续结果。
7. **证据与阻塞：** 关键依赖不可达、权限缺失、数据未脱敏或无法重置都属于阻塞或降级，不能因其他维度通过而判 `READY`。

## 核心约束

- 只做静态就绪评审，不连接、不修改、不部署环境，不执行测试或压测。
- 不编造探针结果、版本号、权限、数据状态、监控截图或重置能力。
- 缺少必需证据且没有已确认失败时判 `INCONCLUSIVE`；只有已确认关键依赖失败或必需条件不满足时才判 `NOT_READY`，不得按“通常可用”推断就绪。
- 每次评审，包括对信息不足输入的简短回答，都必须至少输出一个具体 `TER-##` 编号及对应发现。
- 输出中不出现真实密钥、令牌、cookie、连接串或个人数据；只引用凭据位置与脱敏证据。
- 判定不等于执行授权、发布批准或生产变更许可。

## 交付前自检

- [ ] 被测系统、测试类型、目标环境、时间窗和成功标准已固定。
- [ ] 配置、版本、数据、访问、监控、重置六个维度均有期望、证据和判定。
- [ ] 阻塞项、降级项、未验证项、责任人和最小修复建议已列出。
- [ ] 判定与证据一致，关键依赖失败已映射为 `NOT_READY` 或 `BLOCKED`。
- [ ] 没有把就绪评审写成环境变更、测试执行或发布批准。

## 常见误区

- 只确认服务进程存在，就判定环境可用。
- 用测试环境版本代替目标版本，忽略构建号或 schema 差异。
- 只看正向账号可用，不检查越权、过期令牌和回调地址。
- 有监控面板但没有告警路由或关联 ID，仍标记监控就绪。
- 忽略数据重置，导致上一轮数据污染下一轮结论。

## 最佳实践

- 用“维度 → 期望 → 证据 → 判定 → 阻塞 → 责任人”矩阵驱动评审。
- 在执行前冻结环境快照，并记录采集时间和执行身份。
- 对关键依赖设置可重复探针，把探针输出作为证据而不是口头确认。
- 将就绪评审与测试结果评审、发布审批分开记录。

## 按需加载与环境适配

- 每次执行时阅读主流程 [prompts/test-environment-readiness-review.md](prompts/test-environment-readiness-review.md)，遵循其中的范围和输出约定。
- 根据项目提供的工具、Host 和版本适配命令；先核实可用性与权限，不假定插件、凭证或运行环境已就绪。
