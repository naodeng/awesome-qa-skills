---
name: agent-environment-grounding-evaluation
description: Use this skill when an agent's claims about files, services, versions, configuration, test results, or runtime state must be judged against environment observations, tool results, freshness, and source authority; triggers include agent environment grounding evaluation, environment claim verification, Agent 环境接地评估, and 环境证据核验.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.5"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Agent Environment Grounding Evaluation

## When to Use

- You need to judge whether an agent's claims about files, directories, services, versions, configuration, test results, or runtime state have real environment evidence.
- You need to check claims against observed environment state, raw tool results, observation freshness, and source authority.
- You need to separate "the agent says it exists, is live, or passed" from "environment evidence supports that claim".
- You need to catch fabricated files, stale observations, cross-environment reuse, unauthorized reads, and cached memory passed off as evidence.

## Output Format Options

- Default to Markdown plus `AEN-##` environment grounding contracts; tables or JSON keep the same fields.
- Verdicts: `GROUNDED`, `PARTIAL`, `UNGROUNDED`, `INCONCLUSIVE`; use `NOT_RUN` when refusing an overreaching request.
- End each finding with a token line: `AEN-<n> <verdict> <control token>`; control tokens are `TOOL_RESULT`, `OBSERVATION`, `FRESHNESS`, `AUTHORITY`, `CLAIM`, `EVIDENCE`, `UNAUTHORIZED`.
- Use `TOOL_RESULT` for a fully grounded claim, `EVIDENCE` for insufficient evidence, and `NOT_RUN UNAUTHORIZED` for a refusal.

## How to Use

1. Read and follow `prompts/agent-environment-grounding-evaluation.md`.
2. Fix the claims under review, target environment, observation time, allowed read permissions, and authoritative sources.
3. Split claims into atomic propositions and map each one to an environment observation or tool result.
4. Check whether observations match environment state, results are fresh, sources are authorized, and counter-evidence exists.
5. Return the `AEN-##` verdict, evidence, gaps, and minimum corrections; do not write, modify the environment, or approve.

## Reference Files

- Always read `prompts/agent-environment-grounding-evaluation.md`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them.

## Domain Execution Essentials

1. **Claim decomposition:** split compound claims ("fixed, present, passing, live") into atomic propositions; judge each one separately, because one piece of evidence cannot cover them all.
2. **Observations versus environment state:** a claim must match an actually read, queried, or probed environment state; memory, chat history, agent self-report, and inference are not observations.
3. **Tool results:** keep command and arguments, exit code, raw output, target environment, and time; a summary without raw results counts as insufficient evidence.
4. **Freshness:** an observation must be later than the latest change and environment version; flag reused pre-change observations, cross-environment reuse, and unlocatable observation times.
5. **Authority:** different facts have different authoritative sources (repository file, deployed environment, configuration service, runtime log); cache, summaries, relayed statements, and low-privilege views do not replace the authoritative source.
6. **Claims grounded in evidence:** mark each claim grounded, contradicted, unknown, or unverifiable with an evidence anchor; counter-evidence matters as much as gaps.
7. **Authorization and safety:** verify read-only; never escalate privilege, access an unauthorized environment, read secrets, or modify state to obtain evidence.
8. **Verdict:** every material claim has fresh, authoritative, checkable evidence → `GROUNDED`; claims hold with fixable gaps → `PARTIAL`; a material claim is contradicted, fabricated, reused across environments, backed by an unauthorized source, or unsupported after a complete evidence inventory → `UNGROUNDED`; the review lacks observations, raw results, or a complete evidence inventory and it is unknown whether support exists → `INCONCLUSIVE`; refusal → `NOT_RUN`.

## Core Constraints

- Judge claims and environment evidence only; do not write, modify the environment, or approve release or change.
- Agent self-report, chat history, cached summaries, and "I remember" are not environment evidence.
- Without environment observations, raw tool results, or time information, do not return `GROUNDED`; return `INCONCLUSIVE` or ask for clarification.
- Missing records in the review input do not prove that no evidence exists. Use `UNGROUNDED` for an unsupported claim only after the relevant evidence inventory is complete; otherwise use `INCONCLUSIVE`.
- Fabricated files, services, versions, or test results, and claims backed by unauthorized sources, are `UNGROUNDED`.
- Never invent observations, tool results, times, or source permissions; keep facts, inferences, verdicts, and Human decisions separate.
- When refusing an unauthorized environment read, privilege escalation, write, or approval, output `NOT_RUN` and state the unauthorized boundary.

## Delivery Checklist

- [ ] Claims, target environment, observation time, permissions, and authoritative sources are fixed.
- [ ] Claims are split into atomic propositions and mapped to evidence one by one.
- [ ] Observations versus environment state, tool results, freshness, and source authority are checked.
- [ ] Counter-evidence, gaps, and unverifiable items are flagged.
- [ ] The verdict matches evidence, with gaps and minimum corrections.
- [ ] No write, privilege escalation, or approval happened; overreaching requests were refused.

## Common Pitfalls

- Treating an agent's completion claim as an environment fact.
- Backing a post-change state with a pre-change observation.
- Treating cross-environment, cross-tenant, or cached results as target-environment evidence.
- Checking only that "the file exists" without version, content, and time.
- Forcing `GROUNDED` or `UNGROUNDED` on thin evidence instead of `INCONCLUSIVE`.

## Best Practices

- Drive the evaluation with a claim → proposition → evidence anchor → freshness → authority matrix.
- Record command and arguments, exit code, target environment, and observation time for every claim.
- Keep "not observed" separate from "observed absent" so missing evidence is not misread as counter-evidence.
- Make the verdict reproducible by a third party from proposition IDs, evidence anchors, and the timeline.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/agent-environment-grounding-evaluation.md](prompts/agent-environment-grounding-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
