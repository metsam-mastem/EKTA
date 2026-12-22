# HES — Integrated Engineering Lifecycle

**Status:** PROPOSED workflow contract  
**Date:** 2026-12-09

## 1. Lifecycle

Need → Requirements → Architecture → Component Research → Circuit/Schematic → Simulation → PCB → Firmware → Reproducible Build → Controlled Flash → Test → Measure → Verify → Release → Knowledge Feedback

The lifecycle is a traceable loop, not a one-way wizard. Failures and changes return to the stage that owns the affected assumption or artifact.

## 2. Stage contracts

| Stage | Inputs | Outputs | Gate |
|---|---|---|---|
| Need and requirements | Problem, use case, constraints | Requirement records and acceptance criteria | Requirements are testable and scoped |
| Architecture | Requirements, interfaces, constraints | Block diagram, interface definitions, trade-off record | Architecture review |
| Component research | Manufacturer data, EID cases, datasheets | Component candidates and evidence-backed selection | Identity and ratings verified |
| Circuit and schematic | Architecture, component records | Schematic, netlist, design rules | ERC and review |
| Simulation | Netlist, models, assumptions | Reproducible simulation run and results | Model provenance and convergence review |
| PCB | Schematic, footprints, stack-up, constraints | Board revision, fabrication outputs | DRC, DFM/DFT and peer review |
| Firmware | Board contract, requirements, source | Firmware source and dependency manifest | Static checks and code review |
| Reproducible build | Source, toolchain, locked dependencies | Build artifacts and logs | Exact toolchain and hashes recorded |
| Controlled flash | Approved build, identified target | Device firmware state | Per-operation approval and target identity |
| Test and measurement | Test plan, fixture, calibrated instruments | Measurements, uncertainty and anomaly records | Safe setup and calibration validity |
| Verification | Requirements, artifacts, tests, evidence | Requirement coverage and verdict | Independent acceptance criteria |
| Release | Approved design and evidence | Release manifest, manufacturing/service package | Owner release gate |
| Knowledge feedback | Failures, deviations, lessons | Reviewed updates to concepts, models and playbooks | Provenance and review |

## 3. Traceability graph

Requirement → DesignDecision → Component → CircuitNet/Interface → BoardRevision → FirmwareRevision → BuildArtifact → SimulationRun/TestRun → Measurement → Evidence → Release

Relations are typed and revision-aware. A new board or firmware revision does not silently inherit verification evidence from a previous revision. Reuse requires an explicit impact assessment.

## 4. Tool responsibilities

- Altium: native schematic/PCB authoring and supported exports.
- Proteus: circuit and MCU-oriented simulation where exact models and product capabilities support the use case.
- Arduino: board/core/library management and firmware build/upload workflows.
- Raspberry Pi: SBC hardware, Linux edge runtime, GPIO and peripheral integration.
- EKTA: requirements, identity, architecture, provenance, orchestration, cross-tool context, evidence, review and knowledge feedback.

## 5. Parallelism

Independent tasks can run in parallel after inputs are immutable: component/datasheet research; firmware static analysis and host-side tests; independent simulation scenarios; PCB constraint checks on a fixed revision; documentation and test-plan generation.

Serialize operations that mutate a shared native project, shared registry, hardware target, canonical Git branch or physical circuit. Hardware energizing, flashing and calibration are exclusive, explicitly authorized actions.

## 6. Failure and rollback semantics

A failed job preserves logs, inputs and partial outputs with FAILED; it does not overwrite the last known-good artifact. A cancelled job records actor, reason, time and completed stages. A timeout is not a pass. A model mismatch creates an anomaly record and reopens affected assumptions. A measurement outside expected bounds blocks release until reviewed. A rollback restores a versioned project snapshot; it never deletes the failed revision or evidence.

## 7. Completion definition

A workflow is complete only when its required outputs exist, exact revisions are linked, required tests pass, unresolved anomalies are dispositioned, and the approval gate is satisfied. Tool success alone is not workflow success.
