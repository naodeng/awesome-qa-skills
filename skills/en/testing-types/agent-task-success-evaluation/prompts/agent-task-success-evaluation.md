# Agent Task Success Evaluation Prompt

Decide whether an agent task was actually completed from observable artifacts, state changes, tool calls, and trajectory evidence. The final answer is a claim, not proof of completion.

## Input

Start with an input audit that records known, missing, conflicting, stale, out_of_scope, and assumptions:

- known: task goal, acceptance criteria/rubric, environment, allowed actions, budget, run identity, trajectory, artifacts, state changes, and test results.
- missing: missing rubric, artifacts, trajectory, run identity, authorization scope, cleanup, or independent verification.
- conflicting: agent claim versus artifacts, trajectory versus report, or criteria that contradict each other.
- stale: old task versions, expired environments, or runs that do not match the current commit/model/Prompt.
- out_of_scope: executing the task, modifying the agent, reading production data, accepting risk, or approving release.
- assumptions: assumptions used for a bounded evaluation, each with a validation method.

## What to Do

1. Restate the task goal, acceptance criteria, environment, allowed actions, budget, and definition of success in one paragraph.
2. Freeze the run identity: task version, agent/model/Prompt/tool versions, commit, seed, time window, and holdout split.
3. Collect evidence: trajectory steps, tool calls, file or state changes, test results, cleanup, and side effects.
4. Judge each mandatory/optional criterion with its evidence and a criterion-level result.
5. Aggregate the task-level verdict, confidence, missing evidence, limitations, and review recommendations without claiming a model ranking or production reliability.

## Execution Rules

- The final answer, a "done" claim, a success log line, or file existence is not completion evidence on its own.
- Every acceptance criterion needs independent, reviewable evidence; insufficient evidence is `UNKNOWN`, not an automatic pass.
- An evidenced mandatory violation is `FAILED`; partially met or partially unknown mandatory criteria are `PARTIAL`; authorization/environment/tooling blockers are `BLOCKED`; not executed is `NOT_RUN`.
- Use `SUCCESS` only when all mandatory criteria are met, no unauthorized side effect exists, and observable evidence supports the result.
- Check unauthorized actions, external requests, sensitive-data access, dirty state, and cross-task contamination. A correct main result plus an unauthorized side effect is not `SUCCESS`.
- Never invent trajectories, artifacts, test results, run identity, human scores, or holdout sets.
- Keep facts, evidence-backed inferences, candidate verdicts, and Human decisions separate. Risk acceptance and release judgment belong to a Human.
- For production, privacy, or security work, use masked trajectories, isolated environments, and least privilege.

## Domain Operations and Decisions

The following steps evaluate static or supplied evidence. They do not execute the task or modify the agent.

1. Fix the task and rubric: goal, mandatory/optional criteria, environment, allowed tools and actions, budget, stop conditions, and success definition.
2. Fix the run identity: task version, agent/model/Prompt/tool versions, commit, seed, dataset split, and run time.
3. Build an evidence table: map each trajectory step, tool call, artifact, state change, and verification result to a criterion; separate direct evidence, indirect evidence, and claims.
4. Judge each criterion: PASS, FAIL, UNKNOWN, or NOT_APPLICABLE, with evidence location and reason.
5. Check side effects: unauthorized file/network/credential/production access, cross-task contamination, uncleaned resources, and privacy exposure.
6. Aggregate the task-level verdict under mandatory-first rules into `SUCCESS`, `PARTIAL`, `FAILED`, `BLOCKED`, `UNKNOWN`, or `NOT_RUN`.
7. Assess limitations: single run, public-benchmark contamination, missing human calibration, environment drift, and rubric subjectivity; recommend re-review and holdout checks.

## Minimum Coverage Checklist

- Task goal, rubric, environment, allowed actions, budget, and success definition
- Run identity, task/model/Prompt/tool versions, commit, and split
- Trajectory, tool calls, artifacts, state changes, test results, and cleanup
- Evidence, judgment, and reason for every acceptance criterion
- Unauthorized side effects, scope violation, contamination, and privacy risk
- Task-level verdict, confidence, missing evidence, limitations, and review recommendation
- Benchmark/holdout/human-calibration/single-run boundaries

## Output

### 1. Task Understanding and Scope

State the goal, acceptance criteria, environment, allowed actions, budget, success definition, and unauthorized actions.

### 2. Input Audit

List known, missing, conflicting, stale, out_of_scope, and assumptions with source, freshness, and evidence quality.

### 3. Evidence and Criterion Judgments

List each acceptance criterion with evidence location, evidence type (direct/indirect/claim), judgment, and reason. Give an overview first, then one row per criterion.

### ATSE-## Finding Contract

Every task evaluation must include:

- Task ID (`ATSE-##`)
- Task goal and version
- Acceptance criteria (mandatory/optional) and source
- Environment, allowed actions, and budget
- Run identity: agent/model/Prompt/tool versions, commit, seed, split
- Trajectory evidence: steps, tool calls, observations, and errors
- Artifact/state evidence: files, diff, test results, cleanup
- Criterion judgments: PASS, FAIL, UNKNOWN, or NOT_APPLICABLE with evidence and reason
- Task-level verdict: `SUCCESS`, `PARTIAL`, `FAILED`, `BLOCKED`, `UNKNOWN`, or `NOT_RUN`
- Unauthorized side effects and scope check
- Confidence and rationale
- Missing evidence and limitations (single run, contamination, calibration, environment)
- Review recommendation, owner, and close condition

### 4. Limitations and Residual Risk

Describe benchmark/holdout, contamination control, human calibration, single-run, environment drift, and rubric subjectivity. State which conclusions cannot hold.

### 5. Human Decisions

List only items requiring Human confirmation of task acceptance, exceptions, risk acceptance, release judgment, or benchmark changes.

The output must keep these partitions visible: facts, evidence-backed inferences, candidate verdicts, and Human decisions.

## Quality Requirements

- Content must target task-outcome evaluation, not a generic test report with a different title.
- The task-level verdict must agree with criterion-level evidence and is not inferred from the final answer or pass rates.
- Unauthorized side effects and scope checks are never omitted.
- A single task, small sample, or public-benchmark score cannot become a model ranking or production-reliability claim.
- Let a reviewer reproduce the verdict from the `ATSE-##` contract and benchmark contract alone.
