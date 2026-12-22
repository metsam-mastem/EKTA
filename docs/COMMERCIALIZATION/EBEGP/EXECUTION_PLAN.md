# EBEGP Execution and Validation Plan

**Document ID:** EKTA-EBEGP-PLAN-0001  
**Version:** 0.1.0  
**Status:** PLANNED — execution evidence pending

## Operating constraints

- Market: Iran.
- Acquisition: online-first; no field-sales dependency.
- Commercial sequence: paid services → repeatable package → subscription → vertical SaaS.
- Initial vertical: automotive repair and technical services, subject to validation.
- Initial capital: minimal; no paid advertising before organic offer validation.
- Delivery: manual-first and automation-assisted.
- All targets below are experiments, not guaranteed outcomes.

## Stage 0 — Offer validation (Days 1–3)

1. Select one subsegment: independent repair shops or one technical-service niche.
2. Create a list of 30 public business prospects from lawful public sources.
3. Review 10 websites/social profiles manually; record evidence and unknowns separately.
4. Conduct at least 5 structured remote discovery conversations.
5. Test the pain hypothesis: missed requests, weak follow-up, unclear status, or appointment friction.
6. Record current process, frequency, impact, buyer, budget signal and current workaround.
7. Reject or revise the offer if the pain is not repeated or no buyer will pay.

**Exit gate:** one repeated problem, one buyer role, one measurable baseline and at least two credible paid-pilot prospects. Do not treat polite interest as purchase intent.

## Stage 1 — Paid service MVP (Days 4–7)

Build only:
- Public landing page.
- Business request/assessment form.
- Operator lead inbox.
- Manual assessment record.
- Fixed-scope proposal template.
- Demo of service intake and follow-up.

Use a manual payment/invoice process outside the app until a compliant provider adapter is verified. Do not represent a payment button as active.

**Exit gate:** end-to-end demo completed with seeded data; scope and exclusions documented; operator can produce a proposal within 30 minutes.

## Stage 2 — Paid pilots (Days 8–14)

1. Offer a fixed-scope paid pilot to qualified businesses.
2. Limit each pilot to one workflow and one location.
3. Record baseline and after-state metrics.
4. Track implementation time, support time, defects and change requests.
5. Obtain explicit acceptance before treating delivery as complete.
6. Capture a case study only with customer permission.

**Exit gate:** target two paid pilots; if not achieved, inspect interview evidence, offer clarity, price objections and acquisition source before adding features.

## Stage 3 — Productization (Days 15–21)

- Convert repeated fields and workflows into configurable templates.
- Separate tenant configuration from reusable code.
- Define standard onboarding and data migration.
- Add acceptance tests and delivery checklist.
- Calculate actual gross margin and support burden.
- Remove features that do not support the validated workflow.

**Exit gate:** same workflow can be configured for a second customer without forking core code.

## Stage 4 — Online acquisition and recurring offer (Days 22–30)

- Publish one search landing page per validated use case.
- Publish a transparent assessment checklist and product demo.
- Publish one case study only after customer approval and evidence review.
- Create partner referral terms with accountants, IT providers and workshop-equipment sellers.
- Offer monthly support/hosting only with explicit service levels and data-export terms.
- Add subscription billing only after payment-provider and legal review.

**Exit gate:** measurable inbound leads, qualified pipeline, repeatable demo, documented conversion and a support-cost model.

## Daily operating loop (8-hour planning profile)

| Time block | Work | Output |
|---|---|---|
| 90 min | Prospect research and customer discovery | Evidence-backed lead records |
| 90 min | Offer and demo refinement | Better conversion asset |
| 180 min | Delivery/product implementation | Reusable product increment |
| 60 min | QA and customer acceptance | Test evidence |
| 60 min | Content/SEO/partnership | Acquisition asset |
| 60 min | Finance, metrics and planning | Unit-economics update |

Rebalance time according to paid delivery obligations; do not let content production displace customer validation.

## Funnel metrics

- Prospect-to-response rate
- Discovery-to-qualified rate
- Qualified-to-proposal rate
- Proposal-to-paid rate
- Average setup revenue
- Recurring revenue per tenant
- Delivery hours per customer
- Gross margin per offer
- Support hours per tenant
- Time-to-first-value
- Renewal and churn
- Refunds and unresolved defects

## Stop / pivot criteria

Pause SaaS development if:
- No repeated paid problem appears in discovery.
- Each customer requires a unique workflow.
- Support cost exceeds recurring revenue.
- Required provider integrations are unavailable or uneconomic.
- Legal, security or data-handling constraints cannot be met.
- The prototype cannot enforce tenant isolation and authorization.
