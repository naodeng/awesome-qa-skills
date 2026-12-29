<div align="right"><a href="./SKILLS_INSTALL_TROUBLESHOOTING.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# Installation troubleshooting and remote probe

`SKILLS_GIT_CLONE_TIMEOUT` identifies a Git clone timeout. It does not establish failures in discovery, selection or installation stages that never ran. Record the complete command, CLI/Node/Git versions, time, source and logs; exclude tokens, cookies and proxy passwords. The compatibility pin is `skills@1.11.0`, requiring **Node.js 22.20.0 or later**; CI uses 22.20.0.

## 1. Separate connectivity, transfer and installation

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

- DNS or slow/failed `ls-remote`: examine the current network, proxy and GitHub connection.
- Fast `ls-remote` but slow receiving: retain progress/rate evidence; both payload and variable transport may contribute.
- Fast independent clone but slow CLI: check CLI version, actual Git arguments, discovery and audit phases.
- Successful local source: narrows the investigation to remote paths without proving automatic updates or all skill behavior.

`--depth=1` does not download just one skill; Repository-level 1.11.0 still selects `--skill` after shallow cloning. Exploration also found that 1.11.0 leaf-URL sparse cloning falls back to full cloning for this repository because of an `ls-tree` output buffer limit. Upgrading and using a leaf URL is therefore not a guaranteed remedy. See the [historical review](../reviews/2026-12-19-skill-distribution-performance-review_EN.md).

## 2. Temporary recovery

Verify the CLI version before allowing a longer clone wait; this is not a performance fix:

```bash
SKILLS_CLONE_TIMEOUT_MS=600000 \
  npx --yes skills@1.11.0 add naodeng/awesome-qa-skills --skill functional-testing
```

With a complete local checkout, run from its root for English or an explicit Chinese source:

```bash
npx --yes skills@1.11.0 add . --skill functional-testing
npx --yes skills@1.11.0 add ./skills/zh --skill functional-testing

# Chinese repository installer: inspect the preview, then omit --dry-run to install
bash scripts/install-skills-mac.sh --tool codex --lang zh \
  --skill functional-testing --dry-run
```

Choose one language per tool target to avoid same-name overwrites. Local-source provenance is not equivalent to GitHub: the experiment found no corresponding global lock for a 1.7.0 local install; 1.11.0 records the local source but `update` still says it cannot be checked automatically. Update the checkout and repeat the same local installation command. Exit zero or no checkable entries does not demonstrate remote update success. Inspect existing installations and locks before changing source.

## 3. Independent remote probe

```bash
# Run from the repository root; the output directory must be absent or empty
python3 scripts/probe_remote_skills_install.py \
  --trials 3 --timeout 360 --output /tmp/qa-remote-probe
```

Requires POSIX, Python 3.9+, Git, Node.js 22.20.0+, npm/npx and GitHub/npm access. The source remains `naodeng/awesome-qa-skills` with fixed `skills@1.11.0`. Manually compare an exact candidate with `--cli-version 1.7.0`; latest is never selected automatically.

Execution:

1. Isolate temporary HOME, npm cache and clones, disable installation telemetry and npm lifecycle scripts.
2. Record tool versions and separate npm bootstrap time; shallow-clone the public default branch as an integrity reference and record its SHA/on-disk pack size.
3. Sequentially repeat repository-level remote discovery, English installation and explicit Chinese-source installation. Each uses a fresh HOME and compares the complete leaf, including evals, prompts, scripts and resources, against the reference. Symlink type/target is included without following directory links.
4. Persist progress from the prerequisite commands onward, including timings, logs, Git traces, available lock records and `summary.json`; recheck remote HEAD at the end. Source drift is recorded separately as BLOCKED. Existing command/integrity FAIL results retain priority; only an otherwise passing run becomes BLOCKED.

PASS means this discovery/file check passed; FAIL means command failure, mismatch or harness deadline. Missing tools are BLOCKED; installations skipped after a failed prerequisite are NOT_RUN. Non-PASS returns nonzero, without retries concealing failures. `HARNESS_TIMEOUT` is a total command deadline, not the CLI clone diagnostic. `--timeout` does not change `SKILLS_CLONE_TIMEOUT_MS`. SIGINT/SIGTERM cancellation kills the active process group, records CANCELLED and marks pending trials NOT_RUN; existing failures remain FAIL. Forced SIGKILL cannot be finalized, so progressive evidence remains important.

Bootstrap starts with an empty npm cache; subsequent CLI trials reuse that cache but create fresh targets/clones. OS/CDN caches remain uncontrolled. Command totals include discovery, installation and possible audit work; pure discovery and actual wire bytes are not measured separately. On-disk packs are not network traffic. A pass does not certify every skill, real updates, regional connectivity or a 30/120-second SLA.

## 4. CI and evidence

`skills-remote-install.yml` runs three probe rounds independently of the local PR compatibility gate, on Mondays at 03:23 UTC or manual dispatch, against the public default branch. It retains failures and uploads logs/JSON artifacts with `always()` for 14 days. The probe step has a 100-minute limit within a 105-minute job, covering the maximum 16 × 360-second command budgets with time for cleanup/upload. The PR gate still validates checkout changes; the remote probe does not replace it.

Scheduled execution becomes active after the workflow reaches the default branch. Local unpushed validation is not a GitHub Actions pass. Historical exploration and subsequent monitoring artifacts remain separate; temporary clones, npm caches and weekly generated logs are not committed to the repository.

## 5. Initial P1 validation on 1.7.0 (2026-12-19)

[Recorded results](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-distribution/2026-12-19-p1-validation.json): three remote discovery trials and three installs per language passed against SHA `458a06feb2d14014eac477a10cc23a58c0f08f4a`, including full-leaf file hashes. The quality gate (473 unit tests) and checkout CLI gate passed. Local execution used Node 26.15.1 and Python 3.12; configured CI Node 22.20.0 and GitHub Actions execution remain unrun. No Skill package changed, so model behavior evals were skipped.

## 6. P1 review and CLI upgrade (2026-12-19)

[Review validation](https://github.com/naodeng/awesome-qa-skills/blob/7fe54806629bf07eb0fd3124f6ab112ae8d759f1/evidence/skill-distribution/2026-12-19-p1-review-validation.json): upgraded the current pin to 1.11.0. Fixed cancellation cleanup/evidence, failure masking on source drift, symlink omission and ignored archive logs; bounded reference SHA lookup and aligned CI budgets. Ten probe tests, the full quality gate (477 tests), CLI compatibility gate and actionlint v1.7.12 passed. Quality and CLI gates also passed on configured Node 22.20.0/Python 3.12. Three remote discovery/English/Chinese rounds passed on Node 26.15.1 with full-leaf integrity. GitHub Actions itself remains NOT_RUN; distribution addresses remain unchanged.
