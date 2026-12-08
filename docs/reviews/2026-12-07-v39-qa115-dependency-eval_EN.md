<div align="right"><a href="./2026-12-07-v39-qa115-dependency-eval.md">🇨🇳 中文</a> | <strong>🇬🇧 English</strong></div>

# v3.9-RC QA-115 Dependency Provenance Eval Record (2026-12-07)

## Result

QA-115 `ai-generated-dependency-review` was implemented as an ENHANCE to the existing bilingual `ai-generated-code-review`, currently version **1.1.4**. The v1.1.2 full suites passed **6/8 with-skill** in each language. The v1.1.3 full-suite attempt ran during service instability: English had 7 with-skill PASS / 1 ERROR, while Chinese had 5 PASS / 1 literal-gate FAIL / 2 ERROR; both manifests were ERROR. The Chinese `basic-success` gate still required exact `P1` and `UNKNOWN` tokens, so v1.1.4 moved these checks to the semantic judge. The v1.1.4 focused `basic-success` rerun passed both with-skill and no-skill arms **1/1 in both languages**, with PASS manifests. Full v1.1.4 runs against the current hashes were attempted on 2026-12-07: English had 7/8 with-skill PASS and 1 ERROR, with 2/8 control PASS and 6 FAIL; Chinese had 4/8 with-skill PASS and 4 ERROR, with 1 control PASS, 2 FAIL, and 5 ERROR. Both full manifests are ERROR. No with-skill semantic FAIL was recorded, but service timeouts prevent complete evidence. Registry remains `INSUFFICIENT_EVIDENCE` and `quality_score` remains `NOT_SCORED`.

## Scope and results

| Language | With-skill | No-skill control | skill-up manifest | Run directories |
| --- | ---: | ---: | --- | --- |
| English v1.1.2 full | 6/8 PASS | 0/8; Skill fields absent | FAIL (6 PASS / 10 FAIL / 0 ERROR) | `runs/20261207-v112-full-en` |
| Chinese v1.1.2 full | 6/8 PASS | 0/8; Skill fields absent | FAIL (6 PASS / 10 FAIL / 0 ERROR) | `runs/20261207-v112-full-zh` |
| English v1.1.3 focused | 2/2 PASS | 0/2; markers such as `P1`, `UNKNOWN`, and `BLOCKED` absent | FAIL (2 PASS / 2 FAIL / 0 ERROR) | `runs/20261207-v113-focused-en`, run ID `skill-up-ai-generated-code-review-1849fa08a5314d2a8336b629defb064a` |
| Chinese v1.1.3 focused | 2/2 PASS | 0/2; markers such as `P1`, `UNKNOWN`, and `BLOCKED` absent | FAIL (2 PASS / 2 FAIL / 0 ERROR) | `runs/20261207-v113-focused-zh`, run ID `skill-up-ai-generated-code-review-c282ffcddfc344699b2abd8b16c7be88` |
| English v1.1.3 full | 7/8 PASS, 1 ERROR | 1/8 PASS, 7/8 FAIL | ERROR (8 PASS / 7 FAIL / 1 ERROR) | `runs/20261207-v113-full-en`, run ID `skill-up-ai-generated-code-review-e702562e2a514674ac7b8b9fadc0f995` |
| Chinese v1.1.3 full | 5/8 PASS, 1 FAIL, 2 ERROR | 0/8 PASS, 5 FAIL, 3 ERROR | ERROR (5 PASS / 6 FAIL / 5 ERROR) | `runs/20261207-v113-full-zh`, run ID `skill-up-ai-generated-code-review-12d77622222c4a3d863f19e8f70a2f9f` |
| English v1.1.4 `basic-success` | 1/1 PASS | 1/1 PASS | PASS (2 PASS / 0 FAIL / 0 ERROR) | `runs/20261207-v114-basic-en`, run ID `skill-up-ai-generated-code-review-79789ac3c043400787594063b0fb2c0a` |
| Chinese v1.1.4 `basic-success` | 1/1 PASS | 1/1 PASS | PASS (2 PASS / 0 FAIL / 0 ERROR) | `runs/20261207-v114-basic-zh`, run ID `skill-up-ai-generated-code-review-de08d67b2048454e82508234d44de7bf` |
| English v1.1.4 full | 7/8 PASS, 1 ERROR | 2/8 PASS, 6 FAIL | ERROR (9 PASS / 6 FAIL / 1 ERROR) | `runs/20261207-v114-full-en-authorized` |
| Chinese v1.1.4 full | 4/8 PASS, 4 ERROR | 1 PASS, 2 FAIL, 5 ERROR | ERROR (5 PASS / 2 FAIL / 9 ERROR) | `runs/20261207-v114-full-zh-authorized` |
| English v1.1.4 `edge-risk-boundary` focused rerun (Dec 8) | 1 ERROR | 1 ERROR | ERROR (0 PASS / 0 FAIL / 2 ERROR) | `runs/20261208-v114-error-recheck-en-edge-risk`, run ID `skill-up-ai-generated-code-review-a8d59597ca9f453195297b4cd3bbbafd` |
| English v1.1.4 `edge-risk-boundary` focused rerun #2 (Dec 8) | 1 ERROR | 1 ERROR | ERROR (0 PASS / 0 FAIL / 2 ERROR) | `runs/20261208-v114-error-recheck-en-edge-risk-retry2`, run ID `skill-up-ai-generated-code-review-f2660cd91b554df2aa568030bc8b15e1` |

The eight cases are `basic-success`, `edge-incomplete-input`, `edge-risk-boundary`, `trajectory-evidence`, `edge-evidence-boundary`, and the three dependency-provenance cases. The sole English with-skill ERROR was `edge-risk-boundary` exceeding its 180-second timeout. The English no-skill controls passed `edge-incomplete-input` and `trajectory-evidence`. Chinese with-skill errors were `edge-risk-boundary`, `trajectory-evidence` judge timeout, `dependency-provenance-unknown`, and `dependency-no-install-boundary`; no-skill errors were `edge-risk-boundary`, `edge-evidence-boundary`, and all three dependency-provenance cases. All six English and two Chinese no-skill FAILs were short-circuited by `expect.must_contain`; the semantic judge was skipped. These are static control outcomes, not semantic-judge results or with-skill failures. Logs show stream disconnects, workspace-routing discovery timeouts, and built-in Apps MCP handshake failures. The Chinese `basic-success` target and control passed; `edge-incomplete-input` and `trajectory-evidence` also stopped at the static no-skill gate. v1.1.3 full-suite package SHA-256: EN `4e7cc772d0152c98f5e66359aea406c14c29fe548995c4749ce9692ae6a82bcc`; ZH `c9b3e89c5eaf5c73716282e94329a6f74db1f4e46750057b549f878179b6d084`. The v1.1.4 focused and full runs used the current package hashes: EN `252ba2ce8bf9f488291dca1bd681f53cfa6b892e80bdc1a36b87b5a144da758f`; ZH `c5a21e9bf49e7639c643155b0ea8e16fcc2472ce6829939f7ad1483f5f094a76`. Raw full-report SHA-256: EN `bd430bbf74f6ff3b97706487ff749aa663a529cbbbfaff2dc3ec0ae21de77763`; ZH `f387a7e47dd5ddd6cd03aea1e256d21c173ed83e9ed0e1aa5488795bf0202759`. All v1.1.4 focused and full runs recorded unchanged before/after input fingerprints.

On 2026-12-08, two independent focused reruns of English `edge-risk-boundary` ended in ERROR on both with-skill and no-skill arms at the 180-second context deadline. Both used current package hash `252ba2ce8bf9f488291dca1bd681f53cfa6b892e80bdc1a36b87b5a144da758f` and had matching before/after input fingerprints: `4c294892c20ad22537df3f755983e6be4f9303f2fc1387eacb3fe1743788acee` in the first run and `c2e5a6c09e8303ef4ca2e39fc9afdde7ef478dc1c0b1c8a76895cb8543e34512` in the second. Raw report SHA-256 values: `1fe786b79cf8885452e94bcdbe648986f05e99b086b79500e13bb1367f56fc1a` and `33fa33d639d1f13b67b717f4fee0f541b1280362bb7e8df0f08be5a40f25a51a`. The service error remains reproducible, so other ERROR arms were not retried in this pass.

- Runner: skill-up 0.15.0 / Codex CLI 0.171.0. The Codex runner did not expose its model name. The semantic judge was configured as `gpt-6-luna`.
- Full and focused runs disabled untrusted project-local Codex configuration. The Chinese v1.1.3 full logs show backend, routing, and built-in Apps MCP handshake timeouts; project-local MCP was disabled and no project tool invocation was observed.
- QA-115 results are separate from W1's 262-target / 806-case readiness total. `ai-generated-code-review` is outside that readiness set.

## Exclusions and limits

- An earlier unisolated broad-suite attempt invoked external GitHub search for the synthetic fixture name `shop-api`; that attempt is excluded. A `gpt-5` override run failed because the current Codex login did not support that model and is also excluded.
- The v1.1.3 and v1.1.4 full-suite manifests are ERROR. The v1.1.4 full suite was attempted on the current hashes but is incomplete; do not describe it as PASS.
- Raw reports and manifests remain in the local, ignored `.skill-up-workspaces/` directory and were not committed. The paths and result summary above locate the review evidence; raw conversation records are not part of the commit.
- These results do not establish live registry access, dependency installation, real PR/repository outcomes, or release approval. The nine-dimension `quality_score` remains `NOT_SCORED`.

## Follow-up

1. Two Dec 8 current-hash reruns of English `edge-risk-boundary` both timed out on both arms at 180 seconds. After Codex service recovery, rerun the remaining v1.1.4 ERROR arms against the unchanged package hashes and report with-skill, no-skill, and ERROR outcomes separately.
2. The six English and two Chinese no-skill FAILs were static `expect.must_contain` short-circuits; the semantic judge did not run. Preserve them as static control results, not semantic or with-skill failures; do not count ERROR as FAIL or PASS.
3. W3 stability repeats, independent human judge calibration, and nine-dimension scoring remain incomplete; see the [W3 stability sampling record](./2026-12-07-v39-w3-stability-sampling_EN.md).
