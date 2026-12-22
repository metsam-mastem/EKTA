# USEF Engineering Playbook

This playbook is the repeatable procedure for turning a request into an engineered case. Tailor depth to risk and scale; do not omit traceability or evidence.

## Phase 0 — Intake and classification

Capture the request verbatim, intended outcome, sponsor, users, target entity types, urgency, location/jurisdiction where relevant, budget, available resources, constraints, existing assets and authorization boundaries.

Classify the target as one or more of: technical system, organization, enterprise/business, startup/venture, product, service, project/program, platform or ecosystem. Record what it is not.

**Exit:** bounded case identity, initial scope, known unknowns and responsible decision-maker.

## Phase 1 — Problem and opportunity discovery

1. Describe current state and observable pain.
2. Identify affected stakeholders and their jobs/needs.
3. Separate symptoms from root causes.
4. Map alternatives, competitors, substitutes and status quo.
5. Collect primary evidence: interviews, behavior, operational data, experiments or procurement signals.
6. Mark each statement as fact, observation, assumption, hypothesis or estimate.

**Exit:** evidence-backed problem statement and prioritized opportunity hypotheses.

## Phase 2 — Context and requirements

Create stakeholder, environment, interface and constraint models. Derive requirements from needs. Each requirement has ID, source, rationale, priority, owner, measurable acceptance criterion, verification method, dependencies and status.

Requirement classes: functional; performance; reliability; usability/accessibility; security/privacy; safety; interoperability; data; operational/support; legal/regulatory (jurisdiction-specific); commercial/financial; sustainability.

**Exit:** approved baseline or explicit list of unresolved requirements.

## Phase 3 — Feasibility and alternatives

Assess technical, operational, market, commercial, financial, legal, organizational, supply and schedule feasibility. Compare at least a minimum viable alternative, an incremental alternative and a no-build/buy/partner alternative when applicable.

Use weighted decision matrices only when criteria and weights are justified. Run sensitivity analysis for uncertain cost, demand, conversion, capacity and delivery estimates.

**Exit:** selected concept, rejected alternatives, assumptions, risks and decision record.

## Phase 4 — Architecture and operating design

Define boundaries, elements, interfaces, capability map, value streams, processes, data, roles, authority, facilities, suppliers, service model and deployment profile. Allocate requirements to owners and components. Define normal, degraded, recovery and retirement states.

**Exit:** architecture baseline, operating model, decision rights and interface contracts.

## Phase 5 — Delivery engineering

Break scope into work packages with deliverables, owner, dependencies, effort, cost, acceptance criteria and evidence. Plan build/buy/partner, procurement, configuration, migration, training, change management, security and rollback.

Prioritize a vertical slice that proves one complete outcome rather than a broad but non-operational feature set.

**Exit:** authorized delivery plan, resource budget and release gates.

## Phase 6 — Realization and integration

Build or configure incrementally. Integrate high-risk interfaces early. Record exact versions, configuration, source, license, environment and changes. Preserve existing assets; use additive changes and explicit migration plans.

**Exit:** integrated candidate and reproducible build/configuration record.

## Phase 7 — Verification and validation

- Verification: did each requirement get implemented correctly?
- Validation: does the result solve the intended problem in its real context?
- Operational acceptance: can the designated operator run, support, secure and recover it?
- Commercial validation: will a defined customer adopt/pay/renew under plausible unit economics?

Run TEIR: Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate. Record PASS / FAIL / NOT RUN / BLOCKED with evidence.

**Exit:** acceptance decision, residual risk and release disposition.

## Phase 8 — Operation and evolution

Assign service/process owner, operating hours, support path, incident severity, monitoring, capacity, quality, financial controls, review cadence, change authority, backup/recovery and end-of-life triggers.

**Exit:** operational baseline and improvement backlog.

## Required traceability chain

`Need → Requirement → Architecture Element → Work Package → Implementation → Test → Evidence → Operational KPI`

Any broken link is an explicit gap. No PASS without reproducible evidence.
