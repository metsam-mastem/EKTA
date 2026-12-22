# CPL — Costing, Pricing and Tax Control

**Version:** 0.1.0  
**Status:** PROPOSED calculation policy

## 1. Cost object
Capture costs by customer/job, service type, product SKU/revision, prototype/batch and shared workshop cost center. Allocate shared costs once using a documented causal driver such as labor hours, machine hours, floor area or units.

## 2. Full cost
Include direct materials/components, inbound freight/duties/nonrecoverable tax, direct labor (setup, procurement, communication, finishing, test and rework), outsourced operations, packaging/fulfillment, payment/channel fees, expected warranty/returns, measurable consumables and allocated overhead.

Full cost = direct materials + direct labor + outsourced operations + fulfillment + fees + expected rework/warranty + allocated overhead.

Measured actuals and estimates must be separate. Track scrap, recoverable material and yield.

## 3. Quote calculations
For net selling price P and variable cost V:
- Contribution = P - V.
- Contribution margin = (P - V) / P, where P > 0.
- Price for target contribution margin m = V / (1 - m), where 0 ≤ m < 1.
- Break-even units = period fixed costs / contribution per unit, only if contribution is positive.

Markup on cost is not the same as margin. Present indirect tax separately according to confirmed local rules.

Quotes specify scope, deliverables, exclusions, customer-supplied items, lead-time assumptions, payment milestones, expiry, change-order method, delivery, warranty boundary and acceptance criteria.

## 4. Service rate model
Required annual recovery = owner compensation target + annual operating overhead + applicable statutory costs + risk/investment reserve.

Practical billable hours = available working hours - administration - sales - training - maintenance - leave - nonbillable support.

Floor hourly rate = required annual recovery / practical billable hours.

This is a planning model, not a legal salary or tax computation. Do not assume every working hour is billable.

## 5. Tax control register
For each tax type/jurisdiction record authority, registration status (private identifier held securely), tax type/code, effective dates, authoritative rate source, taxable categories, input-tax recoverability, invoice requirements, filing frequency/due dates, payment/refund account, responsible reviewer, return evidence and unresolved questions.

Potential categories include VAT/GST/sales tax, income/profit tax, payroll/social contributions, withholding, import duties and local business levies, as applicable to the actual legal form and activities.

## 6. Tax safeguards
Never infer a rate from a neighboring country or generic example. Do not classify tax collected for an authority as revenue. Separate gross/net/tax and recoverable/nonrecoverable amounts only after eligibility is confirmed. Flag cross-border, digital, marketplace, import/export and mixed-use transactions for specialist review. Do not file returns or make tax payments without explicit authorization and qualified review.

A price is READY FOR CUSTOMER QUOTE only when BOM, labor, overhead method, fees, delivery, tax presentation, scope and assumptions are documented. Actual contribution is measured after delivery and collection.
