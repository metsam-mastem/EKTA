# USEF Architecture and Composition Model

## 1. Architecture principles

- **Typed entity model:** system, organization, enterprise, venture, product, service, project, program and ecosystem have distinct semantics.
- **Single canonical owner:** specialist data remains with its existing EKTA subsystem.
- **Composition over duplication:** USEF assembles cross-domain views and references stable IDs.
- **Evidence before inference:** assumptions, observations, estimates and verified facts are labeled separately.
- **Lifecycle completeness:** design includes establishment, operation, change and retirement.
- **Proportional rigor:** controls scale with consequence, uncertainty, reversibility and exposure.
- **Human authorization:** legal commitments, financial transactions, external publication, employment actions and physical actuation require explicit authority.
- **Modular core:** start as a coherent modular framework; isolate services only when deployment, trust, scale or independent lifecycle demands it.

## 2. Layered architecture

| Layer | Responsibility | Main artifacts |
|---|---|---|
| L0 — Intent & Context | Interpret request, purpose, stakeholder and environment | Intake record, context map |
| L1 — Entity & Boundary | Type the target and define system boundary | Entity graph, scope, exclusions |
| L2 — Requirements | Convert needs into testable obligations | Requirement register, traceability |
| L3 — Capability & Value | Model capabilities, value propositions and outcomes | Capability map, value map |
| L4 — Process & Organization | Define workflows, roles, authority and operating model | Process maps, organization design |
| L5 — Architecture & Resources | Compose components, data, technology, facilities and suppliers | Architecture views, interface contracts |
| L6 — Economics & Delivery | Test feasibility and plan realization | Financial assumptions, WBS, roadmap |
| L7 — Governance & Assurance | Manage risk, controls, evidence and approvals | Risk/control register, decision log |
| L8 — Operations & Evolution | Monitor outcomes, incidents, changes and lifecycle | KPI dashboard spec, runbooks, change records |

Cross-cutting services: identity, configuration, provenance, taxonomy, access control, audit, security, data management, measurement and knowledge capture.

## 3. Entity composition

A case may contain multiple typed entities. Example: a startup (venture) creates a software product, operates an online service, is organized as a company, delivers through projects and depends on a partner ecosystem.

```mermaid
flowchart TD
  CASE[USEF Case] --> SYS[System]
  CASE --> ORG[Organization]
  CASE --> ENT[Enterprise / Business]
  CASE --> VEN[Startup / Venture]
  CASE --> OFFER[Product / Service]
  CASE --> DELIVERY[Project / Program]
  CASE --> ECO[Ecosystem]
  VEN --> ENT
  ORG --> SYS
  ENT --> OFFER
  ENT --> DELIVERY
  ECO --> ENT
  ECO --> PARTNER[Partners / Suppliers / Channels]
```

The graph is a composition example, not a mandatory hierarchy. Use typed relations such as `CONTAINS`, `OPERATES`, `OWNS`, `DELIVERS`, `DEPENDS_ON`, `PARTNERS_WITH`, `GOVERNS`, `FUNDS`, `SERVES` and `MEASURES`. A relation must not imply legal ownership unless explicitly evidenced.

## 4. Architecture views

Select views according to the case:
- context and stakeholder view;
- capability and value-stream view;
- functional/process view;
- organization and decision-rights view;
- information/data-flow view;
- application/technology view;
- physical/facility/supply-chain view;
- financial/resource-flow view;
- risk, security and control view;
- lifecycle and deployment view.

No single diagram is the complete architecture. Record assumptions, viewpoints, rationale, version and evidence.

## 5. Reference process

`INTAKE → ENTITY CLASSIFICATION → CONTEXT → NEEDS → REQUIREMENTS → FEASIBILITY → CONCEPTS → TRADE STUDY → ARCHITECTURE BASELINE → DELIVERY PLAN → REALIZATION → INTEGRATION → V&V → OPERATION`

Decision gates:
- G0: request is sufficiently understood to classify;
- G1: problem and target users are evidenced;
- G2: requirements and constraints are testable;
- G3: feasibility and economic assumptions are explicit;
- G4: architecture and operating model are approved;
- G5: delivery resources and controls are authorized;
- G6: verification and validation evidence supports release;
- G7: operational ownership and monitoring are active.

A gate can be passed, failed, blocked or not run. It cannot be silently skipped.

## 6. Modularity and deployment

Default to a modular monolith for a first software implementation: shared identity, data model, audit and transaction boundaries; separately testable modules. Use workers/queues for long-running jobs. Introduce microservices only where independent scaling, isolation, availability, ownership or deployment cadence justifies distributed-system cost. Non-software organizations should use the same boundary logic conceptually, not inherit software deployment patterns literally.

## 7. Integration contracts

USEF consumes:
- ASEA system cases, requirements, elements, interfaces and verification records;
- AI Business Ecosystem blueprints and AI governance;
- CCOA customer, commerce and service-operation records;
- Invention Factory opportunity and commercialization evidence;
- Agent Ecosystem / Plugin Orchestration execution capabilities;
- EKTA taxonomy, stable identifiers, source provenance and evidence.

Every integration declares owner, data exchanged, direction, schema/version, authority, failure behavior, security boundary and tests. Do not copy canonical records into USEF.
