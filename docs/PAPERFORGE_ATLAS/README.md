# PAPERFORGE ATLAS — Paper, Printing, Color and Surface Engineering

**Document ID:** EKTA-DOM-PAPERFORGE-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED — additive domain architecture and research baseline  
**Owner:** EKTA  
**Created:** 2026-12-10  
**Canonical repository:** https://github.com/metsam-mastem/EKTA  
**Implementation branch:** `feat/paper-print-color-atlas-v0.1`

## 1. Purpose

PAPERFORGE is EKTA's integrated specialist domain for paper, pulp, fibers, printing, color reproduction, inks, coatings, surface modification, finishing, packaging, print production, printed functional materials, and related manufacturing systems. It connects scientific foundations to engineering specifications, workshop procedures, industrial production, quality assurance, and product development.

PAPERFORGE is a domain workstream inside EKTA, not a separate knowledge repository, duplicate taxonomy, or independent product platform. Canonical knowledge remains Git-native and uses EKTA's existing identity, taxonomy, evidence, provenance, schema, graph, governance, and continuity contracts.

## 2. Scope

1. Fiber, pulp, cellulose, recycled fiber, paper and paperboard science.
2. Paper machine operations, converting, finishing and packaging substrates.
3. Printing physics, print process families, prepress, press engineering and postpress.
4. Color science, color measurement, color management, inks, toners and functional fluids.
5. Coatings, primers, adhesives, lamination, surface energy and substrate preparation.
6. Manual, craft, fine-art, digital, commercial, industrial and hybrid printing.
7. Textile, ceramic, glass, metal, polymer, wood and construction-surface printing.
8. Printed electronics, printed sensors, functional paper and additive manufacturing.
9. Equipment, tooling, automation, robotics, inspection and production data.
10. Testing, metrology, process control, safety, sustainability and circularity.
11. Product engineering, workshop deployment, cost models and commercialization.
12. Research literature, patents, standards, open-source software and reproducible implementations.

## 3. Out of scope and boundaries

- No claim that every technology, material, standard, machine or recipe is exhaustively covered.
- No production-ready chemical formulation is provided without hazard, compatibility and process validation.
- No food-contact, medical, electrical-safety, security-printing or regulatory conformity claim without applicable evidence.
- External source code, assets, datasets and documents are not copied or relicensed by reference alone.
- Vendor products remain independently owned systems; future adapters require explicit contracts and license review.
- High-risk industrial processes are documented with appropriate safety boundaries and are not authorized for unsupervised execution.

## 4. EKTA classification crosswalk

PAPERFORGE reuses the independent classification axes. It proposes one operational domain value, `paper-print-color-engineering`, mapped to the existing `mechanical-materials-manufacturing` and `applied-interdisciplinary-engineering` territories. Existing territory/domain IDs are not renamed or reassigned.

Primary existing domain relationships include:
- `materials-manufacturing`
- `media-graphics-simulation`
- `electrical-electronic`
- `chemical-process-engineering` is not currently registered; chemical engineering content remains represented through material/process records and must not be tagged with an invented ID.
- `testing-verification-validation-quality`
- `control-automation`
- `product-project-engineering`
- `documentation-standards-governance`

A new domain value is additive and requires review against current taxonomy validation. Territory is navigation; domain is discipline; layer is abstraction; knowledge type is semantic record kind.

## 5. Workspaces and lifecycle

- DISCOVERY: source intake, claims, papers, standards, patents, vendor documents and open-source projects.
- ENCYCLOPEDIA: canonical material, process, equipment, technology, standard and concept records.
- DECISION LAB: substrate/process/ink/equipment comparisons, trade-offs, risk and cost decisions.
- EXECUTION LAB: controlled procedures, work instructions, experiments, test plans, production checklists and evidence.

Lifecycle: Discover → Capture → Normalize → Classify → Model → Source → Review → Decide → Execute → Measure → Verify → Learn.

## 6. Domain modules

See [DOMAIN_TAXONOMY.md](DOMAIN_TAXONOMY.md), [PAPER_AND_FIBER_ENGINEERING.md](PAPER_AND_FIBER_ENGINEERING.md), [PRINTING_PROCESS_ENGINEERING.md](PRINTING_PROCESS_ENGINEERING.md), [COLOR_AND_INK_ENGINEERING.md](COLOR_AND_INK_ENGINEERING.md), [PREPRESS_POSTPRESS_PRODUCTION.md](PREPRESS_POSTPRESS_PRODUCTION.md), [TESTING_METROLOGY_HSE.md](TESTING_METROLOGY_HSE.md), [RESEARCH_REGISTER.md](RESEARCH_REGISTER.md), [OPEN_SOURCE_EQUIPMENT.md](OPEN_SOURCE_EQUIPMENT.md), [PRODUCT_AND_COMMERCIALIZATION.md](PRODUCT_AND_COMMERCIALIZATION.md), and [WORKPLAN.md](WORKPLAN.md).

## 7. Record model

Each canonical record must carry stable identity, canonical name, revision, status, domain/layer/type classification, aliases, evidence sources, confidence, applicable context, limitations, and verification state. Material and process-specific schemas are proposed in `schemas/`; they do not supersede EKTA's canonical concept schema.

Required record families:
- Material / substrate / fiber / pulp / paper grade
- Process / operation / workflow / recipe specification
- Equipment / machine / tooling / component
- Ink / coating / adhesive / functional material
- Standard / test method / metric / defect mode
- Product / package / application / manufacturing cell
- Research claim / source / patent / open-source implementation
- Decision / experiment / verification record

## 8. Maturity and evidence rules

The domain baseline is **PROPOSED**. Source discovery is **RESEARCHED** only where an explicit source record exists. No lab test, machine build, material formulation, industrial qualification, production run, regulatory assessment or market validation is claimed by this documentation change.

Use EKTA's statuses: PROPOSED, RESEARCHED, VERIFIED, IMPLEMENTED, VALIDATED, NOT_RUN, BLOCKED, DEPRECATED. Record exact source edition/version and access date. Distinguish vendor statements, standards, academic results, reproducible tests and independent validation.

## 9. Acceptance criteria for v0.1

- Domain has a single entry point and explicit scope/boundaries.
- Existing EKTA taxonomy axes and stable IDs are preserved.
- Modules, lifecycle, evidence rules, standards strategy and implementation plan are documented.
- Research sources are traceable and their limitations stated.
- No external code/assets are vendored.
- Documentation, taxonomy, identifier, link and repository CI gates pass on the exact PR head.
