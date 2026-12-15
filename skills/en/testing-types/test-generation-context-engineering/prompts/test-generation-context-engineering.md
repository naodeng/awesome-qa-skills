# Test Generation Context Engineering Prompt

Before AI generates tests, build a context package with provenance, versions, freshness, truncation notes, and side-by-side conflicts, and judge whether it is sufficient to support generation. Generate no cases and execute no tests.

## Input

Start with an input audit that records known, missing, conflicting, stale, out_of_scope, and assumptions. Focus on the generation goal, requirements and acceptance conditions, relevant code and interfaces, risks and past defects, data shapes and origin, constraints, source versions, retrieval time, available tools, and authorization boundary.

## What to Do

1. Restate the generation goal, scope under test, source scope, success criteria, and unauthorized actions.
2. Build the required-context inventory across requirements, code, risks, data, and constraints.
3. Record source identifier, version or commit, location, retrieval time, and excerpt method for every context unit.
4. Mark freshness (fresh, stale, unknown) with the justification.
5. Record trimming and truncation rules, dropped content, summary method, and the decisive conditions still preserved.
6. List source conflicts separately with evidence from both sides and their impact range; rule on nothing.
7. Return the `TGC-##` verdict, gap list, and smallest evidence request; generate nothing, execute nothing.

## Execution Rules

- Build, audit, and judge context only; do not generate test cases, write test code, execute tests, or call the system under test.
- Every context unit needs a traceable source; a secondary summary or model guess cannot support a unit alone.
- If any key class of the five is missing, never return `SUFFICIENT`.
- When truncation cannot show what was lost, the verdict ceiling is `PARTIAL`.
- While a conflict is unresolved, emit no single truth; list evidence, impact, and the pending decision.
- Never invent code, interfaces, data, thresholds, versions, or conflicts; read no unauthorized source and process no real personal data beyond masking.
- Keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

The following steps audit supplied material only. They do not run the system under test and do not treat the context package as execution evidence.

1. Requirement context: goal, scope, acceptance conditions, business rules, version, and change record.
2. Code context: relevant implementation, interface contracts, call chain, configuration switches, with commit or version.
3. Risk context: known defects, past incidents, risk level, and source.
4. Data context: data shapes, volume, origin, masking method, and available samples.
5. Constraint context: technology stack, environments, permissions, compliance, budget, and time limits.
6. Source ledger: source identifier, location, version, retrieval time, excerpt method, and whether it is original text.
7. Freshness: fresh, stale, unknown, with justification.
8. Truncation: trimming rule, dropped content, summary method, preserved decisive conditions, and residual risk.
9. Conflicts: conflicting item, evidence from both sides, impact range, and the role that must rule.
10. Verdict: all five classes present, provenance traceable, freshness known, truncation explainable, conflicts listed → `SUFFICIENT`; fixable gaps → `PARTIAL`; key class missing or untraceable → `INSUFFICIENT`; insufficient information → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Generation goal, scope under test, authorization boundary
- Sufficiency of requirements, code, risks, data, and constraints
- Source, version, location, retrieval time, original text or summary
- Freshness state and justification
- Truncation rule, dropped content, preserved conditions
- Conflicts, evidence from both sides, pending ruling
- Verdict, gaps, smallest evidence request, Human decisions

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `TGC-##` Test Generation Context Engineering Finding Contract

Each entry includes at least: context ID, class (requirements, code, risks, data, constraints), source and version, location and retrieval time, original text or summary, freshness state, truncation note, conflict state, sufficiency state, impact range, verdict, gap, and smallest evidence request.

### 4. Conflict and Truncation Evidence

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers whether this context can support this generation, what is missing, and where the risk sits.
- Every context unit traces back to a source, version, and retrieval time.
- Truncated and stale context is never framed as complete or current.
- Conflicts keep evidence from both sides and are neither ruled on nor dropped.
- A third party can re-check the verdict from the five-class inventory, source ledger, and conflict record.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Record source, version and truncation for each context section; mark context insufficient when critical rules conflict or are missing.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
