# EKTA Semiconductor, Processor & Microcontroller Engineering Atlas
**Atlas of Atlases ID:** `EKTA-ATL-000019`  

**Work package:** EKTA-WP-HW-SEM-001  
**Document set:** 0.1.0  
**Status:** PROPOSED / RESEARCH BASELINE  
**Parent product:** Engineering Knowledge & Techniques Atlas (EKTA)  
**Canonical territories:** electronics-semiconductors; computer-architecture-processors; chip-design; pcb-electronic-systems; firmware-embedded-systems

## Mission

Build a source-traceable engineering atlas for identifying, classifying, understanding, testing, and documenting integrated circuits and semiconductor devices from early discrete-era and first-generation IC technologies through contemporary processors, microcontrollers, chipsets, SoCs, accelerators, and programmable logic.

This work package extends EKTA. It does not create a competing knowledge base, alter the approved 26-territory navigation model, or redefine EKTA's canonical taxonomy. It uses existing domains, layers, knowledge types, stable concept IDs, source provenance, and review states.

## Document map

| Document | Responsibility |
|---|---|
| [01 — Scope and taxonomy](01_SCOPE_AND_TAXONOMY.md) | Coverage boundaries, device families, classification axes |
| [02 — Identification protocol](02_IDENTIFICATION_PROTOCOL.md) | Repeatable bench procedure for unknown ICs |
| [03 — Device family atlas](03_DEVICE_FAMILY_ATLAS.md) | Historical and contemporary device families |
| [04 — Record and evidence model](04_RECORD_AND_EVIDENCE_MODEL.md) | Canonical records, claims, confidence, relations |
| [05 — Research sources](05_RESEARCH_SOURCES.md) | Manufacturer, standards, archive and tool references |
| [06 — Work packages and acceptance](06_WORK_PACKAGES_AND_ACCEPTANCE.md) | Delivery sequence, quality gates and validation |
| [07 — Historical timeline and lineages](07_HISTORICAL_TIMELINE_AND_LINEAGES.md) | Historical processor families and lineage rules |
| [08 — Processor architecture reference](08_PROCESSOR_ARCHITECTURE_REFERENCE.md) | ISA, microarchitecture, memory, boot and debug |
| [09 — Package and marking atlas](09_PACKAGE_MARKING_AND_PART_NUMBER_ATLAS.md) | Package, top-mark and order-code identification |
| [10 — Datasheet extraction](10_DATASHEET_EXTRACTION_AND_NORMALIZATION.md) | Evidence-preserving specification extraction |
| [11 — Lab testing and reverse engineering](11_LAB_TESTING_AND_REVERSE_ENGINEERING.md) | Safe lab and board-level investigation |
| [12 — Compatibility and obsolescence](12_COMPATIBILITY_SUBSTITUTION_AND_OBSOLESCENCE.md) | Replacement and lifecycle assessment |
| [13 — Fabrication and reliability](13_FABRICATION_RELIABILITY_AND_PACKAGING.md) | Semiconductor processes, packaging and failure mechanisms |
| [14 — Coverage matrix](14_DEVICE_FAMILY_COVERAGE_MATRIX.md) | Family completeness and maturity measurement |
| [15 — Representative device catalog](15_REPRESENTATIVE_DEVICE_CATALOG.md) | Source-backed historical and current seed records |
| [16 — Extended component catalog](16_EXTENDED_COMPONENT_CATALOG.md) | Analog, logic, memory and legacy platform records |

## Product placement

- **DISCOVERY:** collect board context, markings, photographs, package clues, candidate part numbers, datasheets, and measurement observations.
- **ENCYCLOPEDIA:** publish canonical device-family and component records with stable IDs and typed relationships.
- **DECISION LAB:** compare candidate identifications, substitutions, compatibility, obsolescence, and reuse feasibility.
- **EXECUTION LAB:** run safe inspection, measurement, programming, desoldering, and verification procedures.

## Non-negotiable engineering rules

1. A top-mark is an observation, not a confirmed part identity.
2. Package resemblance, pin count, logo, or a search-result match alone never proves identity.
3. Distinguish manufacturer, full ordering code, top-mark, family, silicon revision, package, and board reference designator.
4. Distinguish CPU/processor, MCU, chipset, SoC, DSP, GPU, NPU, FPGA, CPLD, memory IC, analog IC, and interface IC. These are not interchangeable labels.
5. Preserve conflicting evidence and candidate hypotheses. Do not silently force a single answer.
6. Never power an unknown IC or apply a programmer/debugger until pinout, supply range, interface and board context have been assessed.
7. Do not infer date, process node, architecture, or electrical ratings from package appearance.
8. Datasheets and official errata outrank reseller listings and unsourced pinout sites.
9. Record exact document revision, URL, access date, and relevant page/section.
10. A record's maturity status must reflect evidence; adding a file does not make it VERIFIED or VALIDATED.

## Relationship to existing EKTA architecture

The atlas uses the existing operational domains `semiconductor-ic`, `computer-engineering`, `electrical-electronic`, and `embedded-firmware`; existing layers `physical-implementation`, `hardware-architecture`, and `firmware-control`; and existing knowledge types such as `component`, `architecture`, `specification`, `method`, `standard`, `test`, `evidence`, and `implementation`.

Do not add a new territory or free-form taxonomy axis for this work package. If a genuinely missing controlled value is discovered, propose it through a separate taxonomy change with impact analysis and validator updates.

## Initial maturity statement

This document set defines scope and a research/identification method. It does not claim exhaustive global coverage, a complete part-number database, laboratory validation, or completed identification of any physical chip.
