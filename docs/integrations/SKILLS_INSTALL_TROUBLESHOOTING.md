<div align="right"><strong>🇨🇳 中文</strong> | <a href="./SKILLS_INSTALL_TROUBLESHOOTING_EN.md">🇬🇧 English</a></div>

# 安装排障与远程探针

`SKILLS_GIT_CLONE_TIMEOUT` 表示 CLI 在 Git Clone 阶段超时；尚未执行的发现、选择和安装阶段不能据此判定失败。记录完整命令、CLI/Node/Git 版本、时间、来源与日志，不要记录 token、cookie 或代理密码。固定兼容性版本为 `skills@1.11.0`，要求 Node.js **22.20.0 或更高**；CI 使用 22.20.0。

## 1. 区分连接、传输与安装

```bash
node --version
npm --version
git --version
npx --yes skills@1.11.0 --version

time git ls-remote https://github.com/naodeng/awesome-qa-skills.git HEAD

TEST_DIR="$(mktemp -d)"
time git clone --depth=1 --progress \
  https://github.com/naodeng/awesome-qa-skills.git "$TEST_DIR/repo"
```

- 域名解析或 `ls-remote` 失败/很慢：先检查当前网络、代理与 GitHub 连接。
- `ls-remote` 快而收包慢：记录传输进度及速率；仓库内容与链路波动均可能有影响。
- 独立 clone 快而 CLI 慢：核对 CLI 版本、实际 Git 参数、发现及审计阶段。
- 本地源成功：支持将故障范围收窄到远程路径，不证明自动更新或所有 Skill 行为正常。

`--depth=1` 不等于只下载一个 Skill；1.11.0 的仓库级来源仍在浅克隆之后选择 `--skill`。本次探索发现 1.11.0 的 leaf URL 稀疏路径在本仓库因 `ls-tree` 输出缓冲限制而回退全仓克隆，因此不能承诺“升级最新版 + leaf URL”即可解决。历史证据见[专项报告](../reviews/2026-12-19-skill-distribution-performance-review.md)。

## 2. 临时恢复

先确认当前 CLI 再增加克隆等待时间；这不是性能整改：

```bash
SKILLS_CLONE_TIMEOUT_MS=600000 \
  npx --yes skills@1.11.0 add naodeng/awesome-qa-skills --skill functional-testing
```

有本地完整仓库时，可从仓库根目录安装英文或显式中文源：

```bash
npx --yes skills@1.11.0 add . --skill functional-testing
npx --yes skills@1.11.0 add ./skills/zh --skill functional-testing

# 中文仓库安装器：先检查预览，再移除 --dry-run 实际安装
bash scripts/install-skills-mac.sh --tool codex --lang zh \
  --skill functional-testing --dry-run
```

同一工具目标选择一种语言，避免同名 Skill 覆盖。本地源的来源记录与 GitHub 不等价：实验中 1.7.0 本地安装没有对应全局锁，1.11.0 虽记录本地源，`update` 仍提示不能自动检查。更新本地 checkout 后重新运行相同本地安装命令；不要把 exit 0 或“没有可检查项”当作远程更新通过。更改来源前检查已有安装与锁记录。

## 3. 独立远程探针

```bash
# 从仓库根目录运行；输出目录必须不存在或为空
python3 scripts/probe_remote_skills_install.py \
  --trials 3 --timeout 360 --output /tmp/qa-remote-probe
```

需要 POSIX 系统、Python 3.9+、Git、Node.js 22.20.0+、npm/npx 及 GitHub/npm 网络访问。探针固定原始 `naodeng/awesome-qa-skills` 来源与 `skills@1.11.0`，手动比较其他确定版本可用 `--cli-version 1.7.0`；不会自动选择 latest。

执行流程：

1. 隔离临时 HOME、npm cache 和 clone 目录，关闭安装 telemetry，禁止 npm lifecycle 脚本。
2. 记录工具版本及独立 npm 包启动耗时，浅克隆公开默认分支作为完整性参考，记录 SHA 与磁盘 pack 大小。
3. 串行重复远程仓库级发现、英文单 Skill 安装、显式中文源安装；每次使用新的 HOME，与参考提交逐文件核对整个 leaf（含 Eval、prompt、脚本和资源），并比较符号链接类型和目标，不跟随目录链接。
4. 从前置命令起持续保存进度，包括每条命令耗时、日志、Git trace、可用的锁记录和 `summary.json`；最后重新核对远程 HEAD。来源漂移单独标记 BLOCKED；已发生的命令或完整性 FAIL 保持优先，仅原本通过的整体结果转为 BLOCKED。

PASS 表示本次发现/文件校验通过；FAIL 表示命令失败、文件不一致或探针预算到期；缺少工具为 BLOCKED；前置步骤失败时未执行的安装为 NOT_RUN。非 PASS 返回非零，不重试以掩盖失败。`HARNESS_TIMEOUT` 是探针总命令期限，不能冒充 CLI 的克隆超时报错。`--timeout` 不修改 `SKILLS_CLONE_TIMEOUT_MS`。收到 SIGINT/SIGTERM 时终止活跃进程组、记录 CANCELLED，并将剩余试验标记 NOT_RUN；已有失败仍保持 FAIL。强制 SIGKILL 无法收口，因此持续保存进度仍然必要。

包启动使用空 npm cache；随后 CLI 试验复用该缓存，安装目标与 clone 为新建。OS/CDN 缓存不受控。命令总耗时包含发现、安装及可能的审计；纯 discovery 与真实 wire bytes 均不单独测量。磁盘 pack 大小不等于下载流量。不把一次通过扩展为全量 Skill、实际更新、地区网络或 30/120 秒 SLA 的保证。

## 4. CI 与证据

`skills-remote-install.yml` 独立于 PR 本地兼容性门禁，每周一 03:23 UTC 或手动触发，在公开默认分支上执行三轮探针。它保留失败状态，并通过 `always()` 上传日志/JSON 工件（14 天）。探针步骤限时 100 分钟、job 限时 105 分钟，覆盖最多 16 × 360 秒的命令预算，并为清理和上传保留时间。PR 门禁继续用 checkout 验证待合入内容；远程探针不替代 PR 检查。

工作流需合入默认分支后，定时调度才会生效。未推送的本地验证不等于 GitHub Actions 已通过。报告和 CI 工件分别保存探索样本与之后的持续探测，不向仓库提交临时 clone、npm cache 或每周生成日志。

## 5. P1 初次 1.7.0 验证（2026-12-19）

[验证摘要](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-distribution/2026-12-19-p1-validation.json)：针对 SHA `458a06feb2d14014eac477a10cc23a58c0f08f4a`，远程发现三次、中英文安装各三次均通过，完整 leaf 文件哈希一致。完整质量门禁（473 项单元测试）与 checkout CLI 门禁通过。本地使用 Node 26.15.1、Python 3.12；配置中的 CI Node 22.20.0 和 GitHub Actions 尚未实际运行。未修改 Skill 包，模型行为 Eval 为 SKIPPED。

## 6. P1 复审与 CLI 升级（2026-12-19）

[复审验证摘要](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-distribution/2026-12-19-p1-review-validation.json)：当前 pin 升为 1.11.0。修复取消清理与证据丢失、来源漂移覆盖失败、符号链接漏检及归档日志被忽略；参考 SHA 查询纳入超时，CI 预算同步调整。10 项探针测试、完整质量门禁（477 项测试）、CLI 兼容性门禁和 actionlint v1.7.12 均通过；质量与 CLI 门禁也在配置的 Node 22.20.0/Python 3.12 下通过。Node 26.15.1 下三轮远程发现及中英文安装通过，完整 leaf 一致。GitHub Actions 本身仍为 NOT_RUN，分发地址未变更。
