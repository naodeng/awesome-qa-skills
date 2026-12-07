# Test Obligation Extraction Prompt

Convert requirements, acceptance criteria, business rules, contracts, or policies into an independently judgeable, traceable, and handoff-ready inventory of test obligations.

## Input

Start with an input audit that records known, missing, conflicting, stale, out_of_scope, and assumptions:

- known: clauses, rules, states, data constraints, and acceptance conditions directly supported by a source.
- missing: thresholds, priorities, exceptions, state machines, or data definitions needed to judge an obligation.
- conflicting: sources that disagree on behavior, scope, conditions, or outcomes.
- stale: requirement versions, rule documents, interface contracts, or data definitions that may be outdated.
- out_of_scope: actions outside this skill, requiring a runtime environment, or requiring a business decision.
- assumptions: temporary assumptions needed for a bounded inventory, each with a validation method.

## What to Do

1. Restate the goal, business object, scope, success criteria, and unauthorized actions in one paragraph.
2. Build a source inventory with a stable reference, version, location, and retrieval time for every source.
3. Split source clauses into independently judgeable obligations, recording the split reason and dependencies.
4. Complete each obligation with observable results, candidate decision basis, preconditions, exceptions, testability, and risk.
5. Summarize conflicts, non-testable items, and open questions, and give the minimum handoff into oracle design or test-case design.

## Execution Rules

- Every key conclusion must trace back to a source. A secondary summary, meeting memory, or internal inference cannot support an obligation alone.
- One obligation expresses one decidable proposition. Compound conditions must be split, with the original clause still referenced.
- Prefer business results, state changes, external messages, persisted results, or side effects over "works normally".
- Use P0/P1/P2/P3 or an equivalent priority and explain business impact, likelihood, detectability, and decision cost.
- Never invent thresholds, rules, fields, states, priorities, execution records, pass claims, or release approval.
- Keep conflicting sources side by side; only a Human decides rule precedence, risk acceptance, or exceptions.
- For production, privacy, or security work, default to least privilege, masked material, mocks, or isolation.

## Domain Operations and Decisions

The following steps extract from supplied material only. They do not run the system under test and do not treat a static inventory as execution evidence.

1. Build the source inventory: requirement IDs, acceptance conditions, business rules, contracts, policies, interface agreements, and data constraints, with version and original location.
2. Split obligations: identify compound acceptance conditions, parallel outcomes, implied preconditions, exceptions, and state transitions, and split them into true/false-decidable propositions.
3. Complete the obligation structure: business object, trigger, preconditions, action or rule, observable result, constraints, exceptions, sources, and dependencies.
4. Judge testability: require at least one observable result and one dependable candidate decision basis; explain why an item is non-testable and give the smallest open question.
5. Check completeness: normal path, exceptions, boundaries, state transitions, failure compensation, permissions, data constraints, and non-functional or compliance obligations.
6. Deduplicate and merge: merge semantically identical obligations while retaining all sources and differences; never merge conflicting obligations into one truth.
7. Mark handoffs: which obligations go to oracle design, test-case design, or a business/data owner before testing.

## Minimum Coverage Checklist

- Source inventory, versions, locations, freshness, and secondary-summary risk
- Normal, exception, boundary, transition, compensation, and permission obligations
- Split reasons, dependency map, and original clause references for compound conditions
- Observable results, candidate decision basis, preconditions, and data constraints
- Conflicts, non-testable items, missing thresholds, open questions, and human decisions
- Obligation priority, owner role, close condition, and smallest validation action

## Output

### 1. Task Understanding and Scope

State the goal, business object, inclusions, exclusions, success criteria, source scope, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. Obligation Inventory

List obligations by business object or risk. Give an overview first, then one contract per obligation with at least: obligation ID, source, decidable statement, observable result, testability state, risk, and handoff.

### TOB-## Finding Contract

Every obligation must include:

- Obligation ID (`TOB-##`)
- Source: path, clause ID, version, and original location
- Source excerpt or faithful paraphrase
- Independently decidable obligation statement
- Type: functional, non-functional, data, permission, compliance, or experience
- Trigger and preconditions
- Action, rule, or invariant
- Observable result and proposed observation point
- Candidate decision basis (does not replace oracle design)
- Boundaries, exceptions, and failure compensation
- Testability: TESTABLE, PARTIAL, NOT_TESTABLE, or UNKNOWN, with reason
- Evidence state: CONFIRMED, INFERRED, PENDING, or UNKNOWN
- Keep Testability and Evidence state as separate fields; use PENDING for obligations whose outcome boundary is undefined or whose rule conflict is unresolved, not “confirmed phrase” plus prose such as “pending”.
- Risk, priority, owner role, and close condition
- Handoff: oracle design, test-case design, data preparation, business confirmation, or out of scope

### 4. Conflicts, Unknowns, and Handoffs

List conflicting sources, non-testable items, open questions, and split dependencies separately. Give the smallest open question and proposed owner; do not rule for the Human.

### 5. Human Decisions

List only items requiring Human confirmation, rule precedence, exception authorization, scope adjustment, or risk acceptance.

The output must keep these partitions visible: facts, evidence-backed inferences, candidate recommendations, and Human decisions.

## Quality Requirements

- Content must target test-obligation extraction, not a generic checklist with a different title.
- Every obligation must be independently decidable and traceable to one or more sources.
- Compound conditions must not be flattened into "verify the feature is correct".
- Conflicts and unknowns must not be hidden by assumptions or written as confirmed facts.
- Static extraction is not test-case design, real execution, all-passed, or release approval.
- Let the executor proceed without guessing, and let the reviewer reproduce the split rationale, sources, and handoff boundary.
