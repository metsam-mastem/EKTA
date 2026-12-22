# EBEGP — Business Engineering & Growth Platform

**Project ID:** EKTA-PRJ-EBEGP-0001  
**Version:** 0.1.0  
**Status:** DOCUMENTATION BASELINE + INCOMPLETE UI PROTOTYPE  
**Market configuration:** Iran  
**Acquisition model:** Online-first  
**Commercial strategy:** Cash-to-SaaS  
**Initial vertical hypothesis:** Automotive repair shops and technical service businesses

## Purpose

EBEGP is the commercial execution and vertical-product layer for turning repeatable business problems into paid implementation services and, only after validation, subscription software.

It is not a new general-purpose CRM, ERP, agent runtime, workflow engine, knowledge graph, payment system or plugin registry. It reuses existing EKTA capabilities and external products through bounded adapters.

## Relationship to existing EKTA workstreams

| Capability | Canonical owner | EBEGP responsibility |
|---|---|---|
| AI business platform architecture | [AI Business Ecosystem Builder](../../docs/AI_BUSINESS_ECOSYSTEM/README.md) | Define commercial use cases and customer requirements |
| Service-led delivery model | [Applied Systems Studio](../../docs/COMMERCIALIZATION/APPLIED_SYSTEMS_STUDIO/README.md) | Define Iran-specific offer, pilot and delivery evidence |
| Agent/task contracts | Agent Ecosystem | Consume approved task profiles; no duplicate registry |
| Connectors and workflow planning | Plugin Orchestration | Consume approved connectors and plans |
| Knowledge/RAG | Knowledge Intelligence | Reuse authorized retrieval and evidence |
| Workbench composition | EKTA Studio / UWIA | Integrate operator workflows when approved |
| Canonical taxonomy and evidence | Existing EKTA registries | Reuse identifiers, schemas and provenance |
| Project execution | EBEGP | Own lead-to-cash, proposal-to-delivery and customer success records |

## Product strategy

1. Sell a bounded, measurable implementation service.
2. Reuse the implementation as a configurable delivery template.
3. Identify the repeated workflow and separate reusable core from tenant-specific configuration.
4. Introduce subscription billing only after multiple paid deployments establish common requirements and support cost.
5. Expand to additional verticals through vertical packs, not forks of the core.

## Initial offer hypothesis

**Service Intake & Follow-up for repair and technical service businesses**

Initial workflow:
- Public service request intake
- Structured customer and vehicle/equipment details
- Request triage and status
- Appointment or callback scheduling
- Quote/proposal preparation
- Follow-up task tracking
- Customer-visible status summary
- Basic operational reporting

Out of initial scope: full accounting, payroll, inventory valuation, autonomous pricing, live messaging, live payment collection, tax invoice submission, call recording and automatic scraping of customer data.

## Document set

- [Product specification](../../docs/COMMERCIALIZATION/EBEGP/PRODUCT_SPEC.md)
- [Architecture and data model](../../docs/COMMERCIALIZATION/EBEGP/ARCHITECTURE_DATA_MODEL.md)
- [Execution and validation plan](../../docs/COMMERCIALIZATION/EBEGP/EXECUTION_PLAN.md)
- [Market evidence and source register](../../docs/COMMERCIALIZATION/EBEGP/MARKET_EVIDENCE.md)
- [Prototype status and verification ledger](../../docs/COMMERCIALIZATION/EBEGP/PROTOTYPE_STATUS.md)

## Status discipline

- DOCUMENTED: specification and commercial sequence recorded in this branch.
- PROTOTYPE CREATED: a separate Lovable project exists; its scaffold and partial UI are present.
- BLOCKED: Lovable agent work stopped after workspace credit exhaustion.
- NOT RUN: final typecheck, browser QA, authorization tests, database/RLS tests, payment/SMS integration and production deployment.
- NOT APPROVED: public launch, customer-data ingestion, real payment processing and external messaging.

## Non-destructive integration rule

This project is additive. Do not replace existing Applied Systems Studio, AI Business Ecosystem Builder, CRM, workflow, identity, billing or evidence components. Any integration must be mapped to its current owner and accepted through an ADR or owner-approved crosswalk.
