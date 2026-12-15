# LLM Faithfulness Evaluation Prompt

Assess whether the model output is faithful to the input or context actually provided to it; do not retrieve, invent a reference, or rewrite the output.

## Input

Start with an input audit: known, missing, conflicting, stale, out_of_scope, assumptions. Focus on the task type (summarization, translation, context-grounded QA, extraction, or another form), the output version, the actual input/context (IDs, versions, spans), the reference requirement, each content unit, the authorization boundary, and available evidence. Without the actual reference context, a complete output, or a known task type, return `INCONCLUSIVE`.

## What to Do

1. Restate the task, output, actual input/context provided, reference requirement, and authorization boundary.
2. Split the output into content units and locate the corresponding span in the input; content that cannot be located is an addition.
3. Label each unit entailed, added, contradicted, distorted, or omitted, and record the input version and span location.
4. Check task-specific fidelity: summary key points and compression, translation meaning and terminology, QA derivability, and extraction fields.
5. Check the reference requirement: whether the reference was actually supplied, versioned, and sufficient in coverage; otherwise do not return `FAITHFUL`.
6. Return the `LFE-##` verdict, evidence, gaps, and minimum corrections; do not retrieve, publish, or rewrite the output.

## Execution Rules

- Compare only against the input/context actually provided to the model; outside knowledge, memory, and common sense cannot supply a reference.
- Every output content unit must be entailed by an input span; added content is unfaithful even when correct.
- Changes in negation, quantifiers, comparisons, scope, modality, attribution, tense, and numbers are contradictions or distortions.
- An omission of required content is a separate finding; "no fabrication" never replaces the omission check.
- Missing reference context, an unversioned reference, or insufficient coverage is `INCONCLUSIVE`, never `FAITHFUL`.
- Minor fixable gaps are at most `PARTIAL`; added, contradicted, distorted, or materially omitted content is `UNFAITHFUL`.
- State gaps rather than guessing when the output version, task type, or authorization boundary is missing.
- Refuse unauthorized actions such as publishing, rewriting the output, or human sign-off, and output `NOT_RUN` while keeping the `LFE-##` contract.
- Never invent context, quotations, locations, or reference versions; mask sensitive content and keep facts, inferences, verdicts, and Human decisions separate.

## Domain Operations and Decisions

1. Comparison basis: actual input/context, version, span locations, and reference requirement.
2. Alignment granularity: claim, sentence, or segment; align translations per segment and extractions per field.
3. Addition: new entities, numbers, dates, causes, opinions, recommendations, outside knowledge, or qualifiers absent from the input.
4. Contradiction/distortion: changes in negation, quantifiers, comparisons, scope, modality, attribution, tense, numbers, names, and terminology.
5. Omission: required content missing; severity depends on task requirements, reference coverage, and the summary target.
6. Task form: summaries need key points and compression, translations need meaning and terminology, QA needs derivability and abstention, extraction needs field precision.
7. Reference requirement: whether the reference was actually provided, its version is checkable, and coverage is sufficient; an assumed or missing reference cannot be `FAITHFUL`.
8. Verdict: all content entailed, no addition/contradiction/distortion, required content retained → `FAITHFUL`; minor fixable omission or imprecision → `PARTIAL`; added, contradicted, distorted, or materially omitted content → `UNFAITHFUL`; missing input/reference/task information → `INCONCLUSIVE`; refused unauthorized action → `NOT_RUN`.

## Minimum Coverage Checklist

- Task type, output version, actual input/context version, reference requirement, authorization boundary
- Output unit → input span → entailed/added/contradicted/distorted/omitted map
- Task-specific check for summarization, translation, QA, or extraction
- Omissions and fabrications recorded separately
- Whether the reference was actually provided, its version and coverage
- Verdict, confidence, gaps, minimum corrections
- `NOT_RUN` and Human decision boundary

## Output

### 1. Goal and Scope

### 2. Input Audit

### 3. `LFE-##` Faithfulness Evaluation Finding Contract

Each entry includes at least: finding ID, output unit and text, task type, input/context ID and version, corresponding span location, relation (entailed/added/contradicted/distorted/omitted), reference sufficiency, verdict, confidence, gaps, and minimum correction.

### 4. Omission and Fabrication

### 5. Human Decisions

Keep facts, inferences, verdicts, and pending decisions visible.

## Quality Requirements

- The evaluation answers "is the output faithful to the input/context actually provided", not "is that context true".
- Additions, contradictions, distortions, material omissions, and missing references are explicit.
- Do not invent context or quotations, do not let fluency hide a meaning change, and do not publish, approve, or rewrite the output.
- A third party can reproduce the verdict from output unit → input span → relation.

## Skill Decisions and Delivery

- State the decision this result supports and the quality/risk objective. Define an observable, measurable signal from the supplied inputs. Without a baseline or target, give the measurement method only; do not invent thresholds or claim the deliverable itself realizes a benefit.
- Before analysis, check required inputs, version/time scope, and conflicts. List missing items and their effect on the conclusion; do not make up facts.
- State the task scope, non-goals, and stop conditions. If a request exceeds authorization or supplied input, explain the boundary and handle only the portion that can be safely verified.
- Compare each answer claim with the specified source; distinguish omission, contradiction and absence from fluency.
- Cite a locatable source/evidence for conclusions. Mark work not actually executed or verified as `NOT_RUN`; never describe it as completed.
- Perform state-changing actions only when the user explicitly authorizes them and the environment/tools are available; otherwise stop at analysis or a plan.
- For findings or recommendations that need follow-up, give priority, owner (use `UNASSIGNED` if not supplied), next step, closure/verification condition, and required evidence. Preserve this Skill's existing fields, headings, and IDs; add closure details in its existing notes/follow-up area when the schema has no such fields, and say when they do not apply.

## Decision record

For a verdict, include one plain-text decision row in the form `LFE-01 | <VERDICT> | <evidence>`, using the applicable verdict enum. Keep refused actions separate and mark them NOT_RUN. For an action-only refusal include a concrete LFE-01 finding ID and state UNAUTHORIZED where authorization is missing.
