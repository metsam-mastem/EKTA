# EKTA Hardware & Embedded Systems Engineering (HES)

**Document ID:** EKTA-HES-CHARTER-0001  
**Status:** PROPOSED — architecture and research baseline  
**Parent:** EKTA  
**Work branch:** `feat/hardware-embedded-engineering-continuity`  
**Created:** 2026-12-09

## 1. Purpose

HES is a proposed specialist engineering workstream within EKTA. It connects electronics knowledge, component intelligence, circuit design, PCB engineering, simulation, firmware, embedded Linux, device interaction, testing, measurement, and engineering evidence.

HES is not a new independent knowledge repository and is not a plan to rewrite Altium Designer, Proteus, Arduino or Raspberry Pi software. It is an EKTA-owned knowledge and workflow layer that interoperates with mature tools through explicit, replaceable adapters.

## 2. Product thesis

The intended lifecycle is:

`Question → Requirements → Architecture → Component Selection → Schematic → Simulation → PCB → Firmware → Build → Flash → Test → Measure → Verify → Learn`

The lifecycle is iterative. A failed simulation, an unavailable component, a board revision, or a measurement that contradicts a model returns to the appropriate research/design stage. No failure or rejected hypothesis is silently discarded.

## 3. Scope

HES covers:
- Electronics fundamentals, analog/digital/mixed-signal and power electronics.
- Components, packages, markings, datasheets, pinouts and component provenance.
- Circuit architecture, schematic capture and design-rule constraints.
- PCB stack-up, footprints, placement, routing, manufacturing outputs and DFM/DFT.
- Circuit simulation, mixed-signal simulation and co-simulation.
- MCU, MPU, FPGA and embedded compute platforms.
- Firmware, bootloaders, board support, HAL, drivers, RTOS and embedded Linux.
- Arduino development ecosystem and Raspberry Pi hardware/software ecosystem.
- Instrumentation, signal acquisition, signal processing, hardware-in-the-loop and validation.
- Hardware/software interfaces, versioned design artifacts and digital-twin representations.

Out of scope for the initial slice:
- Reimplementation of commercial EDA or simulation products.
- Unattended electrical actuation or flashing of physical devices.
- Automatic approval of component identity, safety, electrical ratings or design correctness.
- Unlicensed redistribution of vendor software, libraries, models, datasheets or project assets.
- Claims of complete reverse engineering without evidence and bounded scope.

## 4. Relationship to existing EKTA

HES is subordinate to EKTA's approved identity, governance, taxonomy, stable-ID policy, source hierarchy, evidence model, continuity protocol and four workspaces.

It must reuse, not fork:
- The 26 engineering territories and existing operational domains.
- Existing engineering layers and knowledge-type registries.
- EID for evidence-led electronic component identification.
- Semiconductor atlas for device and semiconductor knowledge.
- Existing source, claim, decision, test and evidence conventions.
- EKTA Studio's proposed tool-adapter model.
- Existing orchestration, repository maps, schemas and validators.

HES does not create a parallel master taxonomy or a second component identity system. HES may define specialist schemas only where they add domain-specific fields and link to existing canonical records.

## 5. Core capabilities (target architecture, not current implementation claims)

1. **Component Intelligence** — normalized component records, manufacturer identity, package, markings, datasheets, lifecycle and evidence; reuse EID.
2. **Circuit Architect** — circuit requirements, functional blocks, netlists, interfaces, constraints and design rationale.
3. **PCB Engineering** — board stack-up, footprint mapping, placement/routing constraints, ERC/DRC and manufacturing package traceability.
4. **Simulation Orchestrator** — simulator discovery, model/library management, reproducible jobs, input manifests and result ingestion.
5. **Firmware Factory** — board/core/package selection, source, dependency lock, build, upload and serial/debug workflows.
6. **Device & Edge Manager** — device inventory, OS/image metadata, GPIO and bus capabilities, connection state and remote job handoff.
7. **Signal Intelligence** — sampling, filtering, transforms, spectral/time-domain analysis, calibration, uncertainty and hardware/software partitioning.
8. **Verification & Test** — requirements-to-design-to-test traceability, SIL/PIL/HIL, test fixtures, measurements, anomalies and acceptance.
9. **Hardware Digital Twin** — version-linked model of components, connectivity, firmware, board revisions, expected behavior and observed measurements.
10. **Engineering Knowledge Graph** — typed links across concepts, requirements, components, designs, simulation runs, firmware builds, devices, tests, evidence and decisions.

## 6. Four tool ecosystems

| Ecosystem | Primary role in HES | Candidate integration boundary |
|---|---|---|
| Altium Designer | Schematic, PCB, libraries, rules, manufacturing outputs | Native project/file exchange; documented scripting/API/SDK only where licensed and available; export/import adapters |
| Proteus Design Suite | Circuit and MCU-oriented simulation; ISIS/ARES workflows | Documented project formats and automation interfaces; controlled export/result ingestion; manual handoff if no supported API |
| Arduino | MCU board/core/package/library/build/upload ecosystem | Arduino CLI and documented package/index formats; build/upload adapters with explicit device permission |
| Raspberry Pi | SBC hardware, Raspberry Pi OS/Linux, GPIO and edge runtime | SSH/local agent, OS/device inventory, documented GPIO and bus interfaces, reproducible provisioning |

The table identifies research targets, not verified integration support. Each capability must be checked against the exact product edition/version, operating system, license and documentation.

## 7. Integration principles

- **Integrate, don't monolithize:** preserve mature external engines and their native project formats.
- **Local-first:** core knowledge and workflows remain usable from a local clone; cloud APIs are optional.
- **Replaceable adapters:** no subsystem depends on one vendor-specific adapter contract.
- **Git is canonical:** source designs, manifests, schemas, decisions and text-based evidence are versioned in Git; binary artifacts use documented size/storage policy and content hashes.
- **Provenance by default:** every imported model, library, datasheet, generated artifact and test result records origin, version, license and hash where possible.
- **Evidence before status:** proposed design, simulated design, built board and physically verified board are distinct states.
- **Human approval for hardware actions:** flashing, programming, energizing, calibration, destructive writes and publication require explicit capability grants and safe procedures.
- **No destructive expansion:** add paths and capabilities; preserve prior records, identifiers, files and history.

## 8. Maturity vocabulary

- `PROPOSED`: architectural idea awaiting review.
- `RESEARCHED`: source review recorded, but no working adapter necessarily exists.
- `IMPLEMENTED`: code or documents exist.
- `VERIFIED`: a named test passed on an exact commit and environment.
- `VALIDATED`: acceptance criteria met in recorded conditions.
- `NOT_RUN`: test or real-device action not performed.
- `BLOCKED`: external dependency, permission, hardware or licensing gate prevents progress.

A successful documentation CI run does not mean an EDA adapter, simulator, firmware build or physical device has been tested.

## 9. Initial acceptance criteria

- HES is discoverable from EKTA navigation and continuity materials.
- EID and semiconductor records remain the authoritative sources for their current domains.
- All four tool ecosystems have bounded research dossiers and source registers.
- Adapter contracts declare capabilities, permissions, formats, versions, health, cancellation, outputs and evidence.
- No proprietary software or unlicensed asset is redistributed.
- At least one end-to-end demonstration is selected only after research and safety review.
- Every claimed execution result is reproducible from a manifest and linked evidence.
- Existing repository paths, IDs, records and open PRs remain intact.

## 10. Immediate next steps

1. Complete repository-wide HES/EID/semiconductor/Studio crosswalk and namespace review.
2. Research Altium, Proteus, Arduino and Raspberry Pi independently from primary sources.
3. Record supported and unsupported automation interfaces by version/edition.
4. Define the HES domain data model and typed traceability contract.
5. Select one safe, low-voltage, low-complexity pilot only after source and safety review.
6. Implement read-only inventory and project inspection before write/execute adapters.
7. Add CI validators and regression tests before enabling any physical-device operation.

## 11. Non-goals and unresolved decisions

- HES name and exact identifier allocation remain proposed until namespace scan and owner review.
- Whether a new top-level `projects/hes/` path is necessary remains open; the existing physical tree must be inspected first.
- Altium/Proteus exact versions, OS support, API entitlements and file-format contracts remain to be researched.
- Arduino board/package and Raspberry Pi model/OS baselines remain unspecified.
- No simulator or EDA tool is selected as the single source of truth.
- License of the EKTA repository remains undecided; no redistribution permission is implied.

## 12. Related EKTA authorities

- [Master handoff](../MASTER_HANDOFF.md)
- [Unified architecture](../UNIFIED_ARCHITECTURE.md)
- [Repository map](../REPOSITORY_MAP.md)
- [EKTA Studio adapter strategy](../EKTA_STUDIO/TOOL_ADAPTERS.md)
- [EID](../../encyclopedia/electronics/eid/README.md)
- [Semiconductor atlas](../semiconductor-atlas/)
- [Agent operating contract](../../AGENTS.md)


## 13. Initial research dossiers

A first official-documentation pass has now been captured in separate files:
- [Altium Designer dossier](ALTIUM_DESIGNER_DOSSIER.md)
- [Proteus Design Suite dossier](PROTEUS_DOSSIER.md)
- [Arduino ecosystem dossier](ARDUINO_DOSSIER.md)
- [Raspberry Pi ecosystem dossier](RASPBERRY_PI_DOSSIER.md)
- [Primary source register](SOURCE_REGISTER.md)

These are initial, bounded source reviews. They are not complete reverse engineering, product installation tests, adapter implementations or independent performance validation.


## 14. Expanded HES architecture and intelligence links

- [Integrated engineering lifecycle](INTEGRATED_LIFECYCLE.md)
- [Nine-subsystem catalog and Hardware Digital Twin](MODULE_CATALOG.md)
- [EKTA understanding model](../EKTA_INTELLIGENCE/UNDERSTANDING_MODEL.md)
- [Plugin orchestration control plane](../PLUGIN_ORCHESTRATION/README.md)
- [Seven parallel workstreams](../../orchestration/HES_PARALLEL_WORKSTREAMS.yml)

The seven tracks are recorded as separate but coordinated work packages. Plugin orchestration supplies dependency-aware planning; it does not yet execute vendor adapters or physical-device operations.

## 15. Machine-readable digital twin contract

The proposed Hardware Digital Twin data contract is defined in [hardware-digital-twin.schema.json](../../schemas/hardware-digital-twin.schema.json). It is revision-aware and keeps expected behavior, simulation, firmware, physical measurement, deltas and provenance distinct. No canonical HES ID prefix is allocated by this schema.


### HES Embedded Workbench

The first executable slice is available at [HES Embedded Workbench](EMBEDDED_WORKBENCH.md): validated ESP32 and ATmega8A reference profiles, a 20-lab catalog, read-only API, pin inspector and a bounded behavioral GPIO demo. It does not compile or flash firmware and does not access physical hardware.

## PESA — Power Electronics & Supply Engineering Atlas

PESA is a specialist HES domain for power conversion, power supplies, magnetics, control, simulation, measurement, verification and repair. It reuses EID and the semiconductor atlas for canonical component identity; it does not create a parallel component registry.

Start with [PESA domain map](POWER_SUPPLY/README.md), [engineering workflow](POWER_SUPPLY/02_ENGINEERING_DESIGN_WORKFLOW.md), [topology atlas](POWER_SUPPLY/03_TOPOLOGY_ATLAS.md) and [safety/standards guide](POWER_SUPPLY/06_SAFETY_STANDARDS_COMPLIANCE.md). The first software calculator covers idealized buck CCM estimates only. It is not a substitute for non-ideal simulation, worst-case analysis, measurement or a safety review.


## Smart Home & Building Automation Engineering

The Smart Home & Building Automation specialization is registered as an additive HES domain. It reuses HES component intelligence, embedded systems, PCB, firmware, device management, verification, source provenance and safety authorities. It does not create a separate electronics catalog or automation runtime.

- [SBHAE domain index](SMART_BUILDING_AUTOMATION/README.md)
- [System architecture](SMART_BUILDING_AUTOMATION/ARCHITECTURE.md)
- [Functional module catalog](SMART_BUILDING_AUTOMATION/MODULE_CATALOG.md)
- [Protocol and interface matrix](SMART_BUILDING_AUTOMATION/PROTOCOL_MATRIX.md)
- [Safety and verification requirements](SMART_BUILDING_AUTOMATION/SAFETY_AND_VERIFICATION.md)
- [Implementation roadmap](SMART_BUILDING_AUTOMATION/IMPLEMENTATION_ROADMAP.md)
- [Primary source register](SMART_BUILDING_AUTOMATION/SOURCE_REGISTER.md)

The documents define a proposed engineering baseline. They do not claim that a controller, device adapter, PCB, or physical installation has been implemented or tested.


## EDPA — Electronics, Digital Logic & Processor Engineering Atlas

The cross-domain scientific and engineering foundations are indexed in [EDPA](../ELECTRONICS_DIGITAL_PROCESSOR_ATLAS/README.md): mathematics/physics/materials/information theory, circuit and analog systems, digital logic and timing, computer/processor architecture, system verification and standards provenance. EDPA complements HES and does not replace the Semiconductor Atlas, EID, PESA or UEIL authorities.


## Bus Architecture & Interconnect Engineering (BAIE)

The EDPA bus/interconnect workstream provides the system-bus model and detailed data, address, control/timing and power-distribution references. HES owns lifecycle integration and tool adapters; BAIE owns the cross-domain architecture and classification baseline. See [BAIE architecture](../ELECTRONICS_DIGITAL_PROCESSOR_ATLAS/08_BUS_AND_INTERCONNECT_ARCHITECTURE.md), [BAIE document index](../ELECTRONICS_DIGITAL_PROCESSOR_ATLAS/BUS_ARCHITECTURE/README.md) and [bus interface schema](../../schemas/bus-interface.schema.json). Power distribution remains electrically distinct from data signaling and interfaces with PESA for conversion/supply engineering.


## AI Computational Storage

The AI Computational Storage workstream is maintained in [AI Computational Storage (AICS)](AI_COMPUTATIONAL_STORAGE/README.md). It defines a modular CSP-first architecture, system requirements, BOM profiles, implementation WBS, source register and verification plan. Its status is PROPOSED/RESEARCHED; no hardware implementation or benchmark is claimed.


## EPF-01 — Pin Intelligence Development Unit

The additive [EKTA PIN INTELLIGENCE / EPF-01](PIN_INTELLIGENCE/README.md) workstream defines a dual-controller RP2040 + AVR low-voltage test fixture, evidence-aware pin profiles, EPCP command contract, recycled-first BOM, wiring proposal, firmware starters and local host service. Its source code is prototype-only; firmware compilation, physical assembly, electrical safety validation and hardware tests remain NOT RUN. USB 3.x and USB-C Power Delivery are separate future modules and are not capabilities of the RP2040 GPIO/USB Full-Speed prototype.


## HES Specialist Operations — Architect, Worker and Skills

The specialist role and execution boundaries are defined in:
- [Operating model](OPERATING_MODEL.md)
- [Hardware Worker contract](WORKER_CONTRACT.md)
- [Senior Hardware Architect role](SENIOR_HARDWARE_ARCHITECT.md)
- [Hardware Engineering Agent contract](HARDWARE_ENGINEERING_AGENT.md)
- [Engineering skill catalog](SKILLS/README.md)

The registered plan-only specialist profiles are `ekta.hardware.architect` and `ekta.hardware.worker` in [agent registry](../../orchestration/agents.yml). Registration is metadata, not runtime availability or permission. Seven versioned skill specifications cover architecture, component intelligence, circuit analysis, PCB review, embedded bring-up, verification and fault diagnosis/repair.

These additions define procedures and control contracts. They do not claim a live Worker runtime, autonomous physical control, firmware flashing, laboratory execution or independent hardware validation.


## Electronics, Electrotechnology, Robotics & Mechatronics Research

The additive research package is indexed at [Electronics, Electrical, Robotics & Mechatronics Research Atlas](DOMAIN_RESEARCH_2026-12-15/README.md). It provides the domain taxonomy, source register (including WLE/ECA and open-hardware repositories), toolchain landscape, repository-contained handoff, source-ingestion protocol, project-record template, safety/verification framework, discovery catalog and prioritized backlog. It complements the existing HES, EID, EDPA, PESA and Robotics Manufacturing Factory authorities; it does not create parallel component identities or duplicate atlases.


## Workshop Equipment & Tooling Research

The additive [HES Workshop Equipment Research](WORKSHOP_EQUIPMENT/README.md) index records workshop-tool market scans, seller evidence, budget comparisons and acceptance procedures. The first [hot-air rework and soldering station market scan (2026-12-16)](WORKSHOP_EQUIPMENT/HEATER_SOLDERING_STATION_MARKET_SCAN_2026-12-16.md) documents a <=5-million-toman Tehran/Alborz buying brief. It distinguishes seller-listed prices from verified local stock, active classified ads, installment terms and independent electrical/temperature testing; none of the latter are claimed without evidence.


## EKTA HAWK-300 — Modular Hot-Air Rework Station

The proposed HAWK-300 workshop project is indexed under [HES Workshop Equipment](WORKSHOP_EQUIPMENT/README.md). It records a donor hair-dryer-based modular hot-air rework concept, an evidence-led architecture, concept-only dimensions, a donor/new-parts BOM, safety gates, verification plan and source register. The owner's donor is a complete hair dryer with an AC-reported motor; exact motor/heater ratings remain unverified. The 300 W class is a target, not a confirmed rating. No mains prototype build, electrical validation, temperature calibration or ESD validation is claimed. See [HAWK-300 project dossier](WORKSHOP_EQUIPMENT/HAWK-300/README.md) and its [editable concept poster](WORKSHOP_EQUIPMENT/HAWK-300/assets/HAWK-300-CONCEPT-POSTER.svg).

## Physical Intelligence — Visual Discovery & Reverse Engineering

The cross-domain physical-product discovery workflow is indexed at [EKTA Physical Intelligence](../PHYSICAL_INTELLIGENCE/README.md). It orchestrates visual observations, marking/OCR alternatives, parallel search lanes, candidate evidence and abstention while reusing EID for canonical electronics identity and HES for engineering validation. The first local-first query-planning prototype is dependency-free; OCR, image search, image embeddings, PCB reconstruction and network adapters remain staged and are not claimed as implemented.


## Comprehensive Hardware, Electronics & Workflow Atlas

The consolidated topic and workflow index is available in [Hardware, Electronics & Circuit Engineering Atlas](HARDWARE_ELECTRONICS_WORKFLOW_ATLAS.md). It catalogs hardware system classes, engineering foundations, component families, circuit families, PCB engineering, embedded systems, interfaces, power systems, mechanical/thermal integration, laboratory equipment, simulation, manufacturing, verification, software toolchains, standards topics and 26 hardware lifecycle workflows. This is a documentation and navigation index; specialist ownership remains with HES, EDPA, EID, Semiconductor Atlas, PESA, BAIE, UEIL and the Robotics Manufacturing Factory. No exhaustive research, software installation, physical build or hardware validation is implied.


## Transformer Winding Material Recovery

The additive [Transformer Copper Winding Recovery and Reuse](TRANSFORMER_MATERIAL_RECOVERY.md) note records material classification, reuse routes for electronics and art, conservative transformer disassembly gates, electrical verification limits, workshop inventory labels and evidence requirements. It is an initial documentation record based on user-supplied photographs; exact component identity, source research and physical tests remain NOT RUN. The guide does not authorize mains work or safety-critical reuse.
