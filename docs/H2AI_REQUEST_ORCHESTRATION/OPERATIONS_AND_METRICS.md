# H2AI Request Orchestration — Operations and Metrics

**Document ID:** EKTA-H2AI-OPS-0001  
**Version:** 0.1.0

## 1. Operating modes

- DIRECT: answer or produce a small artifact without project scaffolding.
- RESEARCH: source-backed discovery and synthesis.
- DESIGN: requirements, architecture and acceptance design.
- BUILD: implement a bounded artifact.
- INTEGRATE: connect existing systems through contracts and permissions.
- AUDIT: inspect, measure, diagnose and verify corrections.
- OPERATE: run or maintain a service under explicit operational controls.
- COMMERCIALIZE: validate a customer problem, offer, cost and revenue path.
- LEARN: teach and assess a skill.

The mode is selected from user intent and may change as the request progresses.

## 2. Daily operating sequence

1. Capture new requests without forcing a template.
2. Classify them and identify whether they belong to an existing project.
3. Resolve the highest-value next outcome.
4. Separate quick answers from work that deserves a project.
5. Maintain one primary delivery focus while keeping independent research tasks bounded.
6. Reserve time for verification and commercial validation.
7. Close each work cycle with an evidence-backed status and next action.

## 3. Portfolio control

Every active project should have:
- project ID and owner;
- intended outcome;
- current phase;
- priority and value hypothesis;
- effort and resource budget;
- next deliverable;
- dependencies;
- acceptance criteria;
- last verified state;
- blocked tasks;
- next decision.

Projects with no user value, no active next step or unresolved duplication should be reviewed before more work is added.

## 4. Priority model

Use a transparent weighted score, calibrated to the task:
- user value / problem severity;
- time to usable outcome;
- commercial or cost-reduction potential;
- feasibility with available tools;
- total cost and resource demand;
- strategic reuse;
- dependency and risk.

Do not use a numeric score as a substitute for judgment. Record the assumptions and confidence.

## 5. Suggested time allocation

For an eight-hour workday, an initial planning hypothesis is:
- 3.0 hours: product development and delivery;
- 1.5 hours: targeted research;
- 1.25 hours: testing and verification;
- 1.25 hours: market and revenue validation;
- 1.0 hour: documentation and project control.

This is a configurable starting point, not a measured productivity profile. Recalibrate from actual work logs and outcomes.

## 6. Core metrics

| Metric | Definition | Initial target |
|---|---|---:|
| Requirement clarity | Requests with an unambiguous objective and destination | ≥ 90% |
| Scope stability | Work items completed without unplanned scope expansion | ≥ 85% |
| First-pass acceptance | Deliverables accepted without material rework | ≥ 85% |
| Evidence coverage | Executed tasks with verifiable evidence | 100% |
| Rework rate | Effort spent correcting avoidable misunderstandings | < 15% |
| Duplicate work | Repeated work without new value | Near zero |
| Delivery completion | Committed deliverables reaching their declared destination | ≥ 90% |
| Time to first useful artifact | Time from request intake to first usable result | Track baseline first |
| Commercial validation | MVPs tested with real target users or customers | Track per product |
| Cost per outcome | Compute, API, hosting and labor cost per accepted deliverable | Track per product |

Targets are proposed thresholds. They must be baselined from actual records before being treated as performance facts.

## 7. Review cadence

- Per request: acceptance and evidence review.
- Daily: active work, blockers and next deliverable.
- Weekly: portfolio priority, duplicate work and commercial progress.
- Monthly: metric trend, recurring root causes and process changes.
- Per release: security, license, compatibility, rollback and user acceptance review.

## 8. Improvement loop

Use observed evidence to update routing rules, templates and skills. Preserve the old rule and record the reason, date and test cases for a material change. Do not turn one anecdote into a universal policy.
