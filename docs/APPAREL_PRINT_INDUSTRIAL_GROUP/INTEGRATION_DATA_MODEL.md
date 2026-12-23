# Integration Data Model
## مدل داده مشترک سفارش و گردش کار بین دو واحد

## Design rule
A customer programme can be shared, but operational work orders, inventory ownership, routings, inspections and costs remain unit-specific. The integration contract coordinates the handoff; it does not create a duplicate ERP, graph or workflow engine.

## Core entities
| Entity | Purpose | Owner |
|---|---|---|
| Customer | Person or organization buying services | Existing customer/CRM authority |
| CustomerOrder | Commercial agreement and requested programme | Group commercial process |
| Deliverable | Individually specified product/service promised to customer | Relevant unit |
| WorkOrder | Executable production instruction | APPAREL or PRINT |
| ProductFamily | Controlled family reference | Shared product taxonomy |
| ArtworkAsset | Original, normalized and approved artwork revision | Design/prepress owner |
| MaterialLot | Identified fabric, media, ink, film, thread or trim lot | Stock-owning unit |
| RoutingOperation | Ordered work-centre step | Executing unit |
| QualityPlan / Inspection | Acceptance criteria and recorded results | Quality owner |
| Shipment | Packed deliverables and dispatch evidence | Fulfilment owner |
| CostLedgerEntry | Actual or allocated cost | Finance/unit controller |

## Identity and relationships
- `customer_order_id` identifies the commercial programme.
- `deliverable_id` identifies one promised output (for example jersey set, banner set or embroidered patch batch).
- `work_order_id` identifies one unit's executable work.
- A customer order may contain many deliverables; one deliverable may require linked work orders in both units.
- `parent_work_order_id` records a governed dependency/handoff, not a financial consolidation.
- `artwork_revision` points to a separately stored, immutable approved asset revision.
- Material lot IDs remain owned by the stock ledger of the responsible unit.

## Example: custom teamwear programme
1. Sales creates one customer order for a club.
2. Apparel creates a garment deliverable and APPAREL work order.
3. Print creates a decoration deliverable and PRINT work order, linked to the garment work order where the process requires it.
4. Artwork is approved once with revision identity and placement map.
5. Print records media/ink/transfer lots and process/QC evidence.
6. Apparel receives decorated panels or garments against a documented handoff inspection.
7. Apparel records sewing, final measurement and garment QC.
8. Group fulfilment verifies counts, personalization, packaging and shipment.
9. Finance reconciles each unit's costs and inter-unit service charges without double-counting consolidated revenue.

## Required invariants
- Never reuse an ID for a different object.
- Never overwrite approved artwork; create a new revision.
- Never silently substitute material or process.
- Keep units and currencies explicit in quantities and cost records.
- Separate estimated, quoted, standard and actual cost.
- Record status changes and approvals with actor, timestamp and evidence in a future runtime.
- Treat missing evidence and unresolved handoffs as visible blockers.
- Keep customer-supplied artwork rights and retention requirements explicit.

## Current implementation boundary
The JSON Schema defines a proposed interchange contract only. No order-management runtime, database, ERP, MES, authentication, customer portal or production machine integration is implemented by this documentation change.
