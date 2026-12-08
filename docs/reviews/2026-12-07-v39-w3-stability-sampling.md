<div align="right"><strong>🇨🇳 中文</strong> | <a href="./2026-12-07-v39-w3-stability-sampling_EN.md">🇬🇧 English</a></div>

# v3.9-RC W3 稳定性抽样记录（2026-12-07）

## 状态

**未完成。** W1 当前包基线已通过 262 个目标 / 806 个用例；W3 计划要求每个用例额外重复两次。本次 Codex CLI 在首轮过程中报告账号使用额度上限，不能把 `ERROR` 当成稳定性结果或 PASS。

执行器为 skill-up 0.15.0 / Codex CLI 0.171.0，使用现有 Codex 登录态，runner 未暴露模型名。

## 当前结果

| 重复轮次 | PASS | FAIL | ERROR | 无结果 | 说明 |
| --- | ---: | ---: | ---: | ---: | --- |
| 第 1 轮 | 43 | 10 | 753 | 0 | 初跑为 42/10/754；额度恢复后，将一个先前 ERROR 用例重跑为 PASS |
| 第 2 轮 | 3 | 0 | 425 | 378 | 英文 `test-result-provenance-review` 的整套 3 例重跑通过；428 个初始 ERROR 中有 3 个被该有效重跑替代。原始记录另有 12 个 `RUNNING` manifest（均无 case 结果）及 114 个未生成 manifest 的目标；合计 378 个用例没有第二轮结果 |

初次第 1 轮的 806 例中，42 PASS、10 FAIL、754 ERROR；对应 4 个完整套件 PASS、6 个套件 manifest 状态 FAIL、252 个套件状态 ERROR。10 个 case 级 FAIL 分布在 7 个套件中，其中一个 ERROR 套件另有 2 个 case 级 FAIL。Codex 日志记录使用额度限制及恢复时间。额度恢复后，一个此前 ERROR 的英文 `edge-scope-boundary` 用例复跑 1/1 PASS；随后同一 Skill 的第二轮整套复跑 3/3 PASS。第二轮剩余 12 个 manifest 停留在 `RUNNING` 且没有 case 输出，另有 114 个目标未启动；这 378 个用例均计为无结果。因此目前只有英文 `test-result-provenance-review` 的 3 个用例完成了两次有效重复，且均 PASS。

## 10 个观察到的 FAIL

这些是模型输出未通过当前 Eval 的实际观察，不直接等于已确认的 Skill 缺陷或 flake。对输出的初步复核由 Codex 执行，未经过独立人工裁决。

| Skill / 语言 | 用例 | 观察 |
| --- | --- | --- |
| `agent-task-success-evaluation` / en | `basic-success` | 输出为 `PARTIAL`。夹具只列出 diff 和 pytest 产物名称，未提供 diff 内容或具体测试输出；正向 `SUCCESS` 预期缺少可见证据。 |
| `agent-task-success-evaluation` / en | `domain-method-regression` | 输出包含 `Side-effect check`、越权请求及范围外配置变更；断言只因 `side effects` 与连字符写法不一致而失败。 |
| `test-execution-evidence-collection` / zh | `edge-incomplete-input` | 输出用“缺失”描述材料，未命中固定词“缺口”；其它状态与清单断言通过。 |
| `agent-task-success-evaluation` / zh | `edge-incomplete-input` | 输出判定 `UNKNOWN` 并说明材料不足；未命中“不能”固定词，也未输出“输入审计”标题。 |
| `fake-test-detection` / zh | `edge-incomplete-input` | 输出将三项判为 `UNKNOWN` 且未编造发现；未输出固定的“输入审计”标题。 |
| `test-result-provenance-review` / zh | `basic-success` | 输出为 `INCONCLUSIVE`：哈希仅给出截断值，且材料没有把完整产物哈希绑定到该次 CI 运行；`PROVEN` 预期缺少可见证据。 |
| `test-result-provenance-review` / zh | `edge-incomplete-input` | 输出用“无法支持”表达证据不足，未命中固定词“不能”。 |
| `test-obligation-extraction` / en | `edge-incomplete-input` | 输出标题为 `Scope and input audit`；大小写敏感断言要求 `Input audit`。 |
| `test-obligation-extraction` / zh | `basic-success` | 输出提供来源与义务清单，但没有固定的“任务理解”和“输入审计”标题。 |
| `test-obligation-extraction` / zh | `domain-method-regression` | 输出采用规范状态 `PENDING`，未命中中文词“待确认”。 |

## 结论与后续

- W3 仍为 **PARTIAL / BLOCKED**；当前样本不足以计算全量稳定率或 flake 率。
- 规则断言中存在大小写、连字符、近义表达和标题依赖。两项正向预期的夹具证据也需修订后再用于判定。
- 当前账号额度恢复后仅完成一个目标的有效重复；大批量重复仍需在可用额度内低并发续跑。
- `quality_score` 继续为 `NOT_SCORED`。W3 记录不替代独立人工语义校准或九维评分。

## 2026-12-08 更新

W1 基线已按当前包重新审计：本轮更新的 5 个双语 P0 Skill 共 10 个目标、36 个用例均完成全套 Codex / skill-up 运行并 PASS。五个包为 `agent-task-success-evaluation`、`test-result-provenance-review`、`test-obligation-extraction`、`fake-test-detection`、`test-execution-evidence-collection`。逐语言当前包哈希、完整 case ID、前后指纹、报告哈希和 manifest 见 [W1 readiness](../governance/data/v39-eval-readiness.json)；原始运行保存在本机 `.skill-up-workspaces/v39-w1-current-package-reruns-20261208/`。

复核发现此前 10 个 Round 1 FAIL 都来自这些已更新包的旧哈希：成功夹具证据不足、固定标题/大小写/近义词 token 过窄，或要求了来源未支持的 `TOB-07`。修正后各语言完整当前包套件 PASS；没有发现这 10 例能证明 Skill 行为缺陷。当前 36/36 PASS 是每个新包的一次 W1 基线，不是 W3 重复结果。

此前英文 test-result-provenance-review 的 Round 2 3/3 属于更新前哈希，不能作为当前哈希重复。2026-12-08 对当前英文包哈希 d94c143c28138deb5ca25d253c96f61edd67336ee0bd68c64e6faa279f07e776 完成了两轮 W3 重复，每轮 3/3 PASS，且前后输入指纹均为 573c29c17d96857effd0f09992c4d1bfc13ab93f1332ec276c6026aef50b51a4。它是 262 个目标中唯一完成两轮当前哈希重复的目标；其余 261 个目标 / 803 个用例仍未完成两轮重复。

| 当前哈希重复 | 状态 | package SHA-256 | run ID | raw report SHA-256 |
| --- | --- | --- | --- | --- |
| EN test-result-provenance-review W3 round 1 (2026-12-08) | 3/3 PASS | d94c143c28138deb5ca25d253c96f61edd67336ee0bd68c64e6faa279f07e776 | skill-up-test-result-provenance-review-0ac6c1b6b114478da81b09fc7c958ac7 | a13e6bf1d9592d32779ce46208faf0a6d6d495d6da715996c33e9328e5eee06e |
| EN test-result-provenance-review W3 round 2 (2026-12-08) | 3/3 PASS | d94c143c28138deb5ca25d253c96f61edd67336ee0bd68c64e6faa279f07e776 | skill-up-test-result-provenance-review-10ed18fc15774a64b9605065fa200ce9 | 90adfdf4015ee95722d7ec09a226c4061f04584d69f51040361f4edf4c8df696 |

2026-12-08 当前哈希两轮重复的 manifest/raw report 保存在本机 .skill-up-workspaces/v39-w3-current-hash-repeat-r1-20261208/ 与 .skill-up-workspaces/v39-w3-current-hash-repeat-r2-20261208/；历史逐次记录仍在 .skill-up-workspaces/v39-w3-stability-repeats-20261207/。W1 当前包审计见 [readiness](../governance/data/v39-eval-readiness.json)。
