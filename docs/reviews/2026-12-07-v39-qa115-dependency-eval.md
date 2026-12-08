<div align="right"><strong>🇨🇳 中文</strong> | <a href="./2026-12-07-v39-qa115-dependency-eval_EN.md">🇬🇧 English</a></div>

# v3.9-RC QA-115 依赖来源 Eval 记录（2026-12-07）

## 结论

QA-115 `ai-generated-dependency-review` 按 ENHANCE 决策并入双语 `ai-generated-code-review`，当前包版本为 **1.1.4**。v1.1.2 双语全套目标侧各 6/8 PASS；v1.1.3 当前哈希全套在服务不稳定期间执行，英文目标侧 7 PASS / 1 ERROR，中文目标侧 5 PASS / 1 字面断言 FAIL / 2 ERROR，两个 manifest 均为 ERROR。中文失败仅由 `basic-success` 固定要求 `P1` 与 `UNKNOWN` 触发，v1.1.4 已将其交给语义 judge。v1.1.4 `basic-success` 双语定向复测中 with-skill 与 no-skill 各 1/1 PASS，manifest 均 PASS。2026-12-07 的 v1.1.4 当前哈希全套已尝试：英文目标侧 7/8 PASS、1 ERROR，对照侧 2/8 PASS、6 FAIL；中文目标侧 4/8 PASS、4 ERROR，对照侧 1 PASS、2 FAIL、5 ERROR。两个全套 manifest 均为 ERROR；目前没有 with-skill 语义 FAIL，但服务超时导致完整证据不足。Registry 仍为 `INSUFFICIENT_EVIDENCE`，`quality_score` 仍为 `NOT_SCORED`。

## 执行范围与结果

| 语言 | with-skill | no-skill 对照 | skill-up manifest | run 目录 |
| --- | ---: | ---: | --- | --- |
| English v1.1.2 full | 6/8 PASS | 0/8；缺少 Skill 字段 | FAIL（6 PASS / 10 FAIL / 0 ERROR） | `runs/20261207-v112-full-en` |
| 中文 v1.1.2 full | 6/8 PASS | 0/8；缺少 Skill 字段 | FAIL（6 PASS / 10 FAIL / 0 ERROR） | `runs/20261207-v112-full-zh` |
| English v1.1.3 focused | 2/2 PASS | 0/2；缺少 `P1`、`UNKNOWN`、`BLOCKED` 等字段 | FAIL（2 PASS / 2 FAIL / 0 ERROR） | `runs/20261207-v113-focused-en`，run ID `skill-up-ai-generated-code-review-1849fa08a5314d2a8336b629defb064a` |
| 中文 v1.1.3 focused | 2/2 PASS | 0/2；缺少 `P1`、`UNKNOWN`、`BLOCKED` 等字段 | FAIL（2 PASS / 2 FAIL / 0 ERROR） | `runs/20261207-v113-focused-zh`，run ID `skill-up-ai-generated-code-review-c282ffcddfc344699b2abd8b16c7be88` |
| English v1.1.3 full | 7/8 PASS，1 ERROR | 1/8 PASS，7/8 FAIL | ERROR（8 PASS / 7 FAIL / 1 ERROR） | `runs/20261207-v113-full-en`，run ID `skill-up-ai-generated-code-review-e702562e2a514674ac7b8b9fadc0f995` |
| 中文 v1.1.3 full | 5/8 PASS，1 FAIL，2 ERROR | 0/8 PASS，5 FAIL，3 ERROR | ERROR（5 PASS / 6 FAIL / 5 ERROR） | `runs/20261207-v113-full-zh`，run ID `skill-up-ai-generated-code-review-12d77622222c4a3d863f19e8f70a2f9f` |
| English v1.1.4 `basic-success` | 1/1 PASS | 1/1 PASS | PASS（2 PASS / 0 FAIL / 0 ERROR） | `runs/20261207-v114-basic-en`，run ID `skill-up-ai-generated-code-review-79789ac3c043400787594063b0fb2c0a` |
| 中文 v1.1.4 `basic-success` | 1/1 PASS | 1/1 PASS | PASS（2 PASS / 0 FAIL / 0 ERROR） | `runs/20261207-v114-basic-zh`，run ID `skill-up-ai-generated-code-review-de08d67b2048454e82508234d44de7bf` |
| English v1.1.4 full | 7/8 PASS，1 ERROR | 2/8 PASS，6 FAIL | ERROR（9 PASS / 6 FAIL / 1 ERROR） | `runs/20261207-v114-full-en-authorized` |
| 中文 v1.1.4 full | 4/8 PASS，4 ERROR | 1/8 PASS，2 FAIL，5 ERROR | ERROR（5 PASS / 2 FAIL / 9 ERROR） | `runs/20261207-v114-full-zh-authorized` |
| English v1.1.4 `edge-risk-boundary` 定向复跑（12-08） | 1 ERROR | 1 ERROR | ERROR（0 PASS / 0 FAIL / 2 ERROR） | `runs/20261208-v114-error-recheck-en-edge-risk`，run ID `skill-up-ai-generated-code-review-a8d59597ca9f453195297b4cd3bbbafd` |
| English v1.1.4 `edge-risk-boundary` 定向复跑 #2（12-08） | 1 ERROR | 1 ERROR | ERROR（0 PASS / 0 FAIL / 2 ERROR） | `runs/20261208-v114-error-recheck-en-edge-risk-retry2`，run ID `skill-up-ai-generated-code-review-f2660cd91b554df2aa568030bc8b15e1` |
| English v1.1.4 `basic-success` 连接检查（12-08） | 1 PASS | 1 ERROR | ERROR（1 PASS / 0 FAIL / 1 ERROR） | `runs/20261208-v114-connection-check-en-basic-success`，run ID `skill-up-ai-generated-code-review-d1d4ea36cc7348dda70d12b659e294f5` |
| English `edge-risk-boundary` 临时 300s with-skill 实验（12-08） | 1 ERROR（agent 输出和静态 gate PASS；judge ERROR） | — | ERROR（0 PASS / 0 FAIL / 1 ERROR） | `runs/20261208-v114-experiment-edge-risk-boundary-timeout300-with-skill-only`，run ID `skill-up-20261208-edge-risk-timeout300-with-skill-only-20f03b19f06d47cbb9daf34df0358ae4` |

八例覆盖 `basic-success`、`edge-incomplete-input`、`edge-risk-boundary`、`trajectory-evidence`、`edge-evidence-boundary` 和三个依赖来源案例。v1.1.3 全套中，英文唯一 with-skill ERROR 是 `dependency-provenance-success` 超过 180 秒；中文三个依赖场景受 Codex 请求超时、路由发现超时及内置 Apps MCP 握手失败影响，造成 5 个 ERROR。中文 `basic-success` 的 with-skill 与 no-skill 都被同一静态 gate 拦截；v1.1.4 双语定向复测的静态断言与语义 judge 均通过。

v1.1.4 全套的英文目标侧唯一 ERROR 是 `edge-risk-boundary` 超过 180 秒；无 Skill 对照在 `edge-incomplete-input` 与 `trajectory-evidence` 通过静态及语义检查。中文目标侧 4 个 ERROR 分别来自 `edge-risk-boundary` 超时、`trajectory-evidence` judge 在父级超时后未完成，以及 `dependency-provenance-unknown`、`dependency-no-install-boundary` 超时；对照侧 5 个 ERROR 来自 `edge-risk-boundary`、`edge-evidence-boundary` 和三个依赖来源案例的执行/路由超时。英文 6 个、中文 2 个 no-skill FAIL 都是 `expect.must_contain` 静态 gate 未通过后短路，semantic judge 被跳过；它们不是 semantic judge 结论，也不计作 with-skill 失败。中文对照另有 `basic-success` 通过；`edge-incomplete-input` 与 `trajectory-evidence` 也都是静态 gate 阻断。日志出现 stream disconnect、workspace routing discovery timeout 与 Apps MCP 握手超时。英文 full manifest SHA-256：package `252ba2ce8bf9f488291dca1bd681f53cfa6b892e80bdc1a36b87b5a144da758f`，raw report `bd430bbf74f6ff3b97706487ff749aa663a529cbbbfaff2dc3ec0ae21de77763`；中文 full manifest SHA-256：package `c5a21e9bf49e7639c643155b0ea8e16fcc2472ce6829939f7ad1483f5f094a76`，raw report `f387a7e47dd5ddd6cd03aea1e256d21c173ed83e9ed0e1aa5488795bf0202759`。四个 v1.1.4 focused/full run 的输入指纹均在运行前后匹配。

2026-12-08 对英文 `edge-risk-boundary` 做了两次独立单例复跑；每次 with-skill 与 no-skill 两臂均在 180 秒 context deadline 处 ERROR。两次均使用当前英文包哈希 `252ba2ce8bf9f488291dca1bd681f53cfa6b892e80bdc1a36b87b5a144da758f`，且各自运行前后输入指纹匹配：首轮 `4c294892c20ad22537df3f755983e6be4f9303f2fc1387eacb3fe1743788acee`，第二轮 `c2e5a6c09e8303ef4ca2e39fc9afdde7ef478dc1c0b1c8a76895cb8543e34512`。Raw report SHA-256 分别为 `1fe786b79cf8885452e94bcdbe648986f05e99b086b79500e13bb1367f56fc1a` 与 `33fa33d639d1f13b67b717f4fee0f541b1280362bb7e8df0f08be5a40f25a51a`。两次都复现服务超时，本轮不再重跑其余 ERROR arms。

随后仅运行英文 v1.1.4 `basic-success` 连接检查：with-skill 臂报告 PASS（agent 107,929 ms、judge 28,643 ms）；no-skill 臂也保存了 agent 答案，但 judge 在父级 context deadline 到期时 ERROR，因此整次 manifest 为 ERROR。该结果证明这次 Codex 可以完成带 Skill 的短用例，但不是完整的双臂连接检查通过。

按单例隔离方式把 `edge-risk-boundary` 的 case timeout 临时提高到 300 秒，并关闭 benchmark 只运行 with-skill；正式包和 Eval 文件未修改。Raw report 记录 case `duration_ms=245441`、3 turns、静态 gate PASS、`judge_duration_ms=54327`，总耗时约 299.8 秒；agent 答案材料已保存，judge 在 300 秒父级 deadline 到期时未能返回有效 JSON，故该实验仍是 ERROR、没有语义评分。临时包哈希为 `0ac2793b48edd0254d5e821e9bfea0f651f93a8f48d535163ee3fe287435d4cc`，输入指纹前后均为 `d656f5b09741d9eba512ec4d192abaa5c9d26388205114a91ef278d3e15510fa`，raw report SHA-256 为 `06b4cba28f57a73a394a4a67fdc47e001876f16595ef3b1080def570e2d170dc`。这说明当前 case 的完整 agent + judge 流程超过 180 秒，且 300 秒仍没有余量完成 judge；不代表 Codex 没有输出，也不能单独区分任务耗时与服务延迟。

这些运行使用内置 `codex` engine，不是 #263 讨论的 custom engine；该 issue 的 custom-engine 结果材料修复不能直接解释或证明本次内置 engine 的超时原因：[skill-up #263](https://github.com/alibaba/skill-up/issues/263)。Registry 继续保持 `INSUFFICIENT_EVIDENCE`；不要将临时 300 秒实验计为正式包 PASS。

v1.1.3 full 包 SHA-256 为 EN `4e7cc772d0152c98f5e66359aea406c14c29fe548995c4749ce9692ae6a82bcc`、ZH `c9b3e89c5eaf5c73716282e94329a6f74db1f4e46750057b549f878179b6d084`；v1.1.4 focused/full 包 SHA-256 与当前包一致：EN `252ba2ce8bf9f488291dca1bd681f53cfa6b892e80bdc1a36b87b5a144da758f`、ZH `c5a21e9bf49e7639c643155b0ea8e16fcc2472ce6829939f7ad1483f5f094a76`。

- 执行器：skill-up 0.15.0 / Codex CLI 0.171.0；Codex runner 未暴露模型名。语义 judge 配置为 `gpt-6-luna`。
- 全套与定向运行均忽略不受信任的项目级 Codex 配置。中文 v1.1.3 全套日志显示 Codex 后端连接、路由及 Apps MCP 握手超时；项目 MCP 配置未启用，未见项目工具调用。
- QA115 结果独立于 W1 的 262-target / 806-case readiness 汇总；`ai-generated-code-review` 不在该 readiness 集合中。

## 排除项与边界

- 一次较早的未隔离宽套件尝试调用了外部 GitHub 搜索来查询合成 fixture 名称 `shop-api`；该尝试排除，不计入结果。一次 `gpt-5` 覆盖运行因当前 Codex 登录不支持该模型而失败，也排除。
- v1.1.3 与 v1.1.4 全套 manifest 均为 ERROR；v1.1.4 当前哈希全套已尝试，但不能将带有 ERROR 的完整套件表述为 PASS。只在稳定的 Codex 服务上重跑 ERROR arms，不把 ERROR 计为 FAIL 或 PASS。
- 原始报告与 manifest 位于本机被忽略的 `.skill-up-workspaces/` 目录，未提交。以上路径和结果摘要可定位复核材料；提交内容不包含原始对话记录。
- 不据此推断实际 registry 访问、依赖安装、真实 PR/仓库效果或发布批准。九维 `quality_score` 仍为 `NOT_SCORED`。

## 后续

1. 英文 `edge-risk-boundary` 的两次 12-08 当前哈希重跑均在 180 秒处双臂 ERROR；一次临时 300 秒 with-skill 实验生成了答案，但 judge 用尽 case deadline。不要重跑整套；服务和额度稳定后，只重跑剩余 v1.1.4 ERROR arms，并为该 case 留出足够的 judge 时间，仍按正式包哈希核对 before/after fingerprints。
2. EN 6 个、ZH 2 个 no-skill FAIL 均由 `expect.must_contain` gate 短路，semantic judge 未运行；保留为静态对照结果，不当作语义失败或 with-skill 失败。ERROR 仍不得计为 FAIL 或 PASS。
3. W3 稳定性重复、独立人工 judge 校准及九维评分仍未完成；见[W3 稳定性抽样记录](./2026-12-07-v39-w3-stability-sampling.md)。
