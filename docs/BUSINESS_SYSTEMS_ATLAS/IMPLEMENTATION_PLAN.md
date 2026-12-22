# Business Systems Atlas — Implementation Plan

**Document ID:** EKTA-BSA-PLAN-0001  
**Version:** 0.1.0  
**Status:** DOCUMENTED — staged delivery plan

## Phase 1 — Knowledge foundation
- [x] Define system boundary and terminology.
- [x] Define multidimensional business classification.
- [x] Define lifecycle, organization, process and document architectures.
- [x] Add role-based learning scenarios.
- [x] Add machine-readable business-system record contract and starter templates.
- [ ] Reconcile all links and registry schema against current canonical files.
- [ ] Run repository documentation and JSON validation.

## Phase 2 — Structured records
- Add versioned records for business archetypes, capabilities, processes, documents, roles, metrics and evidence.
- Map official industry and occupation codes by jurisdiction with source/version provenance.
- Link concepts to canonical EKTA taxonomy and UKA fields; do not duplicate IDs.
- Add source quality, update cadence and review ownership.

## Phase 3 — Guided design workspace
- Guided intake for goal, jurisdiction, sector, customer, capital, capacity and risk.
- Generate a tailored system blueprint, not a generic 200-document pack.
- Generate role/capability matrix, process map, document register and stage-gate checklist.
- Persian RTL and English LTR support; local-first drafts and portable JSON export.
- Explicit separation of draft, approved design and operational record.

## Phase 4 — Operational integrations
- Optional connectors to existing CRM, accounting, ERP, project and document systems.
- Reuse EKTA identity, permission, audit, workflow and delivery control planes.
- No parallel customer database, accounting ledger, workflow engine or secret store.
- Approval-gated external actions and immutable evidence references.

## Phase 5 — Validation and commercialization
- Test with at least one solo service operator, one workshop, one digital product and one manufacturing case.
- Measure time-to-blueprint, missing-control detection, user comprehension and document reuse.
- Validate willingness to pay before standalone SaaS investment.
- Record legal and market validation per jurisdiction; no universal compliance claims.

## Acceptance criteria

| ID | Criterion | Current status |
|---|---|---|
| BSA-AC-01 | Clear distinction among entity, business model, brand, profession, trade and industry | DOCUMENTED |
| BSA-AC-02 | Reusable shared architecture across business archetypes | DOCUMENTED |
| BSA-AC-03 | Lifecycle with stage gates and exit evidence | DOCUMENTED |
| BSA-AC-04 | Organization and role catalogue with authority boundaries | DOCUMENTED |
| BSA-AC-05 | Process contract and control loop | DOCUMENTED |
| BSA-AC-06 | Document classes, hierarchy and control metadata | DOCUMENTED |
| BSA-AC-07 | Financial logic and core formulas | DOCUMENTED |
| BSA-AC-08 | Scenario-based mentor learning | DOCUMENTED |
| BSA-AC-09 | JSON schema validation in repository CI | NOT RUN |
| BSA-AC-10 | Jurisdictional code coverage and legal review | NOT RUN |
| BSA-AC-11 | Runtime guided builder | NOT RUN |
| BSA-AC-12 | Field-tested business outcomes | NOT RUN |

## Risks and controls

- Over-generalization: retain dimensions and archetype-specific extensions.
- Regulatory error: use official jurisdictional sources and qualified review.
- Documentation overload: instantiate only risk- and stage-relevant documents.
- False validation: require buyer behavior, payment and measured outcomes.
- Duplicate infrastructure: extend canonical EKTA services and registries.
- Sensitive data exposure: data minimization, access control, retention and secure storage.
