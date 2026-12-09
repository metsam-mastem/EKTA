# HES — Reverse Engineering & Source Research Plan

**Document ID:** EKTA-HES-RES-0001  
**Status:** RESEARCH PLAN — not a completed reverse-engineering report  
**Date:** 2026-12-09

## 1. Research integrity statement

The earlier discussion proposed deep, 360-degree study of Altium Designer, Proteus, Arduino and Raspberry Pi. The prior response outlined candidate integration surfaces but did not complete a full reverse engineering study. This document converts that intent into a repeatable, source-backed research program.

“Reverse engineering” here means lawful black-box behavior analysis, architecture mapping from public documentation, file-format and interface inspection where permitted, reproducible experiments, compatibility testing, and open-source alternative analysis. It does not mean bypassing access controls, extracting proprietary source, defeating license enforcement, or redistributing restricted assets.

## 2. Shared research dimensions

For each ecosystem, investigate:

1. Product family, editions, versions, supported operating systems and hardware.
2. Architecture and major subsystems.
3. Native project structure and file formats.
4. Data model: components, libraries, boards, pins, nets, models, packages and dependencies.
5. Public APIs, SDKs, scripting, CLI, plugin systems and automation limits.
6. Import/export formats and interoperability.
7. Build/simulation/flash/debug execution lifecycle.
8. Extension and package ecosystem.
9. License, redistribution, commercial-use and dependency constraints.
10. Security model, sandboxing, permissions, network behavior and update channels.
11. Performance/resource profile and offline operation.
12. Reproducibility, testability, logs, error handling and evidence.
13. Open-source alternatives and migration/exit path.
14. Adapter feasibility, unsupported operations and confidence.
15. Exact source citations, source revision/date, experiments and unresolved questions.

## 3. Altium Designer dossier

Research streams:
- Schematic editor architecture and document model.
- PCB document model, layers, primitives, nets, design rules and constraints.
- Component library, managed components, footprints, symbols, models and versioning.
- ERC/DRC and rule execution.
- Routing, placement, high-speed constraints and manufacturing outputs.
- BOM, pick-and-place, Gerber, ODB++ and other documented exchange outputs.
- Script system, SDK, API, extensions and supported automation entry points.
- Project/workspace file formats and version compatibility.
- Team collaboration, revision control and managed content boundaries.
- Licensing, edition-specific capabilities and redistribution restrictions.

Deliverable: Altium capability matrix by version/edition, supported integration modes, native artifact map, test fixtures created by lawful use, and adapter feasibility report.

## 4. Proteus Design Suite dossier

Research streams:
- ISIS schematic capture and simulation architecture.
- ARES PCB design and outputs.
- Analog, digital, mixed-signal and MCU simulation capabilities.
- Device model formats, model libraries and model provenance.
- Firmware co-simulation, supported MCU families and toolchain handoff.
- Simulation solver, convergence, instrument models and limitations.
- Project file structure, import/export, automation and scripting.
- License tiers, model redistribution and vendor restrictions.
- Reproducibility and comparison against independent tools or bench measurements.

Deliverable: simulation capability matrix, supported model formats, reproducibility protocol, integration surface map and unsupported-operation register.

## 5. Arduino ecosystem dossier

Research streams:
- Arduino IDE, Arduino CLI, builder, package index and board manager.
- Core architecture, variant definitions, board configuration and upload recipes.
- Library manager, library metadata, dependency resolution and version pinning.
- Compiler/linker toolchains and build flags.
- Upload protocols, programmers, serial discovery and bootloader boundaries.
- Debugging, monitor, test and CI workflows.
- Supported architectures and differences among AVR, SAMD, megaAVR, Renesas, ESP32 and other board ecosystems.
- CLI machine-readable output and reproducible build environment.
- License of IDE, CLI, cores, libraries and third-party board packages.

Deliverable: board/core/library manifest, build-only adapter design, supported CLI command matrix, reproducibility tests and separate approval model for upload/flash.

## 6. Raspberry Pi ecosystem dossier

Research streams:
- Raspberry Pi product generations, SoC/CPU/GPU, memory, storage and I/O differences.
- Boot chain, firmware, EEPROM, boot modes and board-specific configuration.
- Raspberry Pi OS images, Debian lineage, kernel, device tree and package lifecycle.
- GPIO electrical constraints and supported interfaces: I2C, SPI, UART, PWM, USB, Ethernet and wireless.
- Device management, imaging, provisioning, remote administration and recovery.
- Python/C/C++/Rust development and service deployment.
- Camera, audio, display, accelerator and HAT ecosystem.
- Thermal, power, storage endurance and reliability.
- Security updates, secure boot limitations by model, credentials and network hardening.
- Remote build/test/telemetry and offline/edge operation.

Deliverable: model/OS compatibility matrix, safe read-only inventory interface, GPIO/bus capability catalog and edge-runtime adapter feasibility report.

## 7. Cross-ecosystem interoperability

Investigate:
- IPC-2581, Gerber X2, ODB++, Excellon, BOM CSV, netlist, EDIF and other formats only where exact support is verified.
- SPICE dialects and model compatibility; distinguish syntax compatibility from behavioral equivalence.
- KiCad as an open EDA comparison/reference implementation, not an automatic replacement.
- Standardized component identity and library metadata.
- Firmware toolchains, ELF/HEX/BIN/UF2 outputs and debug metadata.
- Device-tree, board manifests and hardware abstraction interfaces.
- Requirements-to-test-to-evidence traceability.
- Digital-twin synchronization across revisions.

## 8. Open-source comparison candidates

Candidates for research, not approved dependencies:
- KiCad — schematic and PCB EDA.
- ngspice — SPICE simulation.
- Qucs-S — circuit simulation front-end.
- Fritzing — educational/prototyping diagrams and PCB workflows.
- PlatformIO — embedded project/build ecosystem.
- Arduino CLI — Arduino build and board-management interface.
- Zephyr RTOS — embedded OS and board ecosystem.
- ESP-IDF — Espressif embedded development.
- Raspberry Pi OS and upstream Linux tooling — SBC/edge platform.
- Renode and QEMU — selected emulation workflows, with hardware-coverage limits.

For each candidate verify license, active maintenance, platform coverage, format compatibility, CLI/API, tests, security, offline support and cost of migration. Do not vendor or redistribute until licensing review.

## 9. Source quality hierarchy

1. Official vendor documentation, API references, SDK docs and release notes.
2. Official source repositories and standards specifications.
3. Peer-reviewed research and recognized technical books.
4. Reproducible tests and independent interoperability studies.
5. Maintainer discussions and issue trackers.
6. Community tutorials and forum discussions as leads, not sole proof.

Every research claim must carry source URL, title, publisher, version/date, access date, claim supported, confidence, and any licensing caveat.

## 10. Research status template

For every capability record:
- Claim and scope.
- Product/version/edition/OS.
- Source and exact section.
- Experiment setup and artifacts (if tested).
- Result: SUPPORTED / PARTIAL / UNSUPPORTED / UNKNOWN.
- Evidence quality and confidence.
- Adapter implication.
- License/security/safety concerns.
- Open question and next experiment.

## 11. Exit criteria for the research phase

- Four complete, separately reviewed ecosystem dossiers.
- Cross-ecosystem format and capability matrix.
- Primary-source register with versioned citations.
- No undocumented claim of API, CLI or automation support.
- Open-source comparison with licenses and trade-offs.
- Adapter feasibility decision for each target capability.
- One low-risk pilot recommendation supported by evidence.


## 12. Initial source-review results — 2026-12-09

A first official-documentation pass is recorded in the four ecosystem dossiers and SOURCE_REGISTER.md.

### Altium Designer — initial finding
Official sources describe a .NET SDK for C# extensions, with documented schematic, PCB, project, component-library and application surfaces; built-in scripting remains documented. Altium 365 exposes a separate server-side GraphQL integration surface. This supports an adapter-first feasibility path, subject to version, edition, access and licensing checks.

### Proteus — initial finding
Official Labcenter documentation describes Proteus VSM as a mixed-mode SPICE3F5-based simulator with interactive and graph-based analysis, animated models, MCU/peripheral co-simulation, virtual instruments and firmware debugging through VSM Studio. The current source pass did not verify a general-purpose public automation API or headless CLI contract; this is UNKNOWN, not proof that none exists.

### Arduino — initial finding
Arduino CLI is explicitly designed as a machine-facing command-line layer for board/library management, sketch building, board detection and upload; official docs also describe gRPC integration. Compile and upload are distinct commands/capabilities, so the first HES adapter should be build-only and keep flashing disabled.

### Raspberry Pi — initial finding
Official documentation spans multiple board generations, Raspberry Pi OS, Linux/kernel, boot/configuration, hardware and GPIO. GPIO capability and UART defaults are model-specific; the adapter must be board-aware and begin with read-only inventory.

### Remaining work
The above findings are sourced, but no local installations, SDK builds, project parsing, simulation, firmware compilation, physical device access, GPIO operation or compatibility test was performed. Exact product versions/editions and licenses remain open.
