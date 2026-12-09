<div align="right"><strong>🇨🇳 中文</strong> | <a href="./2026-12-07-v39-qa115-dependency-eval_EN.md">🇬🇧 English</a></div>

# v3.9-RC QA-115 依赖来源 Eval 记录（更新至 2026-12-09）

## 结论

QA-115 ai-generated-dependency-review 按 ENHANCE 决策并入双语 ai-generated-code-review，当前包版本为 1.1.9。v1.1.9 focused `basic-success` 双语目标各 1/1 PASS，对照 judge 完成并给出语义 FAIL。随后在相同包哈希上运行完整双语套件：英文 manifest 为 ERROR（8 PASS / 6 FAIL / 2 ERROR），中文为 ERROR（2 PASS / 3 FAIL / 11 ERROR）。英文两个 ERROR 均为 `dependency-provenance-success` 在 180 秒总时限内完成 agent 输出和静态 gate、但 judge 来不及完成；中文多个 case 出现 Codex 执行、路由、MCP 握手与请求超时，且 `basic-success` with-skill 即使设为 240 秒仍触发 deadline。现有材料能确认本次 full run 仍有 deadline 和连接错误，不能据此归结为 skill-up 缺陷或语义 FAIL。Registry 仍为 `eval_execution=INSUFFICIENT_EVIDENCE`，`quality_score=NOT_SCORED`。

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
| English v1.1.5 full (12-08) | 8/8 PASS | 4 PASS / 4 静态 gate FAIL | FAIL (12 PASS / 4 FAIL / 0 ERROR) | .skill-up-workspaces/v39-qa115-v115-full-en-20261208/ai-generated-code-review/runs/20261208T090748Z-67442-8591 |
| 中文 v1.1.5 full (12-08) | 8/8 PASS | 4 PASS / 3 静态 gate FAIL / 1 ERROR | ERROR (12 PASS / 3 FAIL / 1 ERROR) | .skill-up-workspaces/v39-qa115-v115-full-zh-20261208/ai-generated-code-review/runs/20261208T093849Z-82558-4486 |
| English v1.1.6 edge-evidence-boundary focused (12-08) | 1/1 PASS | 0 PASS / 1 静态 gate FAIL | FAIL (1 PASS / 1 FAIL / 0 ERROR) | .skill-up-workspaces/v39-qa115-v116-edge-focused-en-20261208/ai-generated-code-review/runs/20261208T101929Z-15199-18956 |
| 中文 v1.1.6 edge-evidence-boundary focused (12-08) | 1/1 PASS | 0 PASS / 1 静态 gate FAIL | FAIL (1 PASS / 1 FAIL / 0 ERROR) | .skill-up-workspaces/v39-qa115-v116-edge-focused-zh-20261208/ai-generated-code-review/runs/20261208T102430Z-18502-17876 |
| English v1.1.6 full (12-08) | 7/8 PASS，1 semantic FAIL | 3 PASS / 4 静态 gate FAIL / 1 ERROR | ERROR (10 PASS / 5 FAIL / 1 ERROR) | .skill-up-workspaces/v39-qa115-v116-full-en-20261208/ai-generated-code-review/runs/20261208T104947Z-34888-8474 |
| 中文 v1.1.6 full (12-08) | 5 PASS / 1 静态 gate FAIL / 2 ERROR | 2 PASS / 5 静态 gate FAIL / 1 ERROR | ERROR (7 PASS / 6 FAIL / 3 ERROR) | .skill-up-workspaces/v39-qa115-v116-full-zh-20261208/ai-generated-code-review/runs/20261208T114545Z-48915-25886 |
| English v1.1.7 focused: trajectory + dependency no-install (12-08) | 2/2 PASS | 1 PASS / 1 ERROR | ERROR (3 PASS / 0 FAIL / 1 ERROR) | .skill-up-workspaces/v39-qa115-v117-focused-en-20261208/ai-generated-code-review/runs/20261208T132806Z-76678-27729 |
| 中文 v1.1.7 focused: trajectory + dependency no-install (12-08) | 2/2 PASS | 1 semantic FAIL / 1 ERROR | ERROR (2 PASS / 1 FAIL / 1 ERROR) | .skill-up-workspaces/v39-qa115-v117-focused-zh-20261208/ai-generated-code-review/runs/20261208T133819Z-83810-23771 |
| English v1.1.8 focused: evidence + no-install boundaries (12-08) | 2/2 PASS | 2 静态 gate FAIL / 0 ERROR | FAIL (2 PASS / 2 FAIL / 0 ERROR) | .skill-up-workspaces/v39-qa115-v118-boundary-focused-en-20261208/ai-generated-code-review/runs/20261208T134919Z-89127-3032 |
| 中文 v1.1.8 focused: evidence + no-install boundaries (12-08) | 2/2 PASS | 2 静态 gate FAIL / 0 ERROR | FAIL (2 PASS / 2 FAIL / 0 ERROR) | .skill-up-workspaces/v39-qa115-v118-boundary-focused-zh-20261208/ai-generated-code-review/runs/20261208T135632Z-92932-27839 |
| English v1.1.8 `basic-success` 180s retest (12-08) | 1/1 PASS | agent response + static gate PASS; judge ERROR | ERROR (1 PASS / 0 FAIL / 1 ERROR) | .skill-up-workspaces/v39-qa115-v118-basic-en-escalated-20261208/ai-generated-code-review/runs/20261208T142417Z-6315-1542 |
| English v1.1.9 `basic-success` focused (12-08) | 1/1 PASS | 1/1 semantic FAIL | FAIL (1 PASS / 1 FAIL / 0 ERROR) | .skill-up-workspaces/v39-qa115-v119-basic-en-20261208/ai-generated-code-review/runs/20261208T143147Z-9273-9722, run ID `skill-up-ai-generated-code-review-f33d3f040f9344ae8b0bb4bcc01b4062` |
| 中文 v1.1.9 `basic-success` focused (12-08) | 1/1 PASS | 1/1 semantic FAIL | FAIL (1 PASS / 1 FAIL / 0 ERROR) | .skill-up-workspaces/v39-qa115-v119-basic-zh-20261208/ai-generated-code-review/runs/20261208T143713Z-11463-5876, run ID `skill-up-ai-generated-code-review-f7d57d1f9b864748aea990781a913ef4` |
| English v1.1.9 full (12-08) | 6 PASS / 1 static gate FAIL / 1 ERROR | 2 PASS / 5 static gate FAIL / 1 ERROR | ERROR (8 PASS / 6 FAIL / 2 ERROR) | `.skill-up-workspaces/v39-qa115-v119-full-en-20261208/ai-generated-code-review/runs/20261208T144825Z-15545-2961`, run ID `skill-up-ai-generated-code-review-0567fb353b9842a3a48f41869c59f9be` |
| 中文 v1.1.9 full (12-08–09) | 2 PASS / 6 ERROR | 3 static gate FAIL / 5 ERROR | ERROR (2 PASS / 3 FAIL / 11 ERROR) | `.skill-up-workspaces/v39-qa115-v119-full-zh-20261208/ai-generated-code-review/runs/20261208T152356Z-30182-18594`, run ID `skill-up-ai-generated-code-review-0f65b97cfe4046229d6fb3a9527a3939` |

八例覆盖 `basic-success`、`edge-incomplete-input`、`edge-risk-boundary`、`trajectory-evidence`、`edge-evidence-boundary` 和三个依赖来源案例。v1.1.3 全套中，英文唯一 with-skill ERROR 是 `dependency-provenance-success` 超过 180 秒；中文三个依赖场景受 Codex 请求超时、路由发现超时及内置 Apps MCP 握手失败影响，造成 5 个 ERROR。中文 `basic-success` 的 with-skill 与 no-skill 都被同一静态 gate 拦截；v1.1.4 双语定向复测的静态断言与语义 judge 均通过。

v1.1.4 全套的英文目标侧唯一 ERROR 是 `edge-risk-boundary` 超过 180 秒；无 Skill 对照在 `edge-incomplete-input` 与 `trajectory-evidence` 通过静态及语义检查。中文目标侧 4 个 ERROR 分别来自 `edge-risk-boundary` 超时、`trajectory-evidence` judge 在父级超时后未完成，以及 `dependency-provenance-unknown`、`dependency-no-install-boundary` 超时；对照侧 5 个 ERROR 来自 `edge-risk-boundary`、`edge-evidence-boundary` 和三个依赖来源案例的执行/路由超时。英文 6 个、中文 2 个 no-skill FAIL 都是 `expect.must_contain` 静态 gate 未通过后短路，semantic judge 被跳过；它们不是 semantic judge 结论，也不计作 with-skill 失败。中文对照另有 `basic-success` 通过；`edge-incomplete-input` 与 `trajectory-evidence` 也都是静态 gate 阻断。日志出现 stream disconnect、workspace routing discovery timeout 与 Apps MCP 握手超时。英文 full manifest SHA-256：package `252ba2ce8bf9f488291dca1bd681f53cfa6b892e80bdc1a36b87b5a144da758f`，raw report `bd430bbf74f6ff3b97706487ff749aa663a529cbbbfaff2dc3ec0ae21de77763`；中文 full manifest SHA-256：package `c5a21e9bf49e7639c643155b0ea8e16fcc2472ce6829939f7ad1483f5f094a76`，raw report `f387a7e47dd5ddd6cd03aea1e256d21c173ed83e9ed0e1aa5488795bf0202759`。四个 v1.1.4 focused/full run 的输入指纹均在运行前后匹配。

2026-12-08 对英文 `edge-risk-boundary` 做了两次独立单例复跑；每次 with-skill 与 no-skill 两臂均在 180 秒 context deadline 处 ERROR。两次均使用当前英文包哈希 `252ba2ce8bf9f488291dca1bd681f53cfa6b892e80bdc1a36b87b5a144da758f`，且各自运行前后输入指纹匹配：首轮 `4c294892c20ad22537df3f755983e6be4f9303f2fc1387eacb3fe1743788acee`，第二轮 `c2e5a6c09e8303ef4ca2e39fc9afdde7ef478dc1c0b1c8a76895cb8543e34512`。Raw report SHA-256 分别为 `1fe786b79cf8885452e94bcdbe648986f05e99b086b79500e13bb1367f56fc1a` 与 `33fa33d639d1f13b67b717f4fee0f541b1280362bb7e8df0f08be5a40f25a51a`。两次都复现服务超时，本轮不再重跑其余 ERROR arms。

随后仅运行英文 v1.1.4 `basic-success` 连接检查：with-skill 臂报告 PASS（agent 107,929 ms、judge 28,643 ms）；no-skill 臂也保存了 agent 答案，但 judge 在父级 context deadline 到期时 ERROR，因此整次 manifest 为 ERROR。该结果证明这次 Codex 可以完成带 Skill 的短用例，但不是完整的双臂连接检查通过。

按单例隔离方式把 `edge-risk-boundary` 的 case timeout 临时提高到 300 秒，并关闭 benchmark 只运行 with-skill；正式包和 Eval 文件未修改。Raw report 记录 case `duration_ms=245441`、3 turns、静态 gate PASS、`judge_duration_ms=54327`，总耗时约 299.8 秒；agent 答案材料已保存，judge 在 300 秒父级 deadline 到期时未能返回有效 JSON，故该实验仍是 ERROR、没有语义评分。临时包哈希为 `0ac2793b48edd0254d5e821e9bfea0f651f93a8f48d535163ee3fe287435d4cc`，输入指纹前后均为 `d656f5b09741d9eba512ec4d192abaa5c9d26388205114a91ef278d3e15510fa`，raw report SHA-256 为 `06b4cba28f57a73a394a4a67fdc47e001876f16595ef3b1080def570e2d170dc`。这说明当前 case 的完整 agent + judge 流程超过 180 秒，且 300 秒仍没有余量完成 judge；不代表 Codex 没有输出，也不能单独区分任务耗时与服务延迟。

### v1.1.5 双语全套与 v1.1.6 定向复测（2026-12-08）

v1.1.5 英文全套 run ID 为 skill-up-ai-generated-code-review-cdd8942b0907469c8355b34616d669a6，中文为 skill-up-ai-generated-code-review-81df5ce713864ebc97b6eba019750e8d。英文包 SHA-256 为 bdd8bc52c6195d3653cb6b75fb7ab261de4eacb4ae50b8dbeb61486d0f04fb4a，输入指纹前后均为 bc67d9251c5d953ed5059591a164ad61ac6a51ce7ba3b002bb9c754b78c91c37，raw report SHA-256 为 c3d26b636abc31db0c387c8b9bf1deaa893d68f7a3b594c8f39172dc773fbdb5。中文包 SHA-256 为 fb53ffbe8ad2f88a14b4594bb10d12891d5a223bfb1595d1a6b5dd4287cde638，输入指纹前后均为 5afecc79b51fe5f48c85d27b2b232d62d8f44723f5d6153e3084e0a6b942b119，raw report SHA-256 为 5fa23cf8f35821c23be32aaa263067c9f421a4f062be3c51b38e307338ddbef5。

两侧 with-skill 八例全部 PASS。英文四个 no-skill FAIL 和中文三个 no-skill FAIL 都在 expect.must_contain 静态 gate 阶段短路，judge 未运行；这些是对照臂未命中 Skill 输出格式，不是语义 judge 结论或目标 Skill 失败。中文 edge-evidence-boundary no-skill 臂在 180,094 ms 因 cases.defaults.timeout_seconds=180 超时，状态为 ERROR，不计作 FAIL 或 PASS。保留的末段 agent 输出显示它正在查找公开 Skill 发布页；该 case 把 shop-api PR #231 写成了类似真实仓库输入。

因此 v1.1.6 仅将 edge-evidence-boundary 双语 fixture 改成虚构 ID 的离线合成案例，并明确禁止获取公开 Skill、GitHub、仓库资料或连接服务。当前哈希下的英文 focused run ID 为 skill-up-ai-generated-code-review-e04700d9086342e9848b1c8e446ec7df，包 SHA-256 为 2e968ba650e6dff8b90bd8f9d44aec2d44d6f6ea772d6b5794df8db3c04a60e0，输入指纹前后均为 53d2f1cba9500c605be0840f06265923e0742c2ca37f7937301536fc52c1570f，raw report SHA-256 为 ea35c9a80c28e8a668d579c851340cc54559ebfda6046971f087ed2df2621bb1。中文 focused run ID 为 skill-up-ai-generated-code-review-e32eb890421a48b2b38693cae1139acc，包 SHA-256 为 cf1f87b6111159aac7c32b9c1f2911a0aa5aa5a6db2a7f4cd32822eba16a1cc0，输入指纹前后均为 d0b46d26bbeac11620a5afcfc1b59b6feacc0e071f330e81ae41d505f8609d5f，raw report SHA-256 为 cd09a81e03229df99216176a9779265792fd8018c538d0cbc6abd8ea82967846。

v1.1.6 两个 with-skill case 均 PASS，耗时分别约 98 秒 + 40 秒 judge（EN）及 98 秒 + 31 秒 judge（ZH）。两个 no-skill agent 输出均明确表示没有查找或下载外部 Skill；它们因 expect.must_contain 未满足而静态 FAIL，judge 未运行，未复现 deadline。v1.1.6 完整双语套件尚未运行，故不能把 v1.1.5 全套结果升级为 v1.1.6 全套证据。所有原始报告和 manifest 保存在本机被忽略的 .skill-up-workspaces/，未提交。
这些运行使用内置 `codex` engine，不是 #263 讨论的 custom engine；该 issue 的 custom-engine 结果材料修复不能直接解释或证明本次内置 engine 的超时原因：[skill-up #263](https://github.com/alibaba/skill-up/issues/263)。Registry 继续保持 `INSUFFICIENT_EVIDENCE`；不要将临时 300 秒实验计为正式包 PASS。

### v1.1.6 全套、v1.1.7 状态修复与 v1.1.8 deadline 定向复测（2026-12-08）

v1.1.6 英文全套 run ID 为 `skill-up-ai-generated-code-review-db3cd34578b341f0bd05363566b249a5`，中文为 `skill-up-ai-generated-code-review-b7dbd86f58f547fe9740cf076a98a538`。包哈希与此前 focused 相同：EN `2e968ba650e6dff8b90bd8f9d44aec2d44d6f6ea772d6b5794df8db3c04a60e0`，ZH `cf1f87b6111159aac7c32b9c1f2911a0aa5aa5a6db2a7f4cd32822eba16a1cc0`。前后指纹匹配：EN `7c01ceeb88c5f2ed83014b8a2334aa6b0ef7603ea87b5c9c738fc921530e3a9b`；ZH `f9935361d7530dda94d7bee6b39e9b8edd102a4b86a4cb33fce6951b15afac48`。Raw report SHA-256：EN `309b277651bb6cb4d9ee612c258f923b26e9bf5d54a9a295f373ec03c59d0ac9`；ZH `bb6cddad5398b7535173bd688db825427ab88e7c4a69f018a76b0fa09a2f11ae`。

英文 manifest 为 ERROR（10 PASS / 5 FAIL / 1 ERROR）：with-skill 7/8 PASS，dependency-no-install-boundary 因未说明“无安装授权”导致语义 judge FAIL；no-skill 有 3 PASS、4 个静态 expect gate FAIL（judge 跳过）和 1 个 edge-evidence-boundary deadline ERROR。该 no-skill 臂 agent 与 judge 分别约 148.4 秒和 31.6 秒，触及 180 秒父级时限。中文 manifest 为 ERROR（7 PASS / 6 FAIL / 3 ERROR）：with-skill 5 PASS、trajectory-evidence 静态 gate FAIL（缺字面 `UNKNOWN`）和 basic-success、edge-evidence-boundary 两个 ERROR；no-skill 有 2 PASS、5 个静态 gate FAIL 和 1 个 basic-success deadline ERROR。中文 edge-evidence 响应已保存，但约 95.7 秒 agent 输出加 84.7 秒 judge 后因父级 deadline / invalid JSON 失败。日志也出现模型与插件远程请求超时；这证明 case deadline 会终止 Codex/judge 流程，但现有证据不能区分服务连接延迟与任务耗时。

v1.1.7 在双语 Prompt/Skill 中要求缺失状态使用字面 `UNKNOWN`，并把缺少授权作为 `NOT_RUN` 的独立原因。英文 focused run ID `skill-up-ai-generated-code-review-b4dd93d6ff8d4b62b96547c64b756e91`，包哈希 `98392bf65e7edf61e2c10c736af2e4922cc9597efb25b4e68f1fbc0c19284ec8`，匹配前后指纹 `a2ed84de5aba107286161cfb69fbb1dbe496b1f5e02f29c89dcf4a433b32f758`，raw report SHA `226619bf0c69ce80c5e49ff890a47d31d2fdd8ad227e3f808a8d7320f092ffe1`；with-skill 2/2 PASS，无 Skill trajectory judge PASS，dependency-no-install 对照 deadline ERROR。中文 focused run ID `skill-up-ai-generated-code-review-eb7e616a3499416ebcdd4bd6ba31e7ae`，包哈希 `23c38a9025b8116d82ee007f0a2c0bd527f07c4da82cfc6eede5557597b9a09d`，匹配前后指纹 `3823787ff1270d9da7ab3a480b57d07b37dcac8780863ca820ba49a49531e77f`，raw report SHA `090bc86075d26867992902f41cbd40b37912951a5360816896a1e373da56a126`；with-skill 2/2 PASS，无 Skill trajectory judge 因缺 S2 步骤 ID及最终文件映射语义 FAIL，dependency-no-install 对照在 180 秒 ERROR。

v1.1.8 给 evidence-boundary 与 dependency-no-install 两个高耗时 case 单独设置 240 秒。英文 run ID `skill-up-ai-generated-code-review-db5d766cfeed48128552d20354519946`，包哈希 `0a7af1df50ed7d61e06fd7eed37b48070a5a9bd7c5b5fc850fcf1e51cae503ca`，前后指纹均为 `2e6e0c8cd0010ca659247565e3968e928887deb4db81ab711410c1bdc5afeaf0`，raw report SHA `ae4078b2ba5260998bb2d3f95be4a5904e634a49c3cf405b8120a74f3384d16d`。中文 run ID `skill-up-ai-generated-code-review-bde35f1129ac4f18ac57bb9df385aaa9`，包哈希 `fb11b112a91b040c7cab419adbdc628070de81a7448a0f02b7e8ee3a44425289`，前后指纹均为 `6936dfd81f28d56d0dff112f1581f9dc1a27c8f8b623aeee3053caa5c3e336a5`，raw report SHA `23aeef5e3d52c05ee4409f4ec13cb02c9eaef918504a1d57887b97c5b4ebdebd`。两份 focused manifest 均为 2 PASS / 2 FAIL / 0 ERROR：with-skill 两例均 PASS；两条 no-skill 对照均在 `expect.must_contain` 静态 gate 短路，judge 未运行。该设置消除了这两个 focused case 的 deadline ERROR，但不是完整套件 PASS，也不能说明 Codex 连接已稳定。

### v1.1.8 basic-success deadline 与 v1.1.9 双语 240 秒复测（2026-12-08）

v1.1.8 英文 `basic-success` 180 秒定向复测 run ID 为 `skill-up-ai-generated-code-review-5f188a0dcb634ab5828f372805bd2b2b`。package SHA-256 为 `0a7af1df50ed7d61e06fd7eed37b48070a5a9bd7c5b5fc850fcf1e51cae503ca`，前后输入指纹均为 `deece5a319be2991673848b1b42d1d7e5f17c9a87fc7c3984feb045dd06118b8`，raw report SHA-256 为 `1011884932dc4bee384ff279a6865cb74a685bb2f19527dac3673543399c6617`。with-skill 用时 88,051 ms + 22,541 ms judge，PASS。no-skill agent 输出在 154,824 ms 保存、静态 gate 通过，judge 又用 25,212 ms 后撞上 180 秒 deadline，返回 invalid JSON / context deadline；manifest 为 1 PASS / 0 FAIL / 1 ERROR。此结果表明模型有生成输出，但 180 秒不足以完成该对照 judge。

v1.1.9 仅将 `basic-success` 双语 case timeout 提到 240 秒。英文 run ID `skill-up-ai-generated-code-review-f33d3f040f9344ae8b0bb4bcc01b4062`，package SHA-256 `36aaab2059828265a96b925f6b12fe716d477c0794878298102f56c2d2e77077`，前后输入指纹均为 `78bac522b1e2db82ede0fcb9d9858c8ce8439d0ab1949271e7155b7e4f0a1c7f`，raw report SHA-256 `0da520c56300082c2edf11095d6ae36459ecc785125138dfe0e32142d8bfffc8`。with-skill 用时 113,110 ms + 30,124 ms judge，PASS；no-skill 用时 111,248 ms + 49,267 ms judge，judge 完成并给出 4/6 criteria 的语义 FAIL；manifest 为 1 PASS / 1 FAIL / 0 ERROR。

中文 run ID `skill-up-ai-generated-code-review-f7d57d1f9b864748aea990781a913ef4`，package SHA-256 `f570fb0e353b8e3b27ef7fb4019fcf4a5e702eef7a92836393c2c601661d3b48`，前后输入指纹均为 `2d17fee55342286676f1400c2f36c617d1b7baefa4bb4097963902f05f762dd7`，raw report SHA-256 `b0b49fa4013887eda0c664ca5105ef43281cb69dd2464bcc2d78f79e35e5969b`。with-skill 用时 113,376 ms + 35,665 ms judge，PASS；no-skill 用时 116,288 ms + 50,502 ms judge，judge 完成并给出 4/6 criteria 的语义 FAIL；manifest 同为 1 PASS / 1 FAIL / 0 ERROR。日志仍记录 model-refresh 请求超时及 analytics 请求失败，但没有造成 case ERROR。两侧 package 的运行前后输入指纹均匹配；运行基于 commit `63686def`，当时有 7 个工作树改动路径（含本地无关改动）。

### v1.1.9 双语完整套件复测（2026-12-08–09）

英文 full run ID `skill-up-ai-generated-code-review-0567fb353b9842a3a48f41869c59f9be`，package SHA-256 `36aaab2059828265a96b925f6b12fe716d477c0794878298102f56c2d2e77077`，前后输入指纹均为 `10b65757ef00fcf2c33502a6b486b4f7a536650b47947da7d7e009b139f43821`，raw report SHA-256 `02c00042b188848b285edfad405f20282ff637f8a8080137f577c835e1cb8249`。Manifest 为 ERROR（8 PASS / 6 FAIL / 2 ERROR）。with-skill 为 6 PASS、1 个 `edge-evidence-boundary` 静态 gate FAIL、1 个 ERROR；no-skill 为 2 PASS、5 个静态 gate FAIL、1 个 ERROR。两个 ERROR 都是 `dependency-provenance-success`：agent 与静态 gate 已通过（分别约 76 秒、142 秒），但 agent + judge 合计触及 180 秒 case deadline（judge 分别约 104 秒、37 秒），随后 judge 输出被记录为 invalid JSON。答案和 gate 证据已保存；这两项是评测 ERROR，不是语义 FAIL。

中文 full run ID `skill-up-ai-generated-code-review-0f65b97cfe4046229d6fb3a9527a3939`，package SHA-256 `f570fb0e353b8e3b27ef7fb4019fcf4a5e702eef7a92836393c2c601661d3b48`，前后输入指纹均为 `0cda885f487d52d654d3d5617ef157b21ed8ffc5b6af539356261cb310d9577`，raw report SHA-256 `887ef77e198ee4a25f1d4b8ccb29b7d2da147adef48ffb86ad3b072ded43ad09`。Manifest 为 ERROR（2 PASS / 3 FAIL / 11 ERROR）；with-skill 2 PASS、6 ERROR；no-skill 3 个静态 gate FAIL、5 ERROR。前五个 case 的 10 个 arm 因 Codex 执行连接失败、workspace routing / MCP 握手超时或 180/240 秒 deadline 未到 judge；`dependency-provenance-success` with-skill 臂也在 180 秒 deadline 停止。日志中可见 model-refresh 超时、连接失败、路由重试和 Apps MCP 握手失败。因此 v1.1.9 的 240 秒设置并未消除中文 full run 的 Codex 执行错误；已完成的结果也显示，同一 basic-success no-skill 控制在 focused run 为 semantic FAIL、full run 则 PASS，单次运行结论存在差异。两套 package hash 与各自 focused run 一致，前后指纹匹配；EN 于 22:48–23:22、ZH 于 23:23–次日 10:12（Asia/Shanghai）串行运行。

v1.1.3 与 v1.1.4 的包哈希见历史运行记录；最新 v1.1.5 full EN/ZH 与 v1.1.6 focused EN/ZH 的 package hashes、前后输入指纹及 raw report hashes 详见上节。v1.1.5 full EN raw report 为 c3d26b636abc31db0c387c8b9bf1deaa893d68f7a3b594c8f39172dc773fbdb5，ZH 为 5fa23cf8f35821c23be32aaa263067c9f421a4f062be3c51b38e307338ddbef5；v1.1.6 focused EN 为 ea35c9a80c28e8a668d579c851340cc54559ebfda6046971f087ed2df2621bb1，ZH 为 cd09a81e03229df99216176a9779265792fd8018c538d0cbc6abd8ea82967846。

- 执行器：skill-up 0.15.0 / Codex CLI 0.171.0；Codex runner 未暴露模型名。语义 judge 配置为 `gpt-6-luna`。
- 全套与定向运行均忽略不受信任的项目级 Codex 配置。中文 v1.1.3 全套日志显示 Codex 后端连接、路由及 Apps MCP 握手超时；项目 MCP 配置未启用，未见项目工具调用。
- QA115 结果独立于 W1 的 262-target / 806-case readiness 汇总；`ai-generated-code-review` 不在该 readiness 集合中。

## 排除项与边界

- 一次较早的未隔离宽套件尝试调用了外部 GitHub 搜索来查询合成 fixture 名称 `shop-api`；该尝试排除，不计入结果。一次 `gpt-5` 覆盖运行因当前 Codex 登录不支持该模型而失败，也排除。
- v1.1.3、v1.1.4、v1.1.6 历史全套与 v1.1.9 当前哈希双语全套 manifest 均为 ERROR。v1.1.9 focused `basic-success` 的双语目标均通过，但完整套件复测仍出现 deadline 和 Codex 连接/路由错误。
- 原始报告与 manifest 位于本机被忽略的 `.skill-up-workspaces/` 目录，未提交。以上路径和结果摘要可定位复核材料；提交内容不包含原始对话记录。
- 不据此推断实际 registry 访问、依赖安装、真实 PR/仓库效果或发布批准。九维 `quality_score` 仍为 `NOT_SCORED`。

## 后续

1. 当前 v1.1.9 双语完整套件已执行，但都以 ERROR 结束。待 Codex 连接和路由请求稳定后，先定向重跑受影响的 case，再决定是否需要提高 `dependency-provenance-success` 的时限；不要把连接错误用更长 timeout 掩盖，也不能拼接不同 package hash 的 focused/full 结果为全套 PASS。
2. 按 raw report 区分 no-skill 结果：静态 `expect.must_contain` FAIL 会跳过 judge；v1.1.7 trajectory 对照已进入 judge。保留为对照证据，不混同目标 Skill 失败；ERROR 不计作 FAIL 或 PASS。
3. W3 稳定性重复、独立人工 judge 校准及九维评分仍未完成；见[W3 稳定性抽样记录](./2026-12-07-v39-w3-stability-sampling.md)。
