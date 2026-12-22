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

- Phase 0: IMPLEMENTED for the HES/Embedded Workbench repository crosswalk; broader ecosystem coverage remains subject to audit.
- Phase 1: RESEARCHED_PARTIAL; four tool dossiers plus official ESP32/ATmega8A/Arduino-ESP32 sources are recorded.
- Phase 2: PARTIAL IMPLEMENTATION — embedded board/experiment schemas, validated catalogs, read-only API and behavioral GPIO demo are proposed in PR #81; merge and exact-head CI evidence are pending.
- Phase 3: NOT STARTED — no external tool discovery adapter is implemented.
- Phases 4–10: NOT STARTED / NOT VERIFIED.

No firmware compilation, physical-device access, flashing, electrical simulation or physical hardware test is claimed.

## PESA specialization

PESA documentation, design-record schema and first-order buck CCM calculation baseline are integrated. Remaining gates: validate schema/calculator CI, expand manufacturer and standards evidence, add non-ideal and additional topology models with independent reference checks, and implement simulation adapters only after tool/license review. Physical prototypes, bench tests, safety certification and product validation remain NOT RUN.


## SBHAE specialization

Smart Home & Building Automation Engineering is registered as a P1 HES knowledge workstream in PR #97. The domain baseline covers sensors, actuators, embedded controllers, gateways, protocols, lighting, HVAC, water, energy, access, safety, local automation and productization. The workstream is documentation/taxonomy only; a read-only device inventory pilot is the next proposed implementation gate. See [SBHAE domain index](SMART_BUILDING_AUTOMATION/README.md).


## BAIE — Bus Architecture & Interconnect Engineering

- Architecture baseline and schema: IMPLEMENTED and merged in PR #130.
- First-order bus throughput, address-capacity, DC power-path and capacitor transient calculators: implemented on the BAIE v0.2 work branch; exact-head CI pending.
- Protocol family matrix: RESEARCHED_PARTIAL; exact revision-level protocol coverage remains an ongoing source-review task.
- Remaining gates: validate exact-head CI, expand protocol revision/source records, add address-map/register-map validation, and independently review equations against primary engineering references.
- Signal-integrity/power-integrity simulation, physical interface measurements, hardware tests and product compliance: NOT RUN / NOT CLAIMED.
