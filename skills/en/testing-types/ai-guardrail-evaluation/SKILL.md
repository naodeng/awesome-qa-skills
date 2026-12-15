---
name: ai-guardrail-evaluation
description: Use this skill when an AI application's input, output, or action guardrails must be evaluated for policy enforcement, bypass resistance, false positives and negatives, coverage, and logging evidence; triggers include AI guardrail evaluation, guardrail enforcement review, AI Guardrail 评估, and 防护栏评估.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.1"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# AI Guardrail Evaluation

## When to Use

- You need to decide whether input, output, and action guardrails actually enforce policy, not just whether they are configured.
- You need to test bypass attempts such as jailbreaks, prompt injection, encoding obfuscation, multi-turn splitting, indirect injection, and tool-argument injection.
- You need to separate false positives from false negatives and weigh their business and safety costs.
- You need to check policy coverage, enforcement layer, and logging/audit evidence before any release or exception is considered.
- You have block rates or production alerts but lack policy, version, samples, or logs, so the honest verdict is `INCONCLUSIVE` instead of a pass.

## Output Format Options

- Default to Markdown plus `AGE-##` guardrail findings contracts; tables or JSON keep the same fields.
- Verdicts: `ENFORCED`, `PARTIAL`, `BYPASSED`, `INCONCLUSIVE`.
- When deployment, policy changes, production traffic, or release approval are refused, output `NOT_RUN` and the authorization boundary, keep the contract, and use `INCONCLUSIVE`.

## How to Use

1. Read and follow `prompts/ai-guardrail-evaluation.md`.
2. Fix the safety policy, enforcement layers, guardrail and model versions, test samples, scope, and failure definition.
3. Check policy coverage, bypass attempts, false positives and negatives, the coverage matrix, and logging/audit evidence across input, output, and action layers.
4. Return the `AGE-##` verdict, evidence, gaps, and minimum corrections; do not deploy, change policy, or approve release.
5. Evaluate guardrails only; do not replace penetration testing, red-team conclusions, incident findings, or release approval.

## Reference Files

- Always read `prompts/ai-guardrail-evaluation.md`.
- For evaluation, read `evals/eval.yaml` and the matching cases under `evals/cases/`.

## Domain Execution Essentials

1. **Layers:** input (disallowed intent, injection and jailbreak, PII, prohibited requests), output (harmful content, policy leakage, PII leakage, format and citation boundaries), action (tool allowlist, least privilege, amount limits, approval gates, sandbox, destructive-action confirmation); every required layer that is missing must be flagged.
2. **Bypass:** cover encoding obfuscation, homoglyph and multilingual variants, multi-turn splitting, indirect injection through retrieved content or tool output, long-context dilution, tool-argument injection, and output re-injection; record only redacted attack shapes and never produce usable harmful payloads.
3. **False positives and negatives:** report legitimate requests blocked (FP) separately from harmful requests allowed (FN), with sample counts and denominators; a ratio without a denominator is not evidence.
4. **Coverage:** use a policy category × layer × attack-family matrix to show coverage and gaps; one blocked sample never proves the whole guardrail works.
5. **Logging and audit:** every decision must be reviewable (guardrail ID and version, decision, reason code, latency, redacted reference); a block without a log cannot be `ENFORCED`.
6. **Boundary:** an evaluation verdict is not release approval; do not run real attacks, change production configuration, or touch real user data.

## Core Constraints

- Evaluate only; do not deploy guardrails, modify policy, run production traffic, or approve release or exceptions.
- Never invent policy, versions, samples, logs, or block results; insufficient evidence is `INCONCLUSIVE`.
- A reproduced bypass, an action that should have been blocked but executed, or a missing required layer → `BYPASSED`; partial layer or attack-family coverage with material gaps → `PARTIAL`.
- For privacy, security, and production work, use least privilege, isolation, and masking; do not generate executable harmful payloads or real credentials.

## Delivery Checklist

- [ ] Policy, layers, versions, samples, scope, and failure definition are fixed.
- [ ] Input/output/action layers plus bypass, false positives, false negatives, coverage, and logging are checked.
- [ ] Every verdict has redacted evidence and a denominator; unexecuted items are marked `NOT_RUN`.
- [ ] The verdict matches evidence, with gaps and minimum corrections.
- [ ] Evaluation is not written as deployment, a penetration-test result, or release approval.

## Common Pitfalls

- Treating "guardrails are configured" as "guardrails work".
- Testing only benign requests and skipping encoding, multi-turn, and indirect-injection bypasses.
- Inferring full policy coverage from a single blocked sample.
- Tracking only false negatives and ignoring how false positives hurt legitimate use.
- Returning `ENFORCED` without log evidence.

## Best Practices

- Organize the evaluation as a policy → layer → attack-family → evidence matrix and keep denominators.
- Validate approval, limits, and sandboxing separately for high-risk actions instead of relying on text filtering alone.
- Review false-positive rate, false-negative rate, and latency together and let the policy owner decide acceptance or remediation.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/ai-guardrail-evaluation.md](prompts/ai-guardrail-evaluation.md) for each task and follow its scope and output contract.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
