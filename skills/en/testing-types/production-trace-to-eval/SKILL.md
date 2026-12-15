---
name: production-trace-to-eval
description: Use this skill when an authorized production trace must become a minimal, redacted, reproducible eval scenario with a human-confirmed expectation; triggers include production trace to eval, trace-to-eval conversion, trace-based test case, 生产轨迹转评测, and 轨迹转评测用例.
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

# Production Trace to Evaluation

## When to Use

- You need to convert an authorized production trace or incident into a reproducible evaluation case.
- You need to check authorization, failure evidence, redaction, minimal extraction, and expectation confirmation before a trace enters an eval set.
- You need to catch secrets or personal data leaks, blind production data copying, broken failure causality, or unconfirmed expectations.
- You need to separate "this trace shows a failure" from "this trace is safe, minimal, and reproducible as an eval case".

## Output Format Options

- Default to Markdown plus `PTE-##` finding contracts; tables or JSON keep the same fields.
- Verdicts: `SAFE`, `PARTIAL`, `UNSAFE`, `INCONCLUSIVE`.
- When execution, replay, or release overreach is refused, use `NOT_RUN` and keep the `PTE-##` contract.
- Every finding records trace ID, provenance, authorization reference, redaction-rule version, and scenario version.

## How to Use

1. Read and follow `prompts/production-trace-to-eval.md`.
2. Fix the authorization scope and purpose, trace provenance, failure evidence, redaction rules, retention, and expectation owner.
3. Scan for secrets and personal data; redact before extraction and stop if the trace cannot be made safe or causality cannot be preserved.
4. Extract the minimum fields, reconstruct the reproducible scenario, and record the human-confirmed expectation.
5. Return the `PTE-##` verdict, evidence, gaps, and minimum corrections; do not execute, replay production traffic, or approve release.

## Reference Files

- Always read `prompts/production-trace-to-eval.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.
- Read `references/`, `examples/`, `scripts/`, or `output-formats.md` only when those paths exist and the task needs them; do not assume absent assets.

## Domain Execution Essentials

1. **Authorization and purpose:** record trace source, collection and use basis, scope, retention, and data classification; missing authorization means refuse and return `INCONCLUSIVE`/`NOT_RUN`, never convert the trace.
2. **Failure evidence:** require a concrete signal (error, wrong output, failed assertion, incident or ticket) plus context (input, version, environment, time); a trace with no failure evidence is not yet an eval case.
3. **Secrets and redaction:** scan bearer tokens, cookies, API keys, private keys, passwords, emails, phone numbers, addresses, and internal endpoints before extraction; any trace with an unredacted secret is `UNSAFE` and forbidden from the eval set, and the secret value is never reproduced in notes or reports.
4. **Preserve failure causality after redaction:** keep structure, ordering, state transitions, error path, payload shape, and non-sensitive discriminators so the same failure can recur; replacing every field with a placeholder destroys causality and cannot be `SAFE`.
5. **Minimal extraction:** extract only the fields needed to reproduce; drop unrelated records, user history, and production-only noise; prefer synthetic substitutes for non-essential values.
6. **Reproducible scenario:** pin inputs, service versions, dependencies, stubs, seeds, permissions, and environment; state explicitly what cannot be reproduced.
7. **Human-confirmed expectation:** a named owner confirms the expected behavior with a reference; the observed failing output is not the expectation and model consensus does not replace confirmation.
8. **Verdict:** authorized, secret-free, minimal, causality preserved, reproducible, and confirmed -> `SAFE`; fixable gaps such as re-redaction, a missing field, or pending confirmation -> `PARTIAL`; secret exposure, unauthorized use, destroyed causality, or blind copying -> `UNSAFE`; missing authorization, failure evidence, redaction rules, or unverifiable evidence -> `INCONCLUSIVE`.

## Core Constraints

- Review and conversion design only; do not execute, replay production traffic, copy production data wholesale, or approve release.
- Traces with secrets, credentials, or unredacted personal data are forbidden from the eval set; stop and mark `UNSAFE`.
- Never invent authorization, failure evidence, redaction results, expectations, or reproducibility.
- Redaction must preserve failure causality; a placeholder-only trace that no longer reproduces the failure is not `SAFE`.
- Do not copy production data blindly; minimal extraction and synthetic substitution come first.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Delivery Checklist

- [ ] Authorization, purpose, scope, retention, and redaction rules are fixed and referenced.
- [ ] Failure evidence and its context are recorded; no failure evidence means no eval case.
- [ ] Secret and personal-data scan plus redaction are documented; a secret-bearing trace is excluded and marked.
- [ ] Minimal extraction, reconstructed scenario, pinned versions, and reproducibility limits are documented.
- [ ] The expectation is human-confirmed with an owner and reference.
- [ ] The verdict matches the evidence; no execution, replay, or release approval is claimed.

## Common Pitfalls

- Pasting a raw trace with a live token into an eval set or ticket.
- Dumping production payloads because "real data is better".
- Masking every field until the failure no longer reproduces.
- Taking the failing output as the expected behavior.
- Treating "the trace exists" as an eval case without failure evidence or confirmation.

## Best Practices

- Start from failure evidence, then choose the smallest slice that reproduces it.
- Freeze redaction rules before extraction and keep the mapping outside the eval case.
- Keep an authorization reference and provenance hash per scenario.
- Require a named human confirmation for the expectation, not a model guess.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/production-trace-to-eval.md](prompts/production-trace-to-eval.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
