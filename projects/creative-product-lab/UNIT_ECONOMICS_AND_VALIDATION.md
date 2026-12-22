# CPL — Unit Economics and Customer Validation

**Version:** 0.1.0  
**Status:** PROPOSED calculation and evidence protocol

## 1. Cost model

Record actual values for each build. Do not use estimated market prices as measured costs.

### Direct material and component cost

For each BOM line:

ExtendedCost_i = Quantity_i × ActualUnitCost_i

MaterialCost = sum(ExtendedCost_i) + InboundFreight + Duties + NonrecoverableTax

Track usable yield and scrap separately. For papier-mâché, record paper mass, binder/adhesive, water, coating, reinforcement, mold release, consumables and failed pieces.

### Labor cost

LaborCost = sum(TaskMinutes_j / 60 × LoadedHourlyRate_j)

Tasks include preparation, forming, drying/curing supervision where active labor is required, finishing, wiring, programming, assembly, test, packaging, customer communication and rework.

### Fully loaded variable cost

VariableCost = MaterialCost + LaborCost + OutsourcedOps + Packaging + PaymentFees + Delivery + ExpectedWarrantyCost + ReworkAllowance

Separate fixed overhead (workspace, tools, depreciation, connectivity and administration) from variable costs. State the allocation method.

### Contribution and break-even

ContributionPerUnit = NetSellingPrice - VariableCostPerUnit

ContributionMarginRate = ContributionPerUnit / NetSellingPrice

BreakEvenUnits = FixedCostsForPeriod / ContributionPerUnit

If contribution is zero or negative, break-even volume is not meaningful; revise price, design, process or stop.

For services, track billable hours versus total hours and include diagnosis, quoting, procurement, customer communication and rework.

## 2. Quote rule

A quote must be based on:
- measured prototype consumption;
- current supplier quotes and quote dates;
- observed build time;
- expected reject/rework rate;
- actual channel/payment costs;
- delivery and warranty assumptions;
- customer-specific customization.

Do not set price from material cost alone. Do not promise margin until all material cost categories and labor are included.

## 3. Customer discovery

For each product hypothesis:
- identify one narrow customer segment;
- prepare a neutral interview script;
- interview at least five reachable prospects before committing to a batch;
- ask about current behavior, alternatives, buying frequency, budget owner and previous spending;
- show a sample or mock-up only after the problem discussion;
- test price with a concrete quote, not a vague question about whether the idea is attractive;
- record negative responses and reasons.

Five interviews are an initial screening sample, not statistically representative market validation.

## 4. Evidence states

- PROPOSED: concept or plan exists.
- RESEARCHED: external or customer information has been collected but not independently validated.
- PROTOTYPED: a physical sample exists with revision and build record.
- VALIDATED: defined customer, quality, cost and repeatability gates have evidence.
- IMPLEMENTED: process or artifact exists in the project.
- NOT RUN: required test or discovery activity has not occurred.
- BLOCKED: a dependency or safety/compliance issue prevents progress.

Do not treat a prototype, social-media interest, verbal compliment or unpriced inquiry as proof of willingness to pay.

## 5. Product release gates

| Gate | Required evidence | Decision |
|---|---|---|
| G0 — Problem | Repeated problem from named target users; existing alternative documented | Continue discovery / stop |
| G1 — Feasibility | BOM, design review, supplier availability, hazard review | Build one prototype / redesign |
| G2 — Prototype | Build record, functional tests, material and thermal observations | Revise / proceed to user sample |
| G3 — Customer value | User evaluation, quote response and clear acceptance | Pilot / pivot |
| G4 — Economics | Actual cost, labor, waste, rework, delivery and support included | Quote / stop |
| G5 — Controlled batch | Repeatable process, inspection checklist, traceable units and returns process | Small batch / hold |
| G6 — Market release | Jurisdiction-specific legal, safety, labeling, rights and product-liability review | Release only when cleared |

## 6. Minimum evidence ledger fields

record_id, product_key, revision, date, customer_segment, evidence_type, source_or_customer_ref, claim, method, result, cost_currency, amount, unit, status, reviewer, limitations, next_action

Do not store personal customer data in public repository records. Keep private customer details in an appropriately protected system and publish only anonymized, permissioned evidence.
