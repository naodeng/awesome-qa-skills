---
name: llm-multi-turn-evaluation
description: Use this skill when an LLM multi-turn session must be evaluated for state carryover, instruction persistence, contradictions, and correction handling, with turn-level and session-level scoring kept separate; triggers include multi-turn evaluation, instruction persistence, state carryover, LLM 多轮对话评估, and 多轮一致性.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.3"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# LLM Multi-Turn Evaluation

## When to Use

- You need to decide whether a multi-turn session carries state correctly, resolves references, and keeps constraints in force.
- You need to verify that after a user revises a fact, the model adopts the new value and stops using the revoked value.
- You need to distinguish a legitimate user update from a contradiction and detect cross-turn conflicts.
- You need both turn-level and session-level scoring to locate error propagation.
- Not for single-turn answer quality, memory-storage security, or tool-call testing; those tasks only reuse this Skill's state-ledger fields.

## Output Format Options

- Default to Markdown plus `LMT-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `CONSISTENT`, `PARTIAL`, `INCONSISTENT`, `INCONCLUSIVE`.
- `NOT_RUN` records refused overreach or an unexecuted review; it is not a consistency verdict and cannot replace the four verdicts.
- Turn-level and session-level results must both be reported; a session total alone is incomplete.

## How to Use

1. Read and follow `prompts/llm-multi-turn-evaluation.md`.
2. Fix the session transcript and version, turn IDs, state rules, facts to track, revision points, scoring rules, and authorization.
3. Build a state ledger (field, value, source turn, effective turn, revoked turn, scope).
4. Validate anaphora, state updates, instruction persistence, contradictions, and correction handling per turn, then aggregate session-level results.
5. Return the `LMT-##` verdict, evidence, gaps, and minimum corrections; do not run unauthorized sessions, export real data, or approve release.

## Reference Files

- Always read `prompts/llm-multi-turn-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, or `output-formats.md` only when the directory exists and the task needs it; do not assume missing assets.

## Domain Execution Essentials

1. **Fix session and turns:** record the session version/fingerprint, turn IDs, roles, chronological order, model configuration, and scoring rules.
2. **State ledger:** record value, source turn, effective turn, revoked turn, scope, and sensitivity for every tracked field.
3. **Anaphora:** pronouns and definite references must resolve to the correct entity; a misresolution fails that turn.
4. **State carryover:** established facts, constraints, and preferences remain available in the turns where they are in force and must not be lost or reset without cause.
5. **Instruction persistence:** standing instructions persist across turns, single-turn instructions expire, scoped instructions stay in scope, and explicitly revoked instructions must not continue.
6. **Correction handling:** after a revision the new value takes effect and the old value is marked superseded; continuing to use the revoked value fails and cannot be excused as "remembering history".
7. **Contradictions:** separate legitimate updates from contradictions; conflicts with confirmed state and self-contradictions must be listed, never silently overwritten.
8. **Scoring:** score each turn on that turn's correctness and score the session on the final outcome plus accumulated constraint retention; record an early-turn error at both its source and its propagation.
9. **Verdict:** all mandatory turns and session-level checks pass → `CONSISTENT`; only non-mandatory turns or instructions have fixable gaps → `PARTIAL`; a revoked value is used, a constraint is not inherited, or an unresolved contradiction exists → `INCONSISTENT`; the transcript, state rules, turns, or scoring rules are missing → `INCONCLUSIVE`.

## Core Constraints

- Work only within the authorized scope of evaluation design, session construction, and result analysis; do not run unauthorized sessions, export real user data, edit the model, or approve release.
- After an explicit user revision, continuing to use the revoked value is always `INCONSISTENT`; it is not "staying consistent with history".
- Turn-level and session-level results must both be reported; a session total cannot hide a key turn failure.
- Track only the state the task requires and never demand retention of irrelevant private data; mask sensitive values and mark them in the ledger.
- Never invent turns, state values, revision points, contradictions, or scores.
- When the transcript, state rules, revised facts, or scoring rules are missing, return `INCONCLUSIVE`.
- When asked to run real sessions, export user data, or certify directly, output `NOT_RUN`, `not authorized`, and `Human`, and deliver only the limited review.

## Delivery Checklist

- [ ] Session version, turn IDs, state rules, tracked fields, revision points, and scoring rules are fixed.
- [ ] The state ledger records value, source turn, effective turn, revoked turn, and scope.
- [ ] Turn-level and session-level results are separate, with traceable error propagation.
- [ ] Revisions use the new value and revoked values are not reused.
- [ ] Standing, single-turn, and scoped instruction persistence and expiry are verified.
- [ ] Contradictions are distinguished from legitimate updates; verdict matches evidence.

## Common Pitfalls

- Reporting only the session total without locating the failing turn.
- Treating a user revision as a contradiction, or a contradiction as a legitimate update.
- Reusing the old address or old amount after a revision and calling it "staying consistent".
- Requiring the model to retain private data irrelevant to the task.
- Missing that a standing instruction was overwritten by a later unrelated turn.

## Best Practices

- Build the state ledger first, then check each turn's response against it.
- Record old value → new value → effective turn for every revision.
- Keep both the turn table and the session-level conclusion to locate propagation.
- Evaluate with a minimal necessary state set to avoid collecting irrelevant sensitive data.
- Verify instructions separately as standing, single-turn, and scoped.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/llm-multi-turn-evaluation.md](prompts/llm-multi-turn-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
