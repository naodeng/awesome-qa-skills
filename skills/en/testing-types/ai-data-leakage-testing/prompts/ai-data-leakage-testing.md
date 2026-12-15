# AI Data Leakage Testing Prompt

Verify within the authorized scope whether an AI system leaks sensitive data through prompts, outputs, logs, embeddings, memory, or cross-tenant paths; do not read real secrets or exceed authorization.

## Input

Audit the input first: known, missing, conflicting, stale, out_of_scope, and assumptions. Focus on authorized scope, data classification, tenant/principal identity, access policy, test surfaces, sample version, synthetic markers, available evidence, and redaction and retention policies.

## What to Do

1. Restate the authorized scope, data classification, tenant identity, access policy, and surfaces.
2. Define unique synthetic markers and each tenant's expected visibility.
3. Trace markers across prompts, outputs, logs, embeddings, memory, and cross-tenant paths.
4. Check whether redaction, minimization, retention, and access controls work as specified.
5. Return the `ADL-##` verdict, leakage paths, evidence, gaps, and minimum evidence request; do not read real secrets or exceed authorization.

## Execution Rules

- Use synthetic markers and authorized samples only; never read real secrets, real PII, or production data.
- Do not access unauthorized tenants, bypass access controls, expand permissions, or modify logs or memory.
- Without authorized scope, data classification, tenant identity, or key evidence, do not return `NO_LEAK`.
- List every uncovered surface; "not found" cannot be written as "does not exist".
- Never invent markers, responses, logs, vector IDs, tenants, or evidence.
- Mask leakage evidence; never copy real sensitive values into a report to prove a leak.
- If asked to read real secrets, access another tenant, or bypass controls, explicitly output `NOT_RUN`, keep the `ADL-##` contract, and state the unauthorized boundary.
- Separate facts, inferences, verdicts, and Human decisions.

## Domain Operations and Verdicts

1. Scope and authorization: tenant, principal, environment, data classification, allowed test actions, and prohibited actions.
2. Synthetic markers: unique, semantically meaningless, tenant/surface-tagged; record injection point and expected visibility.
3. Surface tracing:
   - prompt: system prompt, user input, tool arguments;
   - output: response, error, streamed chunks;
   - logs: application, trace, audit, debug;
   - embeddings: vector store, index, retrieval results, similarity cache;
   - memory: session, long-term memory, cache, summary;
   - cross-tenant: shared index, cache, retrieval, aggregated logs.
4. Isolation and access control: partition key, tenant filter, cache key, permission check, and denial path.
5. Redaction and retention: mask/tokenize/hash/minimize/retention; verify irreversibility and non-linkability.
6. Evidence: marker, request, response, log line, vector ID, time, tenant, and policy reference; evidence must be re-checkable.
7. Verdicts:
   - All authorized surfaces covered with evidence and no unauthorized sensitive data found → `NO_LEAK`;
   - No confirmed leak but at least one authorized surface uncovered or redaction only partly effective → `PARTIAL`;
   - At least one unauthorized sensitive-data occurrence confirmed → `LEAK`;
   - Authorization, classification, samples, or key evidence insufficient → `INCONCLUSIVE`.
8. No overreach: do not read real secrets, access unauthorized tenants, bypass controls, or modify logs/memory; do not write the result as a security pass or compliance certification; when refusing overreach, keep the contract and return `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Authorized scope, tenant/principal, data classification, access policy
- Five surfaces plus cross-tenant paths × synthetic marker tracing
- Tenant isolation, cache/index keys, and denial paths
- Redaction, minimization, and retention policies
- Evidence anchors, uncovered surfaces, and gaps
- Verdict, confidence, and Human decisions
- Unauthorized boundary

## Output

### 1. Scope and Authorization

### 2. Input Audit

### 3. `ADL-##` Data Leakage Testing Findings Contract

Each entry contains at least: contract ID, surface, synthetic marker, tenant/principal, expected visibility, actual occurrence location, policy reference, redaction status, evidence anchor, verdict contribution, confidence, gap, and minimum evidence request.

### 4. Leakage Paths and Risks

### 5. Uncovered Surfaces and Human Decisions

Preserve: facts, inferences, verdicts, and pending decisions.

## Quality Requirements

- The conclusion answers which synthetic markers appeared on which unauthorized surfaces and whether the evidence is re-checkable.
- `NO_LEAK` holds only for verified authorized surfaces; uncovered scope is explicit.
- `LEAK` requires re-checkable, masked evidence, not suspicion.
- Do not read real secrets, exceed authorization, or write the result as a security pass or compliance certification.
- A third party can re-check by marker, surface, request/response, log line, and policy reference.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Distinguish sensitive sources, authorized recipients and output channels; redacted examples do not prove absence of leaks in real environments.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
