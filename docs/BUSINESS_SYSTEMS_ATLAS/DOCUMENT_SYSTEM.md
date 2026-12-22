# Business Documentation, Records & Form System

**Document ID:** EKTA-BSA-DOC-0001  
**Version:** 0.1.0  
**Status:** DOCUMENTED — document architecture and template catalogue

## 1. Document classes

| Class | Purpose | Examples |
|---|---|---|
| Governance | Direction and authority | Charter, strategy, policy, delegation, decision record |
| Legal / contractual | Rights and obligations | Registration evidence, permits, contract, terms, consent |
| Planning | Define intended work | Business plan, market plan, budget, project plan |
| Organization | Define responsibilities | Organization chart, role profile, authority matrix |
| Process | Define repeatable work | Process map, SOP, procedure, work instruction |
| Commercial | Acquire and serve customers | Offer, quotation, proposal, order, invoice, receipt, service agreement |
| Financial | Control economic resources | Budget, cash forecast, cost sheet, reconciliation, management report |
| People | Manage competence and employment | Job description, onboarding, training, evaluation |
| Operations | Record work and assets | Work order, production traveler, maintenance log, inspection |
| Quality / risk | Prevent and correct failure | Risk register, audit, nonconformity, CAPA, incident |
| Communication | Manage correspondence | Meeting agenda/minutes, notice, memo, customer response |
| Knowledge / evidence | Preserve reusable knowledge | Research brief, source register, lesson learned, evidence record |

## 2. Document hierarchy

POLICY (why/rules) → STANDARD (mandatory measurable requirement) → PROCESS (what flow) → PROCEDURE (how sequence) → WORK INSTRUCTION (task details) → FORM (structured capture) → RECORD (completed evidence).

A blank form is not a record. A policy does not prove execution. A record does not automatically prove compliance.

## 3. Document control metadata

Required fields for controlled documents: document_id, title, document_class, owner, approver, version, status, effective_date, review_date, jurisdiction/scope, confidentiality, source/provenance, supersedes/superseded_by and change_summary.

Recommended states: DRAFT → IN_REVIEW → APPROVED → EFFECTIVE → UNDER_REVISION → SUPERSEDED / WITHDRAWN. Approval must bind to the exact version. Never silently replace signed or historical records.

## 4. Form lifecycle

Define purpose → identify user and decision → list minimum fields → define field types and validation → specify instructions and evidence attachments → define access/retention → test with realistic cases → approve version → collect records → review data quality.

Every form should identify: form ID, version, purpose, completion owner, required/optional fields, validation, submission destination, privacy notice where required, retention rule and resulting process.

## 5. Minimum document pack by operating stage

- Opportunity: opportunity brief, assumption register, discovery interview guide, source register.
- Validation: experiment card, pilot agreement, baseline/measurement sheet, decision record.
- Formation: jurisdiction-specific legal checklist, entity/ownership record, permits and insurance evidence, contract set.
- Launch: business plan, offer catalogue, pricing/cost sheet, organization/authority matrix, process map, SOPs, incident and continuity plan.
- Operation: quotation, order/work order, delivery/acceptance record, invoice/receipt, cash reconciliation, customer case, KPI report.
- Growth: capacity plan, hiring/training pack, supplier evaluation, risk review, investment case.
- Closure: customer/supplier notice, contract/obligation settlement, asset disposition, data retention/deletion schedule, final accounts and archive manifest.

## 6. Forms and records must be proportionate

Use the smallest set that controls real risk and recurring work. Avoid generating a form for every action. Use one canonical record with linked events where possible. Do not collect sensitive personal data unless necessary, lawful and access-controlled.

## 7. Templates

The starter templates under `templates/business-systems/` are reusable drafts. They require localization, legal review and operational testing before real-world use.
