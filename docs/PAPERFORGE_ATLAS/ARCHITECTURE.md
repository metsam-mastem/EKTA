# PAPERFORGE Domain Architecture

**Document ID:** EKTA-ARCH-PAPERFORGE-0001  
**Status:** PROPOSED  
**Revision:** 0.1.0

## 1. Architecture decision

Implement PAPERFORGE as a specialist domain module within EKTA's existing Modular Monolith and Git-native knowledge architecture. Do not create a separate repository, independent taxonomy, independent identity service, or new microservice at this stage.

Canonical data stays in EKTA. Runtime indexes, search facets, graph views, dashboards and exports are derived artifacts and must identify their source revision and generator version.

## 2. Logical components

| Component | Responsibility | Canonical EKTA location |
|---|---|---|
| Domain index | Scope, navigation and maturity | `docs/PAPERFORGE_ATLAS/` |
| Taxonomy crosswalk | Reuse territory/domain/layer/type/predicate registries | `taxonomy/` |
| Material records | Fibers, pulp, paper, board, inks, coatings and substrates | `encyclopedia/` specialist paths after review |
| Process records | Pulping, papermaking, printing, finishing and converting | `encyclopedia/` and `execution-lab/` |
| Research intake | Papers, standards, patents, vendor docs and source evidence | `research/`, `references/` |
| Engineering procedures | SOPs, test methods, setup sheets and work instructions | `execution-lab/`, `workflows/` |
| Data contracts | Material/process/product record validation | `schemas/` |
| Graph and search | Typed relationships and derived discovery views | Existing EKTA runtime and graph pipeline |
| Quality gates | Schema, IDs, references, links, tests and provenance | Existing EKTA validators and CI |

## 3. Layered architecture

1. **Physical layer:** fibers, sheets, substrates, inks, coatings, machine parts, tooling and printed artifacts.
2. **Process layer:** chemical/mechanical transformations, deposition, transfer, curing, drying, cutting and binding.
3. **Equipment/control layer:** presses, web handling, motion, thermal systems, sensors, machine control and inspection.
4. **Data/representation layer:** artwork, raster/vector assets, color profiles, job tickets, recipes, measurements and traceability.
5. **Application/product layer:** publications, packaging, labels, textiles, decorative surfaces, electronics and functional products.
6. **Production/operations layer:** planning, scheduling, costing, quality, maintenance, HSE, waste and delivery.

These are PAPERFORGE views mapped to EKTA's existing layer registry. They are not new global layer IDs.

## 4. Core entities and typed relationships

Entity candidates: Fiber, Pulp, PaperGrade, Substrate, Ink, Toner, Coating, Adhesive, SurfaceTreatment, PrintingProcess, FinishingProcess, Equipment, Tooling, ColorProfile, TestMethod, Metric, Defect, Product, WorkInstruction, ResearchSource and ProductionRun.

Reuse existing predicates where applicable: IS_A, PART_OF, USES, DEPENDS_ON, IMPLEMENTS, EXTENDS, CONTROLS, EXECUTES, OBSERVES, CONNECTS_TO, CONSUMES, PRODUCES, VERIFIED_BY, DEFINED_BY, ALTERNATIVE_TO, COMPETES_WITH, RELATED_TO, SUPERSEDES and DERIVED_FROM.

Do not add a predicate merely to make prose easier. If a new predicate is necessary, propose it through the shared taxonomy governance and validate all graph consumers.

## 5. Material-to-product traceability

A production record should connect:
- product specification and revision;
- substrate/material batch and supplier lot;
- ink/coating/adhesive batch and safety documentation;
- artwork and prepress revision;
- equipment identity, configuration and calibration;
- process parameters and environmental conditions;
- operator/workcell and timestamp;
- in-process and final inspection results;
- deviations, rework, waste and disposition;
- source records and applicable standards.

Sensitive supplier/customer data must not be placed in public canonical records without a data classification and access policy.

## 6. Integration strategy

- Reuse EKTA's shared identity, taxonomy, evidence, source, graph, runtime, search, workspace and governance systems.
- Integrate open-source tools through documented references first; adapter development follows a separate interface contract, license review and capability policy.
- Prefer file-based exchange (PDF/X, SVG, TIFF, PNG, ICC, CSV, JSON, DXF/SVG cut paths where applicable) with explicit version and validation.
- Keep machine actuation, heater/UV/laser control, press motion and chemical dosing outside any future AI execution path unless separately engineered with safety interlocks and human approval.

## 7. Quality attributes

Traceability, reproducibility, substrate/process compatibility, color consistency, dimensional stability, maintainability, safety, material efficiency, energy efficiency, recyclability, accessibility and economic viability.

## 8. Non-goals for v0.1

No print RIP, color engine, press controller, machine adapter, material formulation database with verified recipes, production scheduler, procurement integration or autonomous production execution is implemented by this domain documentation baseline.
