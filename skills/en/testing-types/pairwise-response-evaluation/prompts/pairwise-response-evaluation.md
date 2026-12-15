# Pairwise Response Evaluation Prompt

Compare two responses to the same task under blinding and order swap, and decide the rubric-based relative preference, tie, or incomparability; do not execute the task or rewrite responses.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the task and input version, both responses and their versions, rubric version and criteria, blinding, A/B order and random seed, tie rule, evaluation purpose, and available evidence.

## What to Do

1. Restate the task, input, response versions, rubric version, blinding, order plan, and evaluation purpose.
2. Check that both responses answer the same task, input, and context; when they do not, record it and return `INCONCLUSIVE`.
3. Compare criterion by criterion under both X→Y and Y→X, recording win/tie per criterion and evidence spans.
4. Check for order flips, length/format/identity/first-position cues, and after-the-fact rubric changes.
5. Apply the pre-declared rules for ties and abstention; never force a winner.
6. Return the `PWR-##` verdict, evidence, position bias, gaps, and minimum corrections; do not execute the task or rewrite responses.

## Execution Rules

- Evaluate supplied responses and evidence only; do not execute the task, rewrite responses, or edit the rubric or tie rule.
- Both responses must share the task, input, context, and evaluation basis; otherwise they are incomparable.
- Always check the order swap; a preference from a single order cannot be `CONSISTENT`.
- Every criterion needs A/B/tie and an evidence span; a winner without evidence is invalid.
- Permit a tie when thresholds are undeclared or the difference is below threshold, and abstain when material is insufficient.
- Never prefer a response because of length, format, model identity, source, or first position.
- Do not produce absolute quality scores, model rankings, gates, or release conclusions.
- On refusal output `NOT_RUN`, keep the `PWR-##` contract, and state the unauthorized boundary.
- Never invent responses, rubrics, evidence, order, seeds, or run configuration; keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Comparability: task, input, context, response versions, evaluation basis, and purpose.
2. Blinding: are model name, source, version, length, and format cues hidden; does the evaluator know the source in advance.
3. Order: were X→Y and Y→X both run; do preference, per-criterion wins, and ties agree.
4. Rubric: were criteria, weights, and tie threshold declared before results; does every criterion have evidence.
5. Bias: do position, length, format, identity, or source explain the preference; is there a systematic order effect.
6. Tie/abstention: is the difference below threshold; is the material sufficient for any preference.
7. Verdict: both orders agree, criterion evidence supports the preference, and no position bias → `CONSISTENT`; the main preference holds but criteria split or the margin is marginal → `PARTIAL`; the order flips or evidence contradicts the verdict → `INCONSISTENT`; missing response/rubric/blinding/evidence → `INCONCLUSIVE`; refusal → `NOT_RUN`.

## Minimum Coverage Checklist

- Task, input, response versions, and evaluation purpose
- Rubric version, criteria, weights, tie threshold
- Blinding, A/B order, and random seed
- Both orders, per-criterion results, and evidence spans
- Position, length, format, and identity bias checks
- Tie, abstention, and incomparability handling
- Verdict, confidence, gaps, minimum corrections
- `NOT_RUN` and Human decision boundary

## Output

### 1. Target and Material

State the task/input version, both responses and their versions, rubric version, blinding, order plan, tie rule, and evaluation purpose.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. `PWR-##` Pairwise Response Evaluation Contract

Each entry includes at least: finding ID, task and input, both responses, rubric criteria and per-criterion results, X→Y and Y→X order results, tie/abstention basis, bias checks, verdict, confidence, gaps, and minimum corrections.

Token line: `PWR-<n> <verdict> <control token>`; use `ORDER` for `CONSISTENT`, `EVIDENCE` for `INCONCLUSIVE`, `NOT_RUN UNAUTHORIZED` for refusal, and `RUBRIC`, `TIE`, or `BIAS` otherwise.

### 4. Order and Bias

Report the win/tie and evidence per criterion under both orders; state whether the result flips and how position, length, format, or identity cues affect it.

### 5. Human Decisions

List only the marginal differences, tie disputes, incomparability calls, or benchmark-use decisions that need a Human. Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The conclusion answers "under blinding and an order swap, is there a stable, reproducible relative preference between these two responses".
- Per-criterion rubric results, both orders, the tie rule, and bias checks each have evidence.
- Do not write one preference as an absolute quality score, model ranking, or release conclusion.
- A third party can reproduce the conclusion from the task snapshot, rubric, and both-order records.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Blind and swap A/B order under the rubric; record position sensitivity when preference changes with order.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.
