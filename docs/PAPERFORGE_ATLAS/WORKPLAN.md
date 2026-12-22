# PAPERFORGE Workplan and Acceptance Gates

**Baseline:** v0.1.0 — domain architecture and source discovery  
**Status:** PROPOSED

## Work packages

| ID | Work package | Deliverable | Acceptance gate |
|---|---|---|---|
| PF-WP-001 | Domain and taxonomy integration | Scope, taxonomy crosswalk, architecture | Existing taxonomy IDs preserved; new domain registered and valid |
| PF-WP-002 | Paper/fiber encyclopedia | Material classes and grade passport | Source-backed definitions, test methods, no invented specs |
| PF-WP-003 | Printing process encyclopedia | Process comparison and defect taxonomy | Transfer mechanism, substrate compatibility and control variables distinguished |
| PF-WP-004 | Color and ink engineering | Color model, measurement, ink/coating records | Conditions, units, measurement and safety context explicit |
| PF-WP-005 | Production workflow | Prepress/press/postpress and job traceability | Inputs, outputs, parameters and approval gates defined |
| PF-WP-006 | Test and metrology | Test catalog and measurement record | Method edition, conditioning, uncertainty and instrument traceability |
| PF-WP-007 | Research and source registry | Curated primary-source register | Source type, date, scope, access and limitations recorded |
| PF-WP-008 | Open-source ecosystem | Tool and equipment catalog | Upstream, version, license and integration status checked |
| PF-WP-009 | Workshop implementation | CAD, BOM, risk analysis and SOP | Design review, safety, calibration and functional test evidence |
| PF-WP-010 | Product commercialization | Product portfolio and unit economics | Paid-demand evidence and repeatable quality gate |

## Delivery phases

### Phase 0 — Domain integration
Register domain, architecture, navigation, continuity and evidence boundaries.

### Phase 1 — Technical knowledge
Develop material/process/color/equipment/test records with source and version traceability.

### Phase 2 — Engineering specifications
Create material passports, process sheets, compatibility matrices, defect records, equipment specifications and cost models.

### Phase 3 — Workshop prototype
Select one low-risk process, define a bounded workcell, design fixtures/equipment, create BOM and HSE plan, build prototype and verify repeatability.

### Phase 4 — Product pilot
Choose one market segment, create samples, obtain customer feedback/quotes, calculate actual unit economics and validate production route.

### Phase 5 — Industrialization
Only after pilot evidence: automation, production scheduling, SPC, maintenance, quality systems and capacity planning.

## Definition of done

A work package is complete only when its artifacts exist in the canonical repository, source and license boundaries are documented, schemas and IDs validate, links resolve, tests run on the exact revision, acceptance evidence is attached, deviations are recorded and the continuity handoff is updated.

## Initial recommended pilot

A low-capital short-run print and finishing cell: digital artwork/prepress + outsourced digital print + in-house trimming, creasing, assembly and packaging. This avoids premature machinery investment while validating demand, design-to-delivery workflow, material yield, quality and cost. It is a proposed pilot, not an implemented workcell.
