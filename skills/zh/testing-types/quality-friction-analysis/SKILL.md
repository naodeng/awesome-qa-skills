---
name: quality-friction-analysis
description: Use this skill when analyzing friction across software delivery, distinguishing waste from useful quality controls, or investigating AI verification overhead; triggers include 质量工程阻力、交付阻力、quality friction, delivery friction, constructive friction.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.5"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "zh-CN"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# 质量工程阻力分析

## 何时使用

- 交付慢、测试积压、重复返工，原因不明确。
- 需要评估质量门禁、评审、AI 验证成本是否合理。
- 不用于单纯生成测试用例或替代发布授权。

## 执行流程

1. 读取 `prompts/quality-friction-analysis.md` 并遵循其完整规则。
2. 根据用户描述或实际材料明确范围、时间窗口、证据与缺口；没有数据也可给初步分析。
3. 扫描需求、流程、人员与文化、资源、技术与架构、工具链、环境、AI 八维阻力，仅深入相关项。
4. 区分不必要、建设性、混合、受约束和未知阻力；分离事实与根因假设。
5. 给出优先改进项、责任角色、质量约束与验证方式，默认 Markdown。

## 核心约束

- 不编造数据、根因、执行结果；不把等待直接等同于浪费或人工工时。
- 不因耗时取消必要安全、合规及质量控制；高风险调整由责任人授权。
- 不因 AI 生成更快就认定真实提效；检查质量等价与下游负担。
- 默认只读，不自动调用、安装其他 Skills，不自动修改项目。

## 按需加载

- 需要标准化交付时读 `output-formats.md`；简单问题直接回答。
- 评测时读 `evals/eval.yaml` 和相应用例；正常分析无需加载评测。

## 交付前自检

- [ ] 事实、假设、未知和证据来源分开。
- [ ] 优先事项具有责任角色、验证指标与完成条件。
- [ ] 保护必要控制，检查阻力转移，不宣称未执行的验证成功。

## 常见误区

- QA 忙不代表 QA 是瓶颈；八维清单不代表成熟度评分；不以人员排名代替系统分析。
