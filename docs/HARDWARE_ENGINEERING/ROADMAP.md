# HES — Phased Roadmap

**Status:** PROPOSED planning baseline  
**Rule:** A phase is not complete until its acceptance evidence is recorded.

| Phase | Work package | Deliverables | Exit gate |
|---|---|---|---|
| 0 | Repository crosswalk | Existing hardware, EID, semiconductor, Studio and schema map | No duplicate system or ID introduced |
| 1 | Primary-source research | Altium, Proteus, Arduino and Raspberry Pi dossiers | Versioned source register and capability matrix |
| 2 | Domain model | Component/project/board/circuit/build/simulation/device/test/evidence contracts | Schema validation and reference checks |
| 3 | Read-only adapters | Tool discovery, version checks, project metadata inspection | No writes, no execution, tested permission boundary |
| 4 | Simulation spike | Reproducible low-risk simulation job and result ingestion | Exact inputs, tool version, logs, artifacts and review |
| 5 | Firmware build | Arduino CLI build-only pipeline | Reproducible build; flashing disabled |
| 6 | EDA exchange | Altium/Proteus import/export feasibility and native handoff | Supported formats and limitations verified |
| 7 | Edge inventory | Raspberry Pi read-only model/OS/device inventory | No GPIO actuation; credentials protected |
| 8 | Controlled device workflows | Explicit flash/test/measurement adapters | Safety case, approval, audit and rollback |
| 9 | Hardware digital twin | Revision-linked expected/simulated/measured state | Traceability and discrepancy reporting |
| 10 | Engineering intelligence | Cross-domain reasoning and verified workflow suggestions | Benchmark, abstention, provenance and review gates |

## Dependencies

- Phase 0 precedes schema and adapter implementation.
- Research/licensing gates precede bundling, redistribution or automated use of vendor assets.
- Adapter contracts precede implementation of individual adapters.
- Simulation and build-only pilots precede physical-device execution.
- Physical operations require documented safety procedures and explicit authorization.
- Knowledge graph integration must reuse EKTA's canonical taxonomy and identity contracts.

## Current phase status

Phase 0: IN PROGRESS (repository documentation and context crosswalk being established).  
Phases 1–10: NOT STARTED / NOT VERIFIED.  
No HES runtime adapter or physical hardware test is claimed in this baseline.

## PESA — Power Electronics & Supply Engineering Atlas

PESA is added as an HES specialization with a complete documentation and competency baseline: fundamentals-to-advanced curriculum, requirements/design workflow, topology atlas, component and magnetic engineering, simulation/measurement/verification, safety/standards, fault diagnosis/repair, practical project ladder, source register and a machine-readable design-record schema. Documentation is IMPLEMENTED on the HES feature branch. Source extraction is partial; schema validation, simulator integration, hardware prototypes and physical verification remain NOT RUN. Next gates: validate schema in CI, expand manufacturer/standards source extraction, create concept records after namespace review, and implement safe calculation/simulation workflows before any hardware execution.
