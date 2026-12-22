# EBEGP Architecture and Data Model

**Document ID:** EKTA-EBEGP-ARC-0001  
**Version:** 0.1.0  
**Status:** TARGET ARCHITECTURE — NOT IMPLEMENTED

## 1. Architecture decision

Use a **modular monolith** for the first commercial release. Avoid microservices until measured scale, team boundaries or independent deployment requirements justify them.

The system must be useful without hosted AI and must preserve a manual operating path when an external provider is unavailable.

## 2. Logical modules

| Module | Responsibility | Primary entities |
|---|---|---|
| Public Acquisition | Landing pages, assessment intake, consent | PublicForm, Lead, ConsentRecord |
| Business Workspace | Tenant profile, branches, users, roles | Tenant, BusinessProfile, Branch, User, Membership |
| CRM & Sales | Qualification, pipeline, follow-up | Lead, Contact, Activity, FollowUp |
| Assessment | Evidence-based diagnosis and recommendations | Assessment, Dimension, EvidenceNote, Recommendation |
| Product Catalog | Offers, scope, pricing and service limits | Product, ProductVersion, PricePlan |
| Proposal | Quote, line items, terms and acceptance | Proposal, ProposalLineItem, Acceptance |
| Delivery | Project, task, milestone, deliverable and QA | Project, Task, Milestone, Deliverable, AcceptanceTest |
| Subscription | Plan, invoice, payment status and usage | Subscription, Invoice, PaymentAttempt, UsageRecord |
| Support | Requests, incidents and service levels | SupportTicket, ServiceEvent |
| Integration Adapters | Payment, SMS, messaging, accounting and delivery | Integration, CredentialReference, WebhookEvent |
| Audit & Analytics | Change log, funnel, delivery and recurring revenue | AuditEvent, MetricSnapshot |

## 3. Deployment topology

Initial production candidate:
- Persian RTL web application / PWA.
- Single application deployment.
- PostgreSQL database.
- Object storage for customer-authorized attachments.
- Background job runner for reminders and scheduled tasks.
- Reverse proxy with TLS.
- Automated encrypted backups and restore tests.
- Monitoring, error tracking and audit logs.

Do not choose a hosting provider until connectivity from Iran, payment/contract eligibility, data location, support, backup export and sanctions/compliance exposure are checked. Maintain a portable deployment profile.

## 4. Tenant isolation and authorization

Production requirements:
- Every tenant-owned record has a non-null `tenant_id`.
- Enforce tenant scope in the server/API and database policies; UI filtering is not an authorization boundary.
- Role checks are deny-by-default.
- Minimum roles: platform operator, tenant owner, manager, staff, customer.
- Customers can access only explicitly shared records belonging to their tenant and customer identity.
- Audit sensitive reads/writes and all role, billing, export and integration changes.
- Use server-side secrets; never expose provider keys to browser code.
- Rate-limit public forms and authentication endpoints.
- Validate file type, size, ownership and malware risk before accepting attachments.

The Lovable prototype currently uses demo role switching and browser localStorage. It is not a production authentication or tenant-isolation implementation.

## 5. Data model invariants

- Monetary amounts are integer minor units with an explicit currency code and documented convention. UI label `تومان`; conversion to/from ریال must be explicit, tested and never implicit.
- Store timestamps in UTC; render using configured Iran timezone.
- Preserve source and evidence provenance for assessment scores.
- Unknown values are distinct from zero or a negative score.
- Proposal totals are calculated server-side from versioned line items.
- Accepted proposal versions are immutable; amendments create a new revision.
- Project creation from proposal must be idempotent.
- Webhooks and payment callbacks require signature verification and idempotency keys.
- Deletion/export follows retention and contractual policy.

## 6. Integration strategy

Use adapters with stable internal contracts; keep provider-specific logic outside core domain modules.

| Adapter | Initial state | Future integration gate |
|---|---|---|
| Payment | MOCK / DISABLED | Provider eligibility, merchant verification, callback signature and refund tests |
| SMS | MOCK / DISABLED | Sender approval, consent policy, delivery receipts and opt-out |
| Messaging | MOCK / DISABLED | Official API, customer opt-in and template policy |
| Email | MOCK / DISABLED | Domain authentication, bounce/complaint handling |
| Tax invoice | NOT CONNECTED | Official tax-system requirements and certified provider review |
| AI | OPTIONAL / DISABLED | Data minimization, model/provider review, human approval and cost ceiling |
| Analytics | DEMO | Privacy review and event minimization |

## 7. Reuse boundaries

- Agent profiles and task contracts: Agent Ecosystem.
- Connector inventory and grants: Plugin Orchestration.
- Knowledge retrieval and source provenance: Knowledge Intelligence.
- Business AI architecture: AI Business Ecosystem Builder.
- Service-led commercial model: Applied Systems Studio.
- Product delivery and customer workflow: EBEGP.
- Canonical records, taxonomy and evidence: existing EKTA systems.

No duplicate global registry or runtime is permitted.
