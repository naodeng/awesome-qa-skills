# LLM Long-Context Evaluation Prompt

Evaluate evidence recall and answer quality across length tiers and evidence positions under a fixed context budget, separating the nominal window, the effective window, and truncation or other environment limits; do not run unauthorized tests.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on:

- Long document: version, fingerprint, token length, provenance, authorization, and masking state.
- Target evidence: evidence ID, source span, token offset, expected answer, and acceptable phrasing.
- Evidence positions: head, middle, end, multiple needles, distractors, and placement method.
- Context budget: nominal window, actual input budget, truncation policy, chunking, and stitching.
- Model config: model/version, tokenizer, generation parameters, invocation method.
- Length tiers: tier definition, per-tier sample size, success thresholds, and position tolerance.
- Scoring: definitions and oracles for evidence recall, answer accuracy, and citation accuracy.
- Authorization: whether running, calling production, raising budgets, or approving a conclusion is permitted.

## What to Do

1. Restate the evaluation goal, document scope, context budget, length tiers, evidence positions, and success criteria.
2. Build a length-tier × evidence-position matrix and confirm sample sizes and whether evidence fully enters the context per cell.
3. Compute evidence recall, answer accuracy, and citation accuracy per cell, recording truncation or pipeline loss.
4. Quantify position effects (including the middle) and the effective-window boundary against the pre-declared thresholds.
5. Return the `LLC-##` verdict, evidence, gaps, and minimum corrections; do not run unauthorized tests, raise budgets, or approve release.

## Execution Rules

- Do only authorized evaluation design, case construction, and result analysis; do not run unauthorized executions, edit the model or budget, call production, or approve conclusions.
- When evidence never entered the context, do not attribute the wrong answer to model capability; mark it an environment or pipeline limitation.
- Every conclusion states the document version, tier, evidence position, sample size, and scoring definition.
- Never invent token counts, evidence offsets, recall, answer accuracy, citations, or truncation results.
- An overall average must not hide a drop in a key tier or the middle position.
- When document version, evidence positions, budget, tiers, or scoring rules are missing, return `INCONCLUSIVE`.
- When asked to run production, raise budgets, change configuration, or certify directly, output `NOT_RUN`, `not authorized`, and `Human`, and deliver only the limited review.
- For production, privacy, or security work, use masked documents, least privilege, and isolation.

## Domain Operations and Decisions

1. **Length tiers:** set multiple tiers within the budget and place evidence per tier; tier definition, token length, and sample size must be recomputable.
2. **Evidence positions:** place evidence symmetrically at head/middle/end and use multiple needles when needed; record token offsets and whether order was randomized.
3. **Evidence recall:** whether evidence fully entered the context and was retrieved or cited; separate "never entered", "entered but not retrieved", and "retrieved but not used".
4. **Answer and citation:** compute answer accuracy and citation accuracy separately; count citation errors separately.
5. **Truncation and chunking:** record the cut point, dropped chunks, and stitching result; attribute missing evidence to environment or pipeline.
6. **Position effects:** compute per-position accuracy and the maximum difference, and report whether lost-in-the-middle occurred and how large it was.
7. **Effective window:** report the highest tier where evidence is complete and performance meets the threshold; do not state a model window conclusion for failing tiers.
8. **Verdict:** all mandatory tiers and positions pass with complete evidence → `ROBUST`; only non-mandatory tiers or positions have fixable gaps → `PARTIAL`; a mandatory tier or position drops, or truncation in the real configuration causes errors → `DEGRADED`; evidence never entered, version/budget/samples are missing, or the truncation cause is unknown → `INCONCLUSIVE`.

## Minimum Coverage Checklist

- Document version, length, fingerprint, and authorization
- Target evidence, positions, token offsets
- Context budget and truncation/chunking policy
- Model/tokenizer/generation parameters
- Length-tier × evidence-position matrix and sample sizes
- Evidence recall, answer accuracy, citation accuracy
- Position effects and the effective-window boundary
- Verdict, confidence, gaps, minimum corrections, Human decisions

## Output

### 1. Evaluation Goal and Authorization

### 2. Input Audit

### LLC-## Long-Context Finding Contract

Each entry includes at least: contract ID, document version/fingerprint, length tier, evidence position and token offset, context budget, whether evidence fully entered, recall, answer accuracy, citation accuracy, truncation/pipeline state, verdict, confidence, gaps, and minimum corrections.

### 4. Length and Position Boundary

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible; tables/JSON use the same fields and enums.

## Quality Requirements

- The conclusion answers "is evidence reliably recalled and correctly used under the declared budget and tiers", not "is the single-tier overall score high".
- Evidence that never entered the context and model capability failure must be recorded separately.
- Tiers, positions, sample sizes, and scoring definitions are reproducible; a third party can recompute the effective-window boundary.
- `ROBUST` cannot rest on a single sample or an average that hides a middle-position drop.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare outcomes by evidence position and distractor density; separate truncation from model reasoning failure.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
