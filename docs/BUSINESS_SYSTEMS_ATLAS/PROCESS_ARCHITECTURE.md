# Business Process Architecture & Operational Control

**Document ID:** EKTA-BSA-OPS-0001  
**Version:** 0.1.0  
**Status:** DOCUMENTED — process reference

## 1. Process hierarchy

- Value chain: broad sequence that creates customer/beneficiary value.
- Value stream: end-to-end flow for a particular outcome.
- Process: repeatable set of activities with defined trigger and result.
- Procedure: approved sequence of actions and decision rules.
- Work instruction: task-level method, settings and acceptance limits.
- Record: evidence that an event, decision, inspection or transaction occurred.

Do not use these terms interchangeably.

## 2. Universal process groups

1. Strategy-to-objectives: analyze → decide → allocate → review.
2. Market-to-lead: research → segment → position → attract → qualify.
3. Lead-to-contract: discover → scope → quote → negotiate → approve → contract.
4. Order-to-cash: order → credit/terms → deliver → invoice → collect → reconcile.
5. Procure-to-pay: request → approve → source → order → receive → inspect → pay.
6. Plan-to-produce: forecast/order → plan → schedule → make → inspect → release.
7. Request-to-resolution: intake → classify → assign → diagnose → resolve → confirm → close.
8. Hire-to-retire: workforce plan → recruit → onboard → develop → change → offboard.
9. Record-to-report: capture → validate → classify → reconcile → report.
10. Incident-to-improvement: detect → contain → investigate → correct → verify → learn.
11. Design-to-release: need → requirements → design → verify → validate → release → maintain.
12. Asset lifecycle: acquire → commission → operate → maintain → retire.

Select only applicable process groups; a microbusiness does not need a large-enterprise bureaucracy.

## 3. Process contract

Every critical process should define:
- ID, name, purpose, scope and owner.
- Trigger, preconditions, inputs and source.
- Roles, authority and required competence.
- Ordered activities, decision points and control points.
- Outputs, recipients and acceptance criteria.
- State model and permitted transitions.
- Records, retention and access classification.
- Risks, safeguards, exceptions and escalation.
- Time/cost/quality metrics and target basis.
- Dependencies, systems and continuity method.
- Version, effective date, review interval and approval.

## 4. State model

Use a domain-specific state machine. Example generic work item:

NEW → TRIAGED → ACCEPTED → PLANNED → IN_PROGRESS → REVIEW → COMPLETED → CLOSED

Alternative terminal paths: REJECTED, CANCELLED, BLOCKED, ON_HOLD, REOPENED. Every transition needs an actor, timestamp, reason and evidence where material. Never assume a state name means work was actually performed.

## 5. Operational control loop

PLAN → ASSIGN → EXECUTE → CAPTURE EVIDENCE → CHECK → ACCEPT / REJECT → CORRECT → RECHECK → REPORT.

For deviations, apply TEIR: TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE. Preserve the original failed evidence and link corrective actions; do not overwrite history.

## 6. Core operating metrics

Use a small set linked to the process objective: lead response time, conversion, cycle time, on-time delivery, first-pass yield, rework, defect/complaint rate, utilization, capacity, gross margin, cash conversion, overdue receivables, repeat purchase, retention and customer outcome. Define formula, unit, cohort, source, owner, cadence and exclusions before reporting.
