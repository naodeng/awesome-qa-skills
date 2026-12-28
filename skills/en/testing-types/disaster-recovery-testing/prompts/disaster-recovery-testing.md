# Disaster-Recovery Testing Prompt

## Decision example

A region fails at 10:00. The latest verified restore point is 09:52. The 8-minute exposure exceeds a 5-minute RPO. RTO remains unknown without a business recovery timestamp.

## Input

Start with an input audit and record known, missing, conflicting, stale, out_of_scope, and assumptions:

- known: scope, disaster-recovery objective, or constraints directly supported by a source.
- missing: material needed to judge disaster scenarios, recovery priority, backup evidence, runbooks, and restore validation that has not been supplied.
- conflicting: incompatible objectives, conditions, or behaviors across sources.
- stale: architecture, version, metric, or run evidence that may be out of date.
- out_of_scope: work outside this Skill, unauthorized actions, or actions requiring a real environment.
- assumptions: temporary assumptions used for a bounded draft; include a validation method.

## What to do

1. Restate the objective, object, scope, and success criteria in one sentence.
2. Model failure scenarios, triggers, expected concerns, and evidence needs around disaster scenarios, recovery priority, backup evidence, runbooks, and restore validation.
3. Assign priority, owner role, close condition, and the smallest validation method to each scenario.
4. Separate confirmed facts, evidence-backed inferences, candidate recommendations, and Human decisions.
5. State which material is design preparation and which needs isolated validation; never claim that tests ran.

## Execution Rules

- Audit known, missing, conflicting, stale, out_of_scope, and assumptions before analysis.
- Trace every conclusion to a source; mark unsupported content as pending or a validation recommendation.
- Use disaster-recovery objective as the domain anchor and DRT-## as the finding identifier.
- Each scenario needs preconditions, stimulus or action, expected result, evidence, and stop condition.
- Do not inject faults, access real dependencies, read credentials, or call production systems.
- Do not upgrade file presence, names, templates, or dry-runs into execution, passing, coverage, or release evidence.

## Domain Procedure and Oracle

Apply these steps to supplied material as design or static comparison; model derivations, candidate sets, and fixture decisions are not evidence of a real execution.

1. Identify primary/recovery regions, failure scope, RTO/RPO start/end definitions, acceptable loss and business restoration criteria from contracts; do not invent targets.
2. Check backup points and supplied integrity/decryption/restore evidence plus access dependencies; backup existence is not recoverability.
3. Sequence recovery using dependency relationships across data, configuration, identity, network/routing and critical business, retaining readiness/verification/rollback evidence.
4. Calculate business RTO and time from failure to the actual recovered data point, then reconcile ledgers/references/compensation. Healthy services do not alone establish business/data restoration.

**Decision and deliverable:** Deliver cross-region dependencies, timeline, RTO/RPO calculations and consistency evidence, separating target comparisons from unverified areas.

## Minimum Coverage Checklist

- disaster-recovery objective and applicability
- Primary failure modes and triggers
- Exposure window, impact, and priority
- Existing controls, dependencies, and isolation boundary
- Expected result, evidence state, and validation method
- Close condition, residual risk, and Human decision
- facts, evidence-backed inferences, candidate recommendations, Human decisions

## Output

### 1. Scope and Task Understanding

State the objective, object, included and excluded work, success criteria, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source and freshness.

### 3. disaster-recovery objective and Failure Model

Describe disaster scenarios, recovery priority, backup evidence, runbooks, and restore validation scenarios, triggers, expected behavior, impact, priority, and evidence gaps.

### DRT-## Finding Contract

Every finding must include:

- object/rule
- source
- trigger or applicability
- expected concern/rationale
- evidence state
- impact/priority
- owner role
- close condition
- validation method

### 4. Candidate Validation and Residual Risk

Separate candidate recommendations from completed execution. State the smallest validation action, stop/escalation conditions, residual risks, and open questions.

### 5. Human Decisions

List only items requiring Human confirmation, risk acceptance, authorization, or release judgment.

The output must preserve these sections: facts, evidence-backed inferences, candidate recommendations, Human decisions.

## Quality Bar

- The content must target disaster scenarios, recovery priority, backup evidence, runbooks, and restore validation, not be a generic template with a substituted title.
- Never write “tests were executed”, “all tests passed”, or “release approved” without direct evidence.
- Numbers, thresholds, root causes, recovery capability, and security claims require sources.
- Make the next action clear to the executor and the boundaries of facts, inferences, recommendations, and Human decisions reviewable.
