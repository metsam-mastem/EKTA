# Project Management and Control System (PMCS)

**Document ID:** EKTA-PMCS-README-0001  
**Project ID:** EKTA-PRJ-PMCS-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — implementation branch; exact-head CI pending  
**Canonical owner:** UPDS Project Core  
**Coordination adapter:** `orchestration/WORKSTREAMS.yml`

## Purpose

PMCS provides a repository-native control and evaluation model for EKTA projects and workstreams. It makes scope, ownership, dependencies, milestones, risks, decisions, deliverables, acceptance criteria, evidence, and lifecycle state inspectable and testable.

PMCS is an additive control layer. It does not create a second project registry or replace UPDS, workstream orchestration, YEKSOO, GitHub Issues/PRs, or existing subsystem registers.

## Canonical responsibility boundaries

| Capability | Canonical owner | PMCS relationship |
|---|---|---|
| Project charter, requirements, baseline, risks, decisions, changes, evidence | UPDS | Defines project-control fields and evaluation rules |
| Repository workstream queue, dependencies and parallel coordination | `orchestration/WORKSTREAMS.yml` | Consumes and cross-references; does not duplicate its queue |
| Policy, approvals, capability and execution control | YEKSOO / repository governance | Enforces explicit approval boundaries; PMCS cannot grant authority |
| Source code, issues, pull requests and CI execution | GitHub / Git | Reads exact revisions and observed workflow evidence |
| General engineering methods and taxonomy | EKTA Knowledge Core | Links to canonical knowledge; does not copy it |

## Control cycle

`Intake → Baseline → Plan → Authorize → Execute → Measure → Evaluate → Correct → Re-evaluate → Close`

Planning, authorization, execution, verification, validation, and acceptance are distinct states. A planned task is not an executed task; an executed task is not verified; a verified test is not project acceptance.

## Control dimensions

1. **Scope:** objectives, exclusions, requirements and change requests.
2. **Schedule:** milestones, target dates, dependencies and critical-path exposure.
3. **Ownership:** accountable owner, responsible contributors and approval authority.
4. **Delivery:** work packages, deliverables, acceptance criteria and completion evidence.
5. **Risk:** risk register, issues, assumptions, constraints and mitigations.
6. **Quality:** verification plan, validation criteria, defects and residual limitations.
7. **Configuration:** baseline revision, branch, PR, changed paths and release identity.
8. **Governance:** decision records, approvals, audit trail and escalation.
9. **Resources:** capacity, tooling, cost and external dependencies where evidence exists.

## Evaluation model

PMCS uses non-compensatory gates. Strong schedule performance cannot compensate for a failed safety, security, licensing, provenance, acceptance, or approval gate. No opaque aggregate score is used.

Each evaluation reports:
- gate identifier and dimension;
- expected condition;
- observed value and source;
- result: `PASS`, `FAIL`, `NOT RUN`, or `BLOCKED`;
- evidence reference and exact revision where applicable;
- deviation, corrective action, owner and re-evaluation requirement.

Project health is a vector of gate outcomes, not a single percentage. Delivery progress may be reported separately from quality or readiness and must state its denominator.

## Lifecycle and status semantics

Project lifecycle: `PROPOSED → APPROVED → BASELINED → ACTIVE → ON_HOLD / BLOCKED → REVIEW → CLOSED / CANCELLED`.

Work-item status: `BACKLOG → READY → IN_PROGRESS → REVIEW → DONE`, with `BLOCKED` as an explicit state.

Evidence outcome vocabulary: `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`.

Lifecycle state, implementation state, CI state, review state and acceptance state are independent dimensions. Do not infer one from another.

## Automation boundary

V0.1 provides a schema, a deterministic static evaluator, a record template and CI validation. It is read-only: it does not create or close issues, change milestones, assign people, approve baselines, merge PRs, deploy, execute arbitrary commands, or modify project records automatically.

## Acceptance criteria

- Project records validate against the versioned schema.
- Stable project IDs are unique within the evaluated registry.
- Required gates cannot silently pass without evidence.
- Failed, missing and blocked evidence remain visible as separate outcomes.
- The evaluator is deterministic and read-only.
- CI runs the validator and focused tests on the exact PR head.
- Existing UPDS, orchestration, YEKSOO and project records remain intact.
