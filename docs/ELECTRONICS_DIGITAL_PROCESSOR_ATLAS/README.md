# Electronics, Digital Logic & Processor Engineering Atlas
**Atlas of Atlases ID:** `EKTA-ATL-000029`  

Document ID: EKTA-ATLAS-EDPA-0001  
Version: 0.1.0  
Status: PROPOSED / STRUCTURED RESEARCH BASELINE  
Parent: EKTA  
Primary integration: Hardware & Embedded Systems Engineering (HES)

## Mission
Create a source-traceable knowledge system for scientific foundations, electrical/electronic systems, digital logic, information representation, computer organization, processor engineering, embedded integration, measurement and verification.

## Knowledge layers
1. Scientific foundations: mathematics, physics, chemistry, materials, electromagnetism, thermodynamics, information theory and numerical methods.
2. Electrical/electronic systems: circuit theory, analog, mixed-signal, power, RF, sensors, signal integrity and EMC.
3. Digital systems: number representation, Boolean algebra, combinational/sequential logic, timing, memory, coding and programmable logic.
4. Computing and processors: computer organization, ISA, microarchitecture, CPU/GPU/DSP/NPU, memory hierarchy, interconnects and accelerators.
5. Embedded integration: MCU/MPU/SoC, firmware, RTOS, buses, industrial control, real-time systems and hardware/software interfaces.
6. Engineering practice: requirements, modeling, simulation, EDA, manufacturing, measurement, calibration, reliability, safety, testing, repair and obsolescence.

## Document map
- 01_SCIENTIFIC_FOUNDATIONS.md — mathematics, physics, chemistry and information theory.
- 02_CIRCUIT_AND_ELECTRONIC_SYSTEMS.md — circuit theory, analog, mixed-signal, power, RF and sensor systems.
- 03_DIGITAL_LOGIC_AND_INFORMATION_SYSTEMS.md — Boolean algebra, logic design, sequential systems, timing, coding and HDL.
- 04_COMPUTER_AND_PROCESSOR_ENGINEERING.md — computer organization, ISA, microarchitecture, memory and accelerators.
- 05_SYSTEM_DESIGN_AND_VERIFICATION.md — modeling, EDA, firmware, measurement, test, reliability and evidence.
- 06_STANDARDS_AND_SOURCE_FRAMEWORK.md — standards discovery, source hierarchy and provenance.
- 07_COVERAGE_AND_EXECUTION_ROADMAP.md — work packages, maturity and acceptance.
- [08 — Bus and interconnect architecture](08_BUS_AND_INTERCONNECT_ARCHITECTURE.md) — data, address, control, power and interconnect systems.

## Ownership and integration
- HES owns the integrated hardware/embedded engineering lifecycle and tool adapters.
- Semiconductor Atlas owns semiconductor device families, processor/MCU part catalogs, package/marking intelligence and fabrication records.
- EID owns evidence-led electronic component identification.
- PESA owns detailed power conversion and supply engineering.
- UEIL owns laboratory deployment, device capability and execution boundaries.
- EDPA owns cross-domain scientific theory, circuit/digital logic foundations and processor engineering theory.

Reuse EKTA's existing territories, domains, layers, knowledge types, identifiers, sources, claims, evidence and relation registries. Do not create a parallel taxonomy or component registry.

## Maturity
Initial status is PROPOSED / STRUCTURED RESEARCH BASELINE. A document is not evidence of exhaustive research or physical validation. Use PROPOSED, RESEARCHED, IMPLEMENTED, VERIFIED, VALIDATED, NOT_RUN and BLOCKED precisely.

## Engineering rules
Record source revision, units, conditions, assumptions, uncertainty and applicability. Separate theory, simulation, emulation, bench measurement and production validation. Physical actions require explicit authorization and reviewed safety procedures. Do not reproduce copyrighted standards or vendor documents without permission.


## Bus Architecture & Interconnect Engineering (BAIE)

BAIE defines the cross-domain bus and interconnect engineering model. It separates data, address and control transaction functions from electrical power distribution, and classifies shared buses, serial links, switched fabrics, bridges and on-chip interconnects. Start with [BAIE architecture](08_BUS_AND_INTERCONNECT_ARCHITECTURE.md) and its [document index](BUS_ARCHITECTURE/README.md). The machine-readable record contract is [bus-interface.schema.json](../../schemas/bus-interface.schema.json). BAIE reuses HES, EID, Semiconductor Atlas, PESA and UEIL authorities; it does not create a parallel component registry or taxonomy.

## RF engineering and antenna-art interface

CAEA's [Antenna Art & Electromagnetic Sculpture](../CREATIVE_ARTS_ATLAS/ANTENNA_ART_AND_ELECTROMAGNETIC_SCULPTURE.md) documents the creative application layer and candidate artwork prototypes. EDPA remains authoritative for electromagnetic and electronic foundations; detailed antenna design, RF simulation, measurement, EMC and regulatory claims require specialist RF sources and evidence. This cross-link does not transfer RF engineering ownership to CAEA or establish any prototype as calculated, simulated, measured or validated.
