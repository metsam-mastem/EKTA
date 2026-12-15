# Electronics, Electrical, Robotics & Mechatronics Research Atlas

**Record ID:** EKTA-HES-RESEARCH-2026-12-15  
**Status:** RESEARCHED — initial public-source reconnaissance; coverage is bounded, not exhaustive  
**Parent:** `docs/HARDWARE_ENGINEERING/`  
**Work branch:** `research/electronics-robotics-mechatronics-atlas-2026-12-15`  
**Captured:** 2026-12-15

## Purpose

Extend the existing Hardware & Embedded Systems Engineering (HES) knowledge structure with a source-grounded map of electronics, electrotechnology, robotics and mechatronics. This package complements, and does not replace, the existing Electronics Digital Processor Atlas, EID, Power Supply atlas, Robotics Manufacturing Factory and HES source register.

## Research findings

1. **WLE (Wonderful Land Electronic)** is a Persian-language practical learning and project source. Its live navigation exposes courses, microcontroller projects, electronics education, robotics, IoT, software, component datasheets, sensors/modules, measurement, RF, motor drivers, power/UPS, and maker equipment. It is useful for discovering project patterns and instructional pathways; individual circuit designs and safety claims require independent validation.
2. **ECA** is a multi-function engineering ecosystem: component/tool supply, PCB manufacturing intake, import sourcing, technical forum and educational blog. Its forum is a potentially valuable corpus of field problems and troubleshooting knowledge; posts remain user-generated evidence and must be curated, attributed and technically checked.
3. **Official documentation should anchor normative technical facts.** Vendor and project documentation is preferred for pin limits, electrical ratings, API behavior, board compatibility and toolchain procedures. Community sources are discovery aids, not substitutes for primary specifications.
4. **Robotics architecture benefits from explicit hardware abstraction.** ROS 2 Control separates hardware components, state/command interfaces, resource management and controllers. This provides a useful integration pattern for EKTA's hardware/software boundary.
5. **Simulation, firmware build, and physical validation are separate evidence states.** A passing simulation or compile is not proof of safe physical behavior.

## Existing EKTA integration points

- `docs/HARDWARE_ENGINEERING/` — HES architecture, lifecycle, tool dossiers, skills and source register.
- `docs/ELECTRONICS_DIGITAL_PROCESSOR_ATLAS/` — circuits, digital logic, processor engineering and bus/interconnect architecture.
- `docs/HARDWARE_ENGINEERING/POWER_SUPPLY/` — power conversion, magnetics, simulation, safety and repair.
- `docs/ROBOTICS_MANUFACTURING_FACTORY/` — robotics architecture, component catalog, workflows and verification.
- `encyclopedia/electronics/eid/` — evidence-led component identification and datasheet verification.
- `schemas/hardware-digital-twin.schema.json`, `schemas/robotics-engine-manifest.schema.json` — existing machine-readable contracts.

## Files

- [Domain taxonomy](DOMAIN_TAXONOMY.md)
- [Source register](SOURCE_REGISTER.md)
- [Toolchain and integration landscape](TOOLCHAIN_LANDSCAPE.md)

## Curation and evidence rules

- Store source metadata, scope, access date, source class, supported claims, limitations and license notes.
- Do not mirror whole articles, books, datasheets, forum threads, paid courses or proprietary files into EKTA without explicit redistribution rights.
- Prefer concise original summaries, citations, technical abstractions and user-authored implementation notes.
- Separate manufacturer claims, community reports, independently reproduced results and EKTA tests.
- Preserve exact board, chip, tool, firmware and documentation versions where behavior is version-sensitive.
- Never mark an implementation or physical test as verified merely because a source describes it.

## Initial limitations

This is a first-pass public web reconnaissance, not a crawl of every page on WLE/ECA or every global electronics/robotics website. ECA blog/forum/PCB subdomains were discoverable from the parent site but direct page retrieval was blocked in this research environment. WLE category coverage was read from its live navigation; individual tutorials and downloadable project packages were not exhaustively audited. License terms and technical correctness of individual user-submitted projects remain unreviewed.
