# AI Production Trace Analysis Prompt

Turn masked, authorized production traces into an observable event chain, map trace evidence to the incident or quality claim, and return findings, gaps, and attribution limits; do not repair, replay writes, or reconstruct hidden reasoning.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on run/trace IDs, time window, sampling policy, model/configuration/prompt/tool versions, masking and authorization scope, the event chain, and task outcome.

## What to Do

1. Restate the analysis goal, claim under test, time window, authorization scope, and trace scope.
2. Check trace identity, versions, sampling, and masking; fix the boundary of observable evidence.
3. Reconstruct the event chain (input → retrieval/tool → model output → post-processing → task outcome), marking errors, retries, gaps, truncation, and out-of-order events.
4. Map each claim to supporting, contradicting, and missing evidence; assess completeness, causality, and attribution limits.
5. Return the `PTA-##` verdict, evidence, gaps, attribution limits, and minimum validation advice; do not repair or replay.

## Execution Rules

- Analyze authorized, masked traces only; do not repair production, replay write operations, access unauthorized data, or reconstruct personal information or hidden reasoning.
- Without key events, versions, sampling notes, or authorization the verdict cannot be `SUPPORTED`.
- Time correlation is not causation; one trace is not the population; unobserved events must be marked as gaps.
- Never invent spans, tool calls, errors, versions, timestamps, or root causes; cite the minimum necessary fields.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Identity and versions: run/trace ID, model, prompt, configuration, tools, knowledge/index version, time window.
2. Sampling: policy, sample size, inclusion/exclusion rules, bias, and representativeness.
3. Event chain: input, retrieval, tool calls, model output, post-processing, task outcome, errors, and retries.
4. Completeness: missing spans, truncation, out-of-order events, clock skew, async flushing, and masking placeholders.
5. Claim mapping: specific claim → supporting events → contradicting events → missing events → evidence strength.
6. Causality: time order, co-movement, alternative explanations, and the need for a control, replay, or reproduction.
7. Masking: masking state, field minimization, re-identification risk, and authorization scope.
8. Verdict: key events complete and direct evidence supports the specific claim → `SUPPORTED`; partial support needing a narrowed claim or more evidence → `PARTIAL`; evidence contradicts the claim → `UNSUPPORTED`; key events missing, contradictory, or authorization insufficient → `INCONCLUSIVE`.
9. Output: trace findings, gaps, attribution limits, validation/reproduction advice, and Human decisions; never write it as repaired or root cause confirmed.

## Minimum Coverage Checklist

- Claim, time window, authorization and masking scope
- run/trace identity, versions, sampling policy
- Event chain, tool calls, errors, retries, task outcome
- Completeness gaps, claim-evidence mapping, causality and attribution limits
- Verdict, confidence, gaps, minimum validation advice
- `NOT_RUN` and the Human boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `PTA-##` Trace Analysis Finding Contract

Each entry includes at least: finding ID, run/trace identity, versions and sampling, event chain, supporting evidence, contradicting evidence, missing events, claim, causality and attribution limits, verdict, confidence, and validation advice.

### 4. Evidence Chain and Attribution Limits

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The analysis states what the trace contains, what it can support, what it cannot support, and what is still missing.
- One trace, time correlation, or a missing event is never written as a root cause.
- Privacy, masking, and authorization boundaries are explicit.
- Conclusions are re-checkable by a third party from run IDs, event IDs, and timestamps.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Align inputs, tool calls and outputs by request ID; mark missing spans as gaps without inferring calls never occurred.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
