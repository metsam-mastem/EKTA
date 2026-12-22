# EBEGP Product Specification

**Document ID:** EKTA-EBEGP-PRD-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — customer validation NOT RUN

## 1. Product outcome

Help small repair and technical-service businesses reduce lost requests, missed follow-ups and unclear job status through a simple digital intake and operations workflow.

The product sells a measurable operational outcome, not a generic website or chatbot.

## 2. Initial customer profile

- Independent automotive repair shop or technical service centre.
- Receives inquiries through phone, social channels or walk-ins.
- Tracks jobs using paper, chat messages or spreadsheets.
- Has repeated requests, appointments, quotes or follow-up work.
- Owner or manager can approve a small fixed-scope implementation.
- Has no requirement for complex multi-branch ERP in the first deployment.

Do not assume all workshops share the same process. Confirm the job lifecycle, customer data, current tools and legal obligations during discovery.

## 3. First workflow

`Inquiry → Intake → Qualification → Appointment/Callback → Quote → Work Status → Delivery → Follow-up`

### Minimum records

- Business profile
- Customer/contact
- Service request
- Vehicle/equipment summary (only fields necessary for the workflow)
- Appointment/callback
- Quote
- Work status
- Follow-up task
- Consent and communication preference
- Evidence/audit event

## 4. Productized offers

All prices are configurable placeholders. No market price has been validated. Quote in تومان and record the currency convention explicitly.

| Offer code | Offer | Deliverables | Revenue model |
|---|---|---|---|
| EBG-SVC-01 | Digital Service Presence | One-page service website, contact/lead form, service catalogue, basic analytics setup | One-time setup |
| EBG-SVC-02 | Smart Service Intake | Structured request form, request inbox, status tracking, callback/appointment workflow | Setup + optional monthly support |
| EBG-SVC-03 | CRM & Follow-up | Customer records, pipeline, follow-up tasks, templates and reporting | Setup + subscription |
| EBG-SVC-04 | Workshop Operations Pack | Job cards, service stages, parts notes, delivery checklist and customer status view | Fixed-scope implementation |
| EBG-SVC-05 | Workflow Automation | One bounded automation with approval, logs and failure handling | Setup + usage/maintenance |
| EBG-SVC-06 | Business Process Diagnostic | Interview, process map, baseline metrics, prioritized remediation plan | Paid diagnostic |
| EBG-SVC-07 | Managed Optimization | Monthly review, configuration changes, training and service report | Recurring service |

### Package composition

**Starter**
- Digital Service Presence
- Request capture
- Contact and service catalogue
- No custom ERP or complex automation

**Operations**
- Smart Service Intake
- CRM & Follow-up
- Status workflow
- Basic operational dashboard

**Managed**
- Operations package
- Monthly support and optimization
- Selected integrations after technical and licensing review
- Defined support window and usage limits

## 5. Pricing method

Do not publish fixed prices until local buyer interviews and competitor checks are completed. Calculate a quote from:

`Quote = Discovery + Implementation + Configuration + Migration + Training + SupportReserve + Margin`

Recurring fee must cover hosting, backups, monitoring, support, maintenance, provider costs and risk reserve. Usage-based charges must be separately itemized.

Every proposal must state:
- Scope and exclusions
- Number of users/branches
- Data migration boundary
- Included revisions
- Acceptance criteria
- Delivery estimate
- Support window
- Recurring charges and renewal terms
- Data export and termination process
- Third-party costs and dependencies

## 6. Free-to-paid acquisition

The public assessment should provide a useful preliminary checklist, not an unsupported automated score. A paid diagnostic can include interviews, evidence capture, baseline measurement and a prioritized action plan.

The public form must:
- Collect only necessary business/contact data.
- Explain the purpose of collection.
- Record consent where required.
- Separate service-request consent from marketing consent.
- Avoid collecting identity documents, payment-card details, health data or unrelated personal information.
- Provide a clear contact and deletion request route.

## 7. MVP acceptance criteria

1. A visitor can submit a business request and see a confirmation.
2. An operator can qualify a lead, record notes and set a follow-up.
3. An operator can create an assessment with score, input and evidence for each assessed dimension.
4. Recommendations link to specific evidence and identified gaps.
5. An operator can prepare a proposal with setup and recurring totals.
6. An accepted proposal can create a delivery project.
7. Project stages, tasks, milestones and acceptance criteria are traceable.
8. A customer can view only their own records.
9. Demo data and disabled integrations are visibly labelled.
10. No production readiness claim is made before security, backup, restore, privacy, payment and browser tests pass.

## 8. Explicit non-goals for MVP

- Full ERP/accounting replacement
- Inventory valuation and procurement
- Payroll or HR
- Marketplace
- General-purpose AI agent platform
- Unrestricted workflow editor
- Automatic web crawling or social scraping
- Live payment, SMS, WhatsApp or email integrations
- Tax filing or electronic invoice submission
- Autonomous financial or customer-impacting actions
