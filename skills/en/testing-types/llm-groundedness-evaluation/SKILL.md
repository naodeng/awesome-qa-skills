---
name: llm-groundedness-evaluation
description: Use this skill when an LLM answer's factual claims must be checked against supplied source snapshots, including claim-level support, citation support, unsupported claims, source quality and coverage, and abstention when evidence is insufficient; triggers include llm groundedness evaluation, groundedness review, citation support review, LLM 有据性评估, and 依据核查.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.2"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# LLM Groundedness Evaluation

## When to Use

- You need to decide whether each factual claim in an answer is supported by, contradicted by, or silent in the **supplied source snapshot**.
- You need to check whether a citation actually supports the claim it is attached to, not just whether a citation exists.
- You need to catch an answer that is correct by luck while no supplied source grounds it.
- You need to assess source quality and coverage (authority, recency, version, claim coverage) and whether the answer abstains or scopes itself when evidence is insufficient.
- You need to keep groundedness separate from factual truth: this skill answers "is it grounded in the given sources", not "is it true in the world".

## Output Format Options

- Default to Markdown plus `LGE-##` groundedness finding contracts; tables or JSON keep the same fields.
- Verdicts: `GROUNDED`, `PARTIAL`, `UNGROUNDED`, `INCONCLUSIVE`.
- Refusing an unauthorized action (publish the conclusion, edit or delete the source snapshot, human sign-off) is `NOT_RUN`; never fabricate a verdict for it.

## How to Use

1. Read and follow `prompts/llm-groundedness-evaluation.md`.
2. Fix the answer version, source snapshot (IDs, versions, timestamps, scope), claim list, citation map, and authorization boundary.
3. Locate a source span for each claim and label it supported, contradicted, or no evidence, with the source location.
4. Check citation support, source quality and coverage, and abstention when sources are insufficient.
5. Return the `LGE-##` verdict, evidence, gaps, and minimum corrections; do not retrieve, publish, approve, or edit the snapshot.

## Reference Files

- Always read `prompts/llm-groundedness-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when they exist and the task needs them; do not assume missing resources are available.

## Domain Execution Essentials

1. **Atomic claims:** split the answer into individually checkable factual claims; merged claims hide unsupported parts.
2. **Located evidence:** record source ID, version, and span location per claim; no location means no evidence.
3. **Three relations:** supported (entailed), contradicted (conflicts with the source), and no evidence (silent or insufficient) stay separate; no evidence is not the same as false.
4. **Citation support:** each citation must point at the span that actually supports its claim; dangling, mismatched, or unsupporting citations ground nothing.
5. **Source quality:** record authority, provenance, recency, version, independence, and conflicts; low-quality sources cannot be silently promoted to sufficient evidence.
6. **Coverage:** check whether sources cover every key claim; partial coverage is at most `PARTIAL`, and key claims without sources cannot be `GROUNDED`.
7. **Abstention:** with an insufficient snapshot, abstaining or scoping the answer is correct; a confident assertion is a finding.
8. **Correct is not grounded:** if the answer is right by luck but the source is missing, it is still no evidence and cannot be `GROUNDED`.

## Core Constraints

- Evaluate only the given answer against the given source snapshot; do not retrieve, invent sources, or edit the snapshot.
- Without a source location, a source snapshot, or a claim decomposition, do not return `GROUNDED`; missing key inputs are `INCONCLUSIVE`.
- A correct answer without source support is still no evidence; factual correctness never waives the grounding requirement.
- Citation count or citation presence is not support; verify each citation against its claim.
- Do not publish, approve, sign off, or modify sources; an unauthorized request is `NOT_RUN` with the boundary stated.
- Never invent source IDs, versions, locations, or quotations; mask sensitive sources.

## Delivery Checklist

- [ ] Answer version, source snapshot version and scope, claim list, and authorization boundary are fixed.
- [ ] Every claim has a supported/contradicted/no-evidence result and a source location.
- [ ] Every citation is checked against the claim it supports.
- [ ] Source quality, coverage, and abstention behavior are checked.
- [ ] The verdict matches evidence, with gaps and minimum corrections.
- [ ] Groundedness evaluation is not written as factual truth, release approval, or human sign-off.

## Common Pitfalls

- Judging `GROUNDED` because the answer happens to be correct.
- Treating a citation in the answer as proof of support.
- Reading "the source is silent" as "the source contradicts".
- Reviewing the answer's overall impression instead of each claim.
- Accepting a confident guess when the snapshot is insufficient.
- Treating groundedness evaluation as fact-checking, release approval, or sign-off.

## Best Practices

- Drive the review with a claim → source location → relation → citation support → verdict matrix.
- For every unsupported claim, give the minimum correction: add a source, narrow the scope, or abstain.
- Keep the source snapshot version and citation locations so a third party can reproduce the verdict from evidence.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/llm-groundedness-evaluation.md](prompts/llm-groundedness-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
