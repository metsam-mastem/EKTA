# Apparel & Sportswear Manufacturing Atlas
## اطلس مهندسی پوشاک، منسوجات و تولیدات ورزشی

**Atlas ID:** EKTA-ATL-000013  
**Version:** 0.1.0  
**Status:** DOCUMENTED — foundation  
**Canonical owner:** Apparel Manufacturing Atlas  
**Parent:** EKTA Atlas of Atlases  
**Related atlas:** Printing & Graphics Manufacturing Atlas (EKTA-ATL-000014)

## Mission
Provide an evidence-led engineering encyclopedia and operating reference for the design, development, sourcing, manufacture, decoration, testing, packaging and commercial delivery of apparel, sportswear, martial-arts clothing and wearable accessories.

This atlas defines knowledge and production-system boundaries. It does not claim that EKTA owns, operates or has validated a physical factory, machinery, suppliers, certifications or production capacity.

## Scope
- Apparel product architecture: sportswear, teamwear, martial-arts uniforms, training, fitness, outdoor, workwear, leisurewear and accessories.
- Textile and material engineering: fibres, yarns, knits, wovens, elastics, membranes, coatings, finishes and trims.
- Product engineering: requirements, technical packs, fit, sizing, pattern development, grading, samples and BOMs.
- Manufacturing: spreading, marker planning, cutting, sewing, joining, bonding, finishing and packing.
- Decoration: sublimation, screen print, DTF, DTG, heat-transfer vinyl, embroidery, labels and patches.
- Quality: dimensional, seam, tensile, abrasion, pilling, colourfastness, shrinkage, wash, comfort and use-case testing.
- Factory planning: routing, capacity, costing, traceability, maintenance, waste and production control.
- Commercial models: OEM, ODM, private label, team programs, custom orders, wholesale and direct-to-consumer.

## Exclusions and boundaries
- Detailed print-engine chemistry, large-format signage and print-shop workflow are owned by EKTA-ATL-000014.
- Paper, pulp and packaging substrate science remain cross-referenced to PAPERFORGE.
- This atlas does not replace legal, safety, sports-federation or product-certification review.
- Protective equipment and PPE require a separate hazard, performance and conformity assessment; ordinary sportswear claims must not be presented as protective certification.

## Engineering value stream
`Brief → Requirements → Material selection → Tech pack → Pattern → Prototype → Fit approval → Costing → Pre-production sample → Production planning → Cutting → Decoration → Sewing → QC → Pack → Delivery → Feedback`

For sublimated cut-and-sew sportswear, decoration commonly occurs on fabric panels before final sewing. For finished-garment DTF/DTG/embroidery workflows, decoration is routed according to substrate, construction, heat tolerance and design.

## Knowledge architecture
1. Product families and use cases.
2. Material and component encyclopedia.
3. Pattern, fit and garment-construction methods.
4. Machinery and process capability register.
5. Quality plans, test methods and acceptance criteria.
6. Costing, capacity and production planning.
7. Supplier, source and evidence records.
8. Work instructions, templates and sample records.

## Canonical records
- Product families: `data/apparel-print/product-family-catalog.json`
- Product record contract: `schemas/apparel-print/product-family.schema.json`
- Integrated group model: `docs/APPAREL_PRINT_INDUSTRIAL_GROUP/README.md`
- Process architecture: `docs/APPAREL_MANUFACTURING_ATLAS/PROCESS_ARCHITECTURE.md`
- Machinery atlas: `docs/APPAREL_MANUFACTURING_ATLAS/MACHINERY_AND_CAPABILITY.md`
- Quality engineering: `docs/APPAREL_MANUFACTURING_ATLAS/QUALITY_ENGINEERING.md`
- Sources and research register: `docs/APPAREL_PRINT_INDUSTRIAL_GROUP/SOURCES.md`

## Maturity and evidence
| Dimension | State | Meaning |
|---|---|---|
| Scope and architecture | DOCUMENTED | Initial bounded atlas structure exists |
| Knowledge coverage | PARTIAL | Foundation only; not exhaustive |
| Runtime | NOT IMPLEMENTED | No factory ERP/MES or product configurator claimed |
| Industrial validation | NOT RUN | No physical production or machine trials performed |
| Standards mapping | RESEARCH REQUIRED | Applicable editions and jurisdiction must be verified per product |

## Integration rules
- Reuse EKTA taxonomy, stable identities, evidence and governance.
- Do not create duplicate global taxonomies, source registries, graph stores or workflow engines.
- Keep apparel and print as distinct operational cost/profit centres.
- Connect them through typed service relationships, shared order identity and provenance.
- Preserve source licensing and distinguish vendor claims from independent test evidence.

## Roadmap
1. Validate taxonomy, schema and source provenance.
2. Expand product/material/process records with evidence.
3. Add machine capability and process-selection matrices.
4. Develop sample tech-pack and QC templates.
5. Prototype a local product/order configurator using existing EKTA workbench/runtime contracts.
6. Only then assess ERP/MES, CAD/CAM and machine integrations.

## Entry points
- [Process architecture](PROCESS_ARCHITECTURE.md)
- [Product families](PRODUCT_FAMILIES.md)
- [Materials and textile engineering](MATERIALS_AND_TEXTILE_ENGINEERING.md)
- [Machinery and capability](MACHINERY_AND_CAPABILITY.md)
- [Quality engineering](QUALITY_ENGINEERING.md)
- [Integrated group model](../APPAREL_PRINT_INDUSTRIAL_GROUP/README.md)
- [Print atlas](../PRINTING_MANUFACTURING_ATLAS/README.md)
