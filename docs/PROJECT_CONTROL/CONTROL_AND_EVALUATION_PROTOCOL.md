# PMCS Control and Evaluation Protocol

**Document ID:** EKTA-PMCS-PRO-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Control record

Every managed project record identifies:
- immutable project ID and title;
- owning project/document system;
- lifecycle state and priority;
- accountable owner and approval authority;
- scope, exclusions and baseline revision;
- work packages and dependencies;
- milestones and deliverables;
- risks, issues, assumptions and constraints;
- acceptance gates and evidence references;
- current evaluation snapshot and next review date.

Detailed requirements, decisions, risks and evidence should remain in their designated UPDS records. A project record references them by stable ID instead of duplicating their contents.

## 2. Baseline control

A baseline is an explicit approved snapshot of scope, requirements, schedule and configuration. It records the exact Git commit or immutable artifact revision, approval identity, timestamp and change rationale. Any change after baseline requires a change record and impact assessment.

No branch name alone is a sufficient immutable baseline identifier.

## 3. Work decomposition and dependency control

A work package must have a stable ID, objective, owner, dependency IDs, deliverables, acceptance criteria, target dates and evidence location. Dependency cycles are invalid. A blocked dependency propagates a visible blocker to dependent work packages; it does not silently rewrite their status.

GitHub issues and PRs may be referenced as execution records. They are not substitutes for project acceptance criteria.

## 4. Milestone control

Milestones define an observable outcome, due date, predecessor dependencies, accountable owner and completion evidence. A milestone is complete only when its acceptance gates pass. A closed issue or merged PR is supporting evidence, not sufficient project-level acceptance by itself.

## 5. Risk and issue control

Each risk records cause, event, consequence, likelihood scale, impact scale, response, owner, review date and residual exposure. Each issue records observed deviation, severity, affected baseline, containment, corrective action and closure evidence. Risk scores are prioritization aids, not proof of safety or acceptability.

## 6. Evaluation gates

The evaluator must check the following independently:

| Gate | PASS condition | Non-PASS handling |
|---|---|---|
| Identity | Stable project identity exists and is unique | FAIL |
| Baseline | Baseline revision and approval evidence exist where required | NOT RUN / BLOCKED |
| Scope | Objective, exclusions and acceptance criteria are defined | FAIL |
| Ownership | Accountable owner and approval authority are explicit | FAIL |
| Dependencies | All referenced dependencies exist and graph is acyclic | FAIL |
| Delivery | Required deliverables have acceptance evidence | NOT RUN / BLOCKED |
| Quality | Required verification/validation evidence is present and passing | NOT RUN / FAIL |
| Risk | High/critical open risks have approved treatment or explicit acceptance | BLOCKED |
| Governance | Required decisions and approvals are traceable | BLOCKED |
| Configuration | Evaluated commit/revision is immutable and recorded | NOT RUN |

The static V0.1 evaluator validates record structure, identity, dependency integrity and evidence presence/status. It does not judge engineering correctness, risk acceptability, legal compliance, source truth, or the quality of an evidence artifact.

## 7. Evidence requirements

An evidence item must include a stable reference, evidence type, observed outcome, exact revision or artifact identity, execution date and producer where applicable. A URL without an inspected result is a locator, not proof. A CI pass applies only to the exact commit and jobs actually observed.

## 8. TEIR corrective loop

1. Test the stated acceptance criteria.
2. Evaluate observed results against the baseline.
3. Identify and classify deviations.
4. Assign a corrective action, owner and due date.
5. Retest the affected criteria and regression set.
6. Re-evaluate all impacted gates and preserve prior results.

A corrective action is not closed by a status edit; it requires closure evidence and re-evaluation.

## 9. Review cadence and escalation

Review cadence is project-defined and recorded. Escalate immediately for safety/security incidents, license or provenance uncertainty, baseline integrity loss, critical dependency failure, unapproved scope changes, or evidence falsification. Escalation does not authorize an otherwise prohibited action.

## 10. Decision and approval boundaries

AI or automation may draft plans, summarize evidence, detect inconsistencies and recommend corrective actions. Only an authorized human may approve project baselines, accept residual critical risk, approve safety/security decisions, authorize external spending, or approve merge/release/deployment actions.
