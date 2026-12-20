# Customer, User & Commerce Operations Atlas

**Atlas ID:** EKTA-ATL-000010  
**Version:** 0.1.0  
**Status:** DOCUMENTED — reference model; implementation is not implied  
**Canonical domain:** EKTA Content Operations (CODE), integrated with Commercialization and Applied Systems Studio

## 1. Purpose and scope

A cross-domain atlas for people and organizations interacting with a business; their roles, accounts, needs and journeys; sales and marketing; customer relationship operations; membership, loyalty and subscriptions; content production and distribution; requests, orders, fulfilment, delivery, receipts and after-sales service.

It extends existing CODE and Commercialization responsibilities. It does not create a second CRM, customer database, taxonomy authority, content engine, workflow runtime, messaging connector, billing system or identity service.

## 2. Business operating models

| Dimension | Types |
|---|---|
| Value offered | Physical product, digital product, software, professional service, field service, repair, rental, subscription, licensing, information, experience, hybrid bundle |
| Delivery mode | In-person, remote, self-service, assisted, automated, on-site, pickup, delivery, download, API |
| Transaction model | One-time, recurring, usage-based, metered, milestone, retainer, commission, marketplace, donation, freemium |
| Market structure | B2C, B2B, B2G, C2C, D2C, B2B2C, platform/multi-sided |
| Operating channel | Physical premises, field sales, telephone, messaging, email, web, mobile app, marketplace, social commerce, partner/reseller |
| Relationship model | Anonymous, identified, registered, account-based, contractual, member, subscriber, partner, former customer |
| Fulfilment | Immediate, scheduled, appointment, queue, project, shipment, pickup, digital entitlement, recurring service |

A business may combine multiple values in each dimension. Do not force one label to represent the entire operating model.

## 3. Actor, customer and relationship classification

### 3.1 Roles

Visitor/anonymous prospect; identified lead; inquiry originator; buyer/purchaser; payer; customer/account owner; end user/beneficiary; recipient; client/service recipient; member; subscriber; decision maker/economic buyer; evaluator/technical approver/influencer; requester/authorized representative; contact/stakeholder; supplier/vendor/contractor; distributor/reseller/referral partner; marketplace seller/buyer; support requester/complainant; former, inactive, churned or reactivated customer.

Internal roles include sales, service, cashier, fulfilment, support, account manager, marketer, editor, operator and administrator.

Roles are contextual and non-exclusive. A person may be payer, user, recipient and decision maker in one transaction, but have different roles in another. Store role assignments with scope and validity interval; do not encode role as an immutable person type.

### 3.2 Relationship dimensions

Classify independently by identity certainty (anonymous, partially identified, verified); lifecycle (prospect, active, retained, dormant, churned, former); commercial state (non-paying, trial, paying, overdue, refunded); authorization (self, delegated, representative, organization role); engagement (unknown, reached, responding, participating, advocating); and value tier (computed from explicit policy, never inferred from sensitive traits).

### 3.3 Account structures

Support individual accounts, households, sole traders, companies, institutions, branches, franchises, buying groups and multi-entity customer organizations. Model parent-child and stakeholder links explicitly. An organization account is not a person; a contact is not automatically an authorized approver.

## 4. Segmentation, personas and behavioral profiles

Segmentation axes include needs/jobs-to-be-done, urgency, product/service category, use context, industry, organization size, purchase frequency/recency/value, acquisition source, channel preference, accessibility, buying role, decision authority, procurement complexity, geography, language, lifecycle, engagement, retention risk and voluntarily supplied budget bands.

A persona is an evidence-backed composite, not a real customer record. Each version should record persona ID, segment, context, goals, jobs-to-be-done, pains, triggers, constraints, objections, decision criteria, buying roles, preferred touchpoints, accessibility/language needs, expected outcomes, evidence sources, sample size, confidence, counterexamples and review date.

Persona families may include individual consumer, professional buyer, owner-operator, procurement team, local walk-in customer, remote customer, repeat buyer, first-time buyer, subscriber, gift purchaser, service requester, technical evaluator and partner/reseller. These are archetypes to validate, not universal facts.

Keep these concepts distinct:
- Persona: aggregate hypothesis for design and communication.
- Segment: rule-defined cohort used for analysis or eligibility.
- Contact: identified person or communication endpoint.
- Account: commercial relationship container.
- User: authenticated principal in a software system.
- Customer: party with a commercial relationship.
- Subscriber/member: party with an active entitlement or membership.
- Lead: potential opportunity not yet a customer.
- Request/order: transaction or work instruction, not a person.

## 5. Customer and account lifecycle

DISCOVERED → IDENTIFIED → QUALIFIED → CONVERTED → ONBOARDED → ACTIVE → RETAINED.

Alternative states: UNQUALIFIED, LOST, DORMANT, AT_RISK, CHURNED, FORMER, REACTIVATED, BLOCKED, SUPPRESSED, ERASURE_PENDING and ERASED where applicable.

Each transition records actor, timestamp, reason, source evidence, policy version and previous state. Lifecycle is not strictly linear; customers may return, pause, change account type or hold multiple concurrent subscriptions and orders.

## 6. CRM and relationship operations

CRM capabilities are grouped by responsibility:

1. Identity/contact: deduplication, verification state, contact points, preferences and consent evidence.
2. Account management: organizations, contacts, locations, hierarchy, relationship owners and stakeholder maps.
3. Lead/opportunity management: source, qualification, needs, fit, value estimate, stage, probability basis, next action and loss reason.
4. Interaction history: calls, visits, messages, meetings, emails, support conversations and notes with access controls.
5. Tasks/follow-up: owner, due date, SLA, dependency, escalation and completion evidence.
6. Customer success: onboarding, adoption, health indicators, renewal, expansion and risk intervention.
7. Service/case management: incidents, complaints, returns, warranty, repairs and resolution.
8. Consent/preferences: purpose, channel, lawful basis where applicable, scope, timestamp, source, expiry and withdrawal.
9. Reporting: conversion, response time, retention, cohort, customer lifetime value and service quality with documented formulas.

CRM is a coordination capability, not a license to collect unlimited personal data. Apply purpose limitation, minimization, retention, access and deletion controls.

## 7. Membership, loyalty and subscription operations

Distinguish membership (participation status and rules), loyalty (earned benefits), subscription (recurring agreement and entitlement), prepaid balance/wallet (stored monetary value subject to applicable rules) and rewards (points, credits, tiers, coupons or non-cash benefits).

Model enrollment, eligibility, tier rules, accrual, redemption, expiry, reversal, refund, renewal, pause, cancellation, grace period, delinquency and dispute. Every balance-affecting event needs an immutable ledger entry, source transaction, rule version, timestamp and idempotency key. Do not equate loyalty points with money unless a legally reviewed model explicitly does so.

## 8. Request, quotation, order, payment and fulfilment

Canonical operational chain:

INQUIRY/REQUEST → QUALIFICATION → QUOTE/PROPOSAL → ACCEPTANCE → ORDER/WORK ORDER → PAYMENT STATE → FULFILMENT → DELIVERY/COMPLETION → RECEIPT/INVOICE → SUPPORT/WARRANTY.

Not every business uses every stage. Keep separate records for:
- Inquiry: expression of interest.
- Request: requested action or service.
- Quote: priced offer with validity and assumptions.
- Order: accepted commercial instruction.
- Work order: authorized execution scope.
- Payment: financial settlement event/reference.
- Invoice: accounting document.
- Receipt: evidence that a payment or item was received.
- Delivery note/proof of delivery: evidence of transfer.
- Completion certificate: evidence of service completion.
- Return/refund/credit note: corrective transaction.

A receipt is not an invoice; an order is not proof of payment; dispatch is not proof of delivery. Statuses must reflect verified events, not assumptions.

## 9. Marketing, sales and content funnels

### Marketing funnel
REACH → AWARENESS → INTEREST → CONSIDERATION → INTENT → CONVERSION → RETENTION → ADVOCACY.

### Sales pipeline
INBOUND/OUTBOUND → LEAD → QUALIFIED → DISCOVERY → SOLUTION/DEMO → PROPOSAL → NEGOTIATION → WON/LOST → ONBOARDING.

B2B may add account mapping, procurement, security review, legal review and pilot. Retail may collapse several stages into checkout.

### Content production funnel
SIGNAL/RESEARCH → STRATEGY → BRIEF → OUTLINE → DRAFT → PRODUCTION → QA → APPROVAL → VERSIONED ASSET.

### Content distribution funnel
APPROVED ASSET → CHANNEL ADAPTATION → RIGHTS/POLICY CHECK → SCHEDULE REQUEST → PUBLICATION ATTEMPT → VERIFIED PUBLICATION → REACH/ENGAGEMENT → ATTRIBUTED ACTION.

Content creation, approval, scheduling and publication are distinct events. CODE remains authoritative for content lifecycle and distribution.

For every funnel stage define entry/exit criteria, denominator, timestamp, owner, allowed transitions, conversion formula, cohort window, attribution model and data source. Report counts and rates separately; do not compare incompatible definitions.

## 10. Distribution and communication channels

- Physical: storefront, branch, workshop, event, trade show, field visit, pickup point, postal delivery.
- Direct: telephone, SMS, email, messaging, video meeting, printed mail.
- Digital owned: website, landing page, web app, mobile app, customer portal, newsletter.
- Digital platform: search, social networks, marketplaces, app stores, partner platforms.
- Intermediated: reseller, distributor, affiliate, referral partner, agent, franchise.
- Content: article, documentation, newsletter, short/long video, audio, livestream, webinar, case study, catalog, product listing, community.
- Transactional: POS, checkout, booking, quote portal, API, invoice/receipt delivery.

Each channel record carries capability, audience/context, cost model, ownership, authentication, delivery/receipt evidence, API limitations, rate limits, privacy/consent requirements, accessibility and fallback policy. A listed channel does not imply integration or permission.

## 11. Communication and service scenarios

Scenario classes: discovery and first contact; product information/comparison; appointment/consultation booking; quote/proposal request; purchase/checkout/payment confirmation; order status/delivery tracking; onboarding/instruction; subscription renewal/pause/cancellation; membership enrollment/reward redemption; complaint/return/refund/warranty; technical support/repair; service scheduling/completion; review/referral/advocacy; failed delivery/missed appointment/unreachable contact; duplicate account/wrong recipient/disputed authorization; data access/correction/export/objection/deletion request.

For each scenario define trigger, actor roles, preconditions, channel, workflow, data required, consent/authorization, SLA, expected output, receipt/acknowledgment, exception path, escalation, audit event and success metric.

## 12. Service quality and operational control

Define service catalogue, service-level objectives, response/resolution windows, queue priority, capacity, appointment slots, dispatch, handover, completion evidence, customer acknowledgment and escalation. Separate internal task completion from customer acceptance. Track first response time, resolution time, first-contact resolution, re-open rate, no-show rate, on-time delivery, defect/return rate and customer-reported outcome.

## 13. Analytics and commercial metrics

Metric families:
- Acquisition: reach, qualified lead volume, source mix, cost per lead, customer acquisition cost.
- Conversion: stage conversion, win rate, checkout completion, quote acceptance, time-to-convert.
- Revenue: gross/net revenue, average order value, recurring revenue, expansion, refunds and discounts.
- Retention: repeat purchase, renewal, churn, cohort retention, reactivation.
- Value: gross margin, contribution margin, lifetime value with explicit assumptions.
- Service: response/resolution time, SLA attainment, first-contact resolution, return rate.
- Content: production cost, publication cadence, reach, engagement, qualified traffic and attributed conversion.
- Distribution: channel mix, delivery success, cost per delivered unit, attribution confidence.

Every KPI definition includes formula, unit, grain, inclusion/exclusion rules, time window, source and owner. Revenue, cash collected, invoice value and recognized revenue are not interchangeable.

## 14. Cross-domain authority

| Capability | Existing EKTA authority | Integration |
|---|---|---|
| Content lifecycle, campaign, channel distribution | docs/CONTENT_OPERATIONS (CODE) | Reuse; do not duplicate |
| Service catalog, commercial model, delivery workflow | CODE and docs/COMMERCIALIZATION/APPLIED_SYSTEMS_STUDIO | Cross-reference and specialize |
| Creative production and asset lineage | JARYAN Creative Studio | Reference stable project/asset IDs |
| Official social/messaging provider integration | ESPC and existing connector authorities | Use scoped adapters |
| Workflow orchestration and agent delegation | Plugin Orchestration / Agent Ecosystem | Delegate through existing controls |
| Customer discovery and market validation | Applied Systems Studio | Reuse interview and validation evidence |
| Universal concept navigation | UKA / Atlas of Atlases | Register atlas identity and relations |

## 15. Privacy, security and governance

- Minimize personal data; separate public business data from personal data.
- Keep consent, lawful basis, communication preference and authorization distinct.
- Enforce role- and purpose-based access; log access to sensitive customer records.
- Never store payment card security data or credentials in repository documents.
- Keep secrets in approved vaults; store only opaque references.
- Use retention schedules and controlled export/correction/deletion workflows.
- Require explicit approval for outbound campaigns, public posts, paid promotion, refunds, discounts and contractual commitments according to policy.
- Prevent self-approval of high-impact operations by the initiating agent/operator.
- Protect against replay, double charging and duplicate fulfilment with idempotency controls.
- Treat automated segmentation and scoring as explainable decision support, with review and appeal paths where decisions materially affect people.

## 16. Maturity and acceptance criteria

This atlas is a documented reference model. It does not claim that EKTA currently has a production CRM, loyalty ledger, subscription billing engine, POS, invoicing, payment processor, customer portal, marketing automation platform, delivery network integration or omnichannel messaging service.

Future implementation acceptance requires distinct identity contracts for party/account/contact/user/customer/persona/segment; time-bound role assignments; explicit funnel transitions and KPI definitions; separate request/quote/order/work-order/payment/invoice/receipt/delivery entities; auditable consent; reconcilable loyalty/subscription ledgers; capability-declared channel adapters; scoped authorization and idempotency for external side effects; tested data export/correction/retention/deletion; and exact-head CI evidence before status promotion.
