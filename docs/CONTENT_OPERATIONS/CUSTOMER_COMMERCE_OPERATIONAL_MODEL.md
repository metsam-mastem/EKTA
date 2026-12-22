# Customer & Commerce Operational Model

**Document ID:** EKTA-COM-CCO-MODEL-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED — conceptual data contract; no runtime implementation implied

## 1. Entity boundaries

| Entity | Meaning |
|---|---|
| Party | Natural person or legal/organizational entity |
| PartyRole | Contextual role with scope and validity interval |
| Account | Individual or organization relationship container |
| AccountMembership | Time-bounded party-to-account relation and authority |
| ContactPoint | Email, phone, address or channel endpoint |
| UserPrincipal | Authenticated system identity |
| Segment | Versioned cohort rule |
| Persona | Evidence-backed aggregate archetype |
| Lead | Potential commercial relationship |
| Opportunity | Qualified potential sale |
| Interaction | Communication or touchpoint event |
| ConsentPreference | Purpose- and channel-scoped permission/preference evidence |
| Campaign | Coordinated marketing activity |
| ContentItem/Variant/Revision | CODE-owned content records |
| Channel/ChannelAccountRef | Distribution endpoint metadata |
| Request | Customer instruction or service demand |
| Quote | Time-bounded offer |
| Order | Accepted purchase instruction |
| WorkOrder | Authorized service execution |
| PaymentEvent | Payment/refund/settlement observation |
| Invoice | Accounting demand/document |
| Receipt | Evidence of payment or receipt of goods/services |
| DeliveryEvent | Dispatch, transfer, pickup or proof of delivery |
| Subscription | Recurring agreement and entitlement |
| Membership | Participation agreement/status |
| LoyaltyAccount/LedgerEntry | Reward balance container and immutable movements |
| Case | Complaint, support, return, warranty or incident |
| Task | Assigned follow-up or operational work |
| EvidenceRecord | Source, approval, acknowledgment or outcome proof |

Do not merge Party, UserPrincipal, Account, Contact, Customer, Persona or Segment. Their cardinalities vary by use case.

## 2. Relationship cardinalities

- Party 1—N PartyRole; Party N—N Account through time-bounded AccountMembership.
- Account 1—N Opportunity, Request, Order, Subscription and Case.
- Opportunity 1—N Quote; an accepted quote may produce one order or a documented split.
- Order 1—N LineItem, PaymentEvent, DeliveryEvent and Case.
- PaymentEvent 0..N—1 Receipt; partial payments and consolidated receipts require explicit policy.
- Campaign N—N Segment and ContentItem; ContentItem 1—N Revision; Revision 1—N Variant.
- Publication belongs to one exact content revision, channel account reference and approval scope.
- LoyaltyAccount 1—N immutable LedgerEntry; balance is derived, not overwritten.
- Subscription 1—N BillingEvent and EntitlementPeriod; cancellation does not erase historical periods.
- Interaction N—N Party/Account/Opportunity/Case using typed interaction-party relations.

## 3. State machine patterns

### Lead/opportunity
NEW → CONTACTED → QUALIFIED → DISCOVERY → PROPOSAL → NEGOTIATION → WON / LOST / DISQUALIFIED.

### Request/case
SUBMITTED → ACKNOWLEDGED → TRIAGED → ASSIGNED → IN_PROGRESS → WAITING_CUSTOMER / WAITING_INTERNAL → RESOLVED → CLOSED.
Exceptions: REJECTED, CANCELLED, DUPLICATE, REOPENED, ESCALATED.

### Order
DRAFT → ACCEPTED → CONFIRMED → PARTIALLY_FULFILLED → FULFILLED.
Exceptions: ON_HOLD, CANCELLED, RETURNED, PARTIALLY_REFUNDED, REFUNDED.

### Payment
INITIATED → PENDING → AUTHORIZED → CAPTURED → SETTLED.
Exceptions: FAILED, EXPIRED, REVERSED, PARTIALLY_REFUNDED, REFUNDED, DISPUTED, UNKNOWN.
A timeout is UNKNOWN until reconciled, not FAILED.

### Subscription
PENDING → TRIAL → ACTIVE → PAST_DUE → GRACE → ACTIVE / SUSPENDED / CANCELLED / EXPIRED.
State semantics and entitlement rules must be provider- and contract-specific.

### Delivery
PLANNED → PICKED → DISPATCHED → IN_TRANSIT → DELIVERED.
Exceptions: FAILED_ATTEMPT, RETURN_TO_SENDER, LOST, DAMAGED, PICKUP_READY, COLLECTED.
Only valid proof supports DELIVERED.

## 4. Event envelope

Every state-changing event should carry event ID/type, aggregate type/ID/version, occurred and recorded timestamps, actor type/reference, source system, correlation and causation IDs, idempotency key, schema version, reason code, payload reference and evidence references.

Use append-only event/ledger records for payment, refund, loyalty accrual/redemption, approval, consent change and external side effects. Corrections are compensating events, not silent historical edits.

## 5. Communication delivery and receipt contract

A message/delivery attempt is distinct from provider acceptance, endpoint delivery, reading by a person or recipient acknowledgment.

Recommended states:
PREPARED → APPROVED → QUEUED → SENT → PROVIDER_ACCEPTED → DELIVERED → ACKNOWLEDGED.
Exceptions: REJECTED, BOUNCED, FAILED, UNKNOWN, EXPIRED, CANCELLED.

Capture channel, destination reference, payload revision/hash, approval, provider message ID, timestamps, delivery evidence and acknowledgment evidence. Never claim read/received without channel-specific evidence.

## 6. Data governance

- Separate identity, relationship, transaction, communication, content and financial domains.
- Use opaque stable IDs; do not expose sequential customer IDs in public URLs.
- Record data classification, purpose, retention class and jurisdictional constraints.
- Consent and lawful basis are separate fields with versioned evidence.
- Restrict free-text notes and redact sensitive information from logs.
- Keep financial ledgers reconcilable; derived balances must be reproducible.
- Enforce tenant scope in every query and authorization decision for multi-tenant deployments.
- Preserve provenance and schema version on imported data.
- Define deduplication as candidate matching plus reviewed merge; do not silently merge parties.

## 7. Required test scenarios

1. One party acts as buyer, payer, recipient and user in one order.
2. One organization has multiple contacts with distinct permissions.
3. A lead converts to a customer without losing source and interaction history.
4. A customer holds multiple active subscriptions and orders.
5. Partial payment generates correct remaining balance and receipts.
6. Provider timeout reconciles without duplicate charge or duplicate order.
7. A delivery attempt fails and is retried with a distinct event.
8. A loyalty refund reverses earned points with the original rule version.
9. Consent withdrawal suppresses future eligible outbound communication.
10. A support case is reopened while preserving previous resolution evidence.
11. Duplicate contact candidates are reviewed without destructive merge.
12. Customer data export/correction/deletion respects retention and legal holds.
13. Cross-tenant reads and writes are denied in a multi-tenant implementation.
14. Publication approval cannot be reused for another account or content revision.

## 8. Non-goals

This document does not prescribe a single CRM vendor, payment processor, tax engine, POS, delivery carrier, identity provider, marketing automation suite or database. Those are replaceable integrations selected through separate ADRs and evaluated against jurisdiction, cost, API capability, data portability, security and open-source constraints.
