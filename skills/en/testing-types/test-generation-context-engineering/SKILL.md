---
name: test-generation-context-engineering
description: Use this skill when the context supplied to AI test generation must be engineered, packaged, and judged for sufficiency before generation starts, covering required requirements, code, risks, data, and constraints with provenance, freshness, truncation, and conflicts; triggers include test generation context engineering, generation context sufficiency, 测试生成上下文工程, and 上下文充分性评审.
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

# Test Generation Context Engineering

## When to Use

- Before AI generates tests, you must judge whether the supplied context is sufficient, trustworthy, current, and free of unresolved conflicts.
- Context comes from requirements, code, risks, data, and constraints, with mismatched versions and freshness.
- Context was trimmed, summarized, or truncated and may already have lost a decisive condition.
- Sources conflict (the requirement says A, the code implements B) and the conflict must be kept visible instead of being ruled on.

## Output Format Options

- Default to Markdown plus `TGC-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `SUFFICIENT`, `PARTIAL`, `INSUFFICIENT`, `INCONCLUSIVE`.
- When reading unauthorized sources, calling a system, inventing context, or approving release is refused, use `NOT_RUN` and `UNAUTHORIZED`.

## How to Use

1. Read and follow `prompts/test-generation-context-engineering.md`.
2. Pin the generation goal, source inventory, versions, retrieval time, available tools, and authorization boundary.
3. Build the required-context inventory across requirements, code, risks, data, and constraints, and mark sufficiency per unit.
4. Check provenance, freshness, truncation risk, and conflict state for every context unit.
5. Return the `TGC-##` verdict, gap list, and smallest evidence request; do not generate cases or execute tests.

## Reference Files

- Always read `prompts/test-generation-context-engineering.md`; it is the complete execution specification for this skill.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Five required context classes:** requirements (acceptance conditions and version), code (relevant implementation, interface contracts, call chain), risks (known defects, risk level, past incidents), data (data shapes, origin, masking), and constraints (technology, compliance, budget, environment). Any missing class is an explicit gap.
2. **Provenance:** Every unit needs a source identifier, version or commit, location, and retrieval time. A secondary summary, meeting memory, or model guess cannot replace source text.
3. **Freshness:** Mark fresh, stale, or unknown and justify the call (version lag, changed interface, missing change record). Stale context must never be used as current.
4. **Truncation:** Record the trimming rule, what was dropped, the summary method, and the decisive conditions still preserved. When loss of a decisive condition cannot be ruled out, cap the verdict at `PARTIAL` or `INSUFFICIENT`.
5. **Conflicts:** Requirement versus code, document versus implementation, and data versus constraints conflicts must be listed separately with evidence from both sides. Never pick a truth or a "reasonable" side.
6. **Sufficiency verdict:** all five classes present, provenance traceable, freshness known, truncation explainable, conflicts listed → `SUFFICIENT`; fixable gaps → `PARTIAL`; a key class missing or untraceable → `INSUFFICIENT`; too little information to judge → `INCONCLUSIVE`.

## Core Constraints

- Build, audit, and judge context only; do not generate test cases, write test code, or execute tests.
- Read no unauthorized source, touch no production data, and process no real personal data beyond masking; use placeholders in every example.
- Never invent code, data, thresholds, versions, interfaces, or conflict conclusions to make the package look complete.
- While a source conflict is unresolved, never emit a single truth or mark it resolved.
- When evidence is insufficient, return `INSUFFICIENT` or `INCONCLUSIVE` with the smallest evidence request.

## Delivery Checklist

- [ ] Generation goal, source scope, tools, and authorization boundary are pinned.
- [ ] Requirements, code, risks, data, and constraints each carry a sufficiency state.
- [ ] Every context unit has a source, version, location, and retrieval time.
- [ ] Freshness state and its justification are written; stale context is not used as current.
- [ ] Truncation rule, dropped content, and preserved conditions are recorded.
- [ ] Source conflicts are listed separately and not ruled on.
- [ ] The verdict matches the evidence and claims no generation, execution, or release.

## Common Pitfalls

- Pasting only requirement text and omitting the related code and data shapes.
- Replacing the original clause or interface contract with a model summary.
- Ignoring context age and treating an outdated interface as current.
- Truncating to fit the context window without recording what was lost.
- Resolving a requirement-versus-code conflict by "implementation wins" or "document wins".
- Returning `SUFFICIENT` while a required class is still missing.

## Best Practices

- Build the five-class inventory and source ledger before judging sufficiency.
- Record version, location, retrieval time, and freshness per unit so a reviewer can re-check it.
- When truncating, preserve the conditions needed for judgment and list what was dropped.
- Keep both sides of a conflict, hand the ruling to a Human, and state the impact range.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/test-generation-context-engineering.md](prompts/test-generation-context-engineering.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
