# Printing & Graphics Manufacturing Atlas
## اطلس مهندسی چاپ، چاپخانه و تولیدات گرافیکی

**Atlas ID:** EKTA-ATL-000014  
**Version:** 0.1.0  
**Status:** DOCUMENTED — foundation  
**Canonical owner:** Printing & Graphics Manufacturing Atlas  
**Parent:** EKTA Atlas of Atlases  
**Related atlas:** Apparel & Sportswear Manufacturing Atlas (EKTA-ATL-000013)

## Mission
Create a source-backed engineering encyclopedia and operational reference for print production, textile decoration, large-format graphics, signage, finishing and print-shop business operations.

This atlas documents processes and decision criteria. It does not claim ownership of equipment, production capability, current supplier pricing, legal compliance or validated print durability.

## Scope
- Prepress, artwork preparation, colour management, RIP and workflow.
- Textile printing: screen, sublimation, direct-to-textile, DTF, DTG, heat-transfer vinyl and embroidery interfaces.
- Commercial print: offset, digital toner/inkjet and specialty processes.
- Large format: banner, compatible films, self-adhesive media, display graphics and signage.
- UV and specialty printing on compatible substrates.
- Finishing: lamination, trimming, contour cutting, hemming, eyelets, mounting, folding and packing.
- Print engineering: inks, films, papers, substrates, profiles, curing/fixation and environmental controls.
- Print-shop operations: quoting, job tickets, scheduling, nesting, yield, waste, maintenance and customer approval.

## Exclusions
- Garment pattern, fit, sewing and apparel product engineering belong to EKTA-ATL-000013.
- Paper and pulp science are cross-referenced to PAPERFORGE.
- Advertising strategy and customer acquisition are not substitutes for print process engineering.
- No machine-specific performance or price is assumed without a dated source and local quotation.

## Process architecture
`Brief → Artwork intake → Preflight → Substrate/ink/process selection → Proof → Customer approval → RIP/imposition → Setup → Print → Cure/fix → Finish → Inspection → Pack/install/deliver → Job closeout`

## Canonical records
- Product family and method index: `data/apparel-print/product-family-catalog.json`
- Record contract: `schemas/apparel-print/product-family.schema.json`
- Method selection: `METHOD_SELECTION.md`
- Machinery: `MACHINERY_AND_CAPABILITY.md`
- Shop operations and costing: `PRINT_SHOP_OPERATIONS.md`
- Integrated group model: `../APPAREL_PRINT_INDUSTRIAL_GROUP/README.md`
- Research register: `../APPAREL_PRINT_INDUSTRIAL_GROUP/SOURCES.md`

## Method selection principles
There is no universally best print method. Choose by substrate/fibre, garment construction, artwork complexity, colour count, run length, personalization, required hand feel, durability, production speed, setup cost, consumables, ventilation/chemical controls and downstream finishing.

## Maturity
| Dimension | State |
|---|---|
| Scope and architecture | DOCUMENTED |
| Knowledge coverage | PARTIAL |
| Runtime / print MIS | NOT IMPLEMENTED |
| Physical trials | NOT RUN |
| Supplier/machine verification | NOT RUN |
| Standards and legal mapping | RESEARCH REQUIRED |

## Integration
The print atlas owns print-process detail; apparel owns garment/product detail. A combined order may create separate print and apparel work orders with a shared customer order ID, artwork revision, material lot references and quality handoff. This prevents duplicated ownership and preserves cost transparency.

## Entry points
- [Method selection](METHOD_SELECTION.md)
- [Machinery and capability](MACHINERY_AND_CAPABILITY.md)
- [Print-shop operations](PRINT_SHOP_OPERATIONS.md)
- [Integrated group model](../APPAREL_PRINT_INDUSTRIAL_GROUP/README.md)
