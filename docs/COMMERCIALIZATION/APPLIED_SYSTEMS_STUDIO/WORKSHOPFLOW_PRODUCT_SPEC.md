# WorkshopFlow — Product Specification

**Document ID:** EKTA-ASS-WF-0001  
**Version:** 0.1.0  
**Status:** PROPOSED / NOT IMPLEMENTED

## Problem hypothesis

Small operators may manage customer requests, work orders, parts, time, costs and delivery commitments across chat, paper, spreadsheets and memory. This can cause missed updates, unclear ownership, delays and weak cost visibility. This remains a hypothesis.

## Target roles

- Owner/manager: workload, deadlines, costs and exceptions.
- Intake operator: records customer request and creates work order.
- Technician/maker: updates progress, time, parts and blockers.
- Customer-facing operator: communicates status and delivery estimate.

One person may hold multiple roles.

## MVP requirements

1. Customer record with minimal contact fields.
2. Work order with stable ID, description, priority and due date.
3. Status lifecycle: NEW → TRIAGED → QUOTED → APPROVED → IN_PROGRESS → WAITING_PARTS / BLOCKED → READY → DELIVERED → CLOSED.
4. Append-only status history with actor and timestamp.
5. Parts/material consumption linked to a work order.
6. Time entries with task, duration and operator.
7. Estimated vs actual cost fields.
8. Search/filter by ID, customer, status and due date.
9. Dashboard: open, overdue, blocked and upcoming orders.
10. CSV/JSON export and backup/restore procedure.
11. Pilot-appropriate access control.
12. Data retention and deletion procedure.

## Excluded from MVP

Full ERP/accounting, payment processing, inventory forecasting, multi-tenant SaaS, autonomous customer messaging, AI diagnosis/safety decisions, native Android app, complex workflow builder and integrations before a workflow is validated.

## Core data model

| Entity | Key fields | Relationship |
|---|---|---|
| Customer | customer_id, display_name, contact, created_at | WorkOrder |
| WorkOrder | work_order_id, customer_id, summary, description, priority, due_at, status | StatusEvent, TimeEntry, MaterialUse |
| StatusEvent | event_id, work_order_id, from_status, to_status, actor, occurred_at | WorkOrder |
| TimeEntry | time_entry_id, work_order_id, operator, activity, minutes, occurred_at | WorkOrder |
| Material | material_id, name, unit, reference_cost | MaterialUse |
| MaterialUse | use_id, work_order_id, material_id, quantity, unit_cost | WorkOrder, Material |
| AttachmentRef | attachment_id, work_order_id, uri, checksum, media_type | WorkOrder |
| AuditEvent | event_id, actor, action, entity_type, entity_id, occurred_at | Entity reference |

Store timestamps in UTC and render in configured timezone. Use decimal-safe monetary representation and explicit currency code. Never store payment-card data.

## Workflow invariants

- Every work order has a unique, stable ID.
- Status changes are append-only events; current status is a projection.
- DELIVERED requires an explicit delivery event.
- A quote is not customer approval; approval must be recorded.
- Estimates and actual costs remain distinguishable.
- Time and material entries retain author and timestamp.
- Export preserves identifiers, history and relationships.
- Deletion follows a documented retention/legal policy.

## Implementation sequence

Pilot 0: paper/spreadsheet with stable IDs and status rules.  
MVP 0.1: local web interface + SQLite + CSV export.  
MVP 0.2: backup/restore, audit history, multi-user access only if pilot evidence requires it.  
MVP 0.3: optional sync/integrations after conflict and security model tests.  
SaaS: only after tenant isolation, auth, recovery, support and commercial gates pass.

Choose language/framework after platform, offline, data sensitivity and operator-device requirements are known.

## Acceptance criteria

Create/update/search/export a work order; enforce valid transitions; record actor/history; record time/material without overwriting; calculate estimates and actuals separately; backup/restore with integrity verification; operate offline if required; prevent undisclosed customer-data transmission; complete user acceptance testing on a consented real workflow.

## Metrics

Intake-to-order time, percentage of orders with due date/owner, overdue rate, time locating order data, missing-information/rework rate, estimate-to-actual variance, on-time delivery, weekly active usage and support hours per customer. Measure baseline before claiming improvement.