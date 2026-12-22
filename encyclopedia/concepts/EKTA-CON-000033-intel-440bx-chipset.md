---
id: EKTA-CON-000033
canonical_name: Intel 440BX AGPset
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains: [computer-engineering, semiconductor-ic, electrical-electronic]
layers: [hardware-architecture, physical-implementation]
knowledge_types: [component, architecture, specification, evidence]
aliases: [440BX, Intel 82443BX Host Bridge, 82443BX AGPset]
confidence: medium
sources:
  - id: INTEL-440-ARCHIVE
    url: https://www.intel.com/design/archives/chipsets/440/index.htm
    title: Intel 440 Chipset Family Technical Documentation Archive
    source_type: manufacturer_historical_documentation
    accessed: 2026-12-02
    relevance: 440BX family documentation, host bridge and platform reference schematics
---
# Intel 440BX AGPset

## Definition
The Intel 440BX AGPset is a legacy PC platform chipset family associated with Pentium II-era systems and the 82443BX host bridge/controller.

## Scope
This record describes the platform chipset family. The 440BX platform includes multiple supporting devices and board-level design choices; the chipset is not a single universal package or complete motherboard.

## Purpose
It provides processor, memory and peripheral platform connectivity for compatible PC motherboard designs.

## Role
The 440BX chipset occupies a platform-controller role between the processor, memory subsystem, AGP graphics and I/O controller components.

## Mechanism
The platform's functions are distributed across host-bridge and companion I/O controller devices. Exact topology, bus support, memory limits, clocking and electrical requirements must be taken from the specific Intel datasheet, design guide and specification updates.

## Trade-offs
It is important for historical PC repair and chipset reverse engineering, but compatibility depends on processor, board routing, BIOS, memory modules, clock configuration and companion I/O controller.

## Verification
Use Intel's archived chipset datasheets, design guides, schematics and specification updates. Identify the exact 82443BX/companion device marking and stepping; do not identify an entire 440BX motherboard solely from one chip.
