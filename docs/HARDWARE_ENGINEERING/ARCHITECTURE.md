# HES — System Architecture & Integration Model

**Document ID:** EKTA-HES-ARCH-0001  
**Status:** PROPOSED  
**Parent:** EKTA  
**Date:** 2026-12-09

## 1. Architecture decision in one sentence

Integrate HES into EKTA's shared semantic and evidence core while keeping EDA, simulation, firmware and device execution engines external, replaceable and capability-restricted.

## 2. Logical architecture

```mermaid
flowchart TB
  USER[Engineer / Researcher / Agent]
  UX[EKTA Studio — Hardware Workbench]
  CORE[EKTA Knowledge Core: IDs / Taxonomy / Graph / Sources / Decisions]
  HES[HES Domain Services]
  COMP[Component Intelligence / EID]
  CIR[Circuit & PCB Project Model]
  SIM[Simulation Orchestrator]
  FW[Firmware Factory]
  DEV[Device & Edge Manager]
  SIG[Signal Intelligence]
  V[Verification / Evidence / Digital Twin]
  A[Adapter Registry + Execution Broker]
  AL[Altium Adapter]
  PR[Proteus Adapter]
  AR[Arduino CLI Adapter]
  RP[Raspberry Pi / Linux Adapter]
  USER --> UX --> HES
  HES <--> CORE
  HES --> COMP
  HES --> CIR
  HES --> SIM
  HES --> FW
  HES --> DEV
  HES --> SIG
  HES --> V
  SIM --> A
  FW --> A
  DEV --> A
  CIR --> A
  A --> AL
  A --> PR
  A --> AR
  A --> RP
  AL --> V
  PR --> V
  AR --> V
  RP --> V
  V --> CORE
```

This is a target logical view, not a statement that these services or adapters exist in the current codebase.

## 3. Ownership boundaries

| Concern | EKTA owns | External engine owns |
|---|---|---|
| Knowledge identity | Canonical IDs, definitions, taxonomy, typed relations | Vendor-specific internal IDs remain external references |
| Project context | Requirements, constraints, links, decision records, manifests | Native project state and vendor metadata |
| Provenance | Source/version/license/hash and evidence lineage | Tool's own logs and metadata are ingested, not rewritten |
| Workflow | Job orchestration, policy, approval, reproducibility | Actual EDA/simulation/compiler/device operation |
| Verification | Acceptance criteria, evidence record, traceability | Tool-specific ERC/DRC/build/simulation/test calculations |
| User experience | Cross-tool workbench and project graph | Native UI remains available for unsupported operations |

## 4. Adapter contract

Every adapter must declare:
- Stable adapter identifier and adapter version.
- Tool name, edition, version, build and license context.
- Supported OS and architecture.
- Capability set: `DISCOVER`, `INSPECT`, `IMPORT`, `EXPORT`, `EDIT`, `BUILD`, `SIMULATE`, `FLASH`, `MEASURE`.
- Input/output formats, artifact path policy and content hashes.
- Execution mode: local process, documented API, plugin, CLI, remote worker or manual handoff.
- Permissions: filesystem roots, network, shell, USB/serial, GPIO, programmer/debugger, power-control if applicable.
- Health check, timeout, cancellation, error taxonomy and resource limits.
- Evidence schema and reproducibility metadata.
- Unsupported capabilities and known limitations.
- License and redistribution review status.

Capability principle: read-only inspection is the first integration milestone. Write, build, simulate and device-control capabilities are enabled individually after threat and safety review.

## 5. Data model boundaries

Canonical HES records should reference existing EKTA concepts and EID records rather than duplicating them. Candidate entities (names are conceptual until schema and namespace review):

- `HardwareProject`: project identity, revision, objective, requirements and lifecycle.
- `BoardDesign`: board revision, schematic, PCB files, stack-up and manufacturing outputs.
- `Circuit`: functional blocks, components, nets, constraints and design rationale.
- `ComponentReference`: link to canonical EID/component record plus exact manufacturer part and source evidence.
- `FirmwareBuild`: source revision, target board/core, dependencies, toolchain, build command and outputs.
- `SimulationRun`: simulator/version, model/library revisions, input manifest, parameters, logs and result artifacts.
- `DeviceInstance`: physical or virtual device identity, board revision, firmware and environment.
- `TestRun`: procedure revision, setup, instruments, calibration, measurements, uncertainty, outcome and reviewer.
- `EvidenceArtifact`: path/URI, hash, media type, source, exact revision and retention policy.
- `TraceabilityLink`: typed relation from requirement → design/component → build/simulation → test → evidence → release.

No new permanent ID prefix is allocated in this proposal. The existing identifier-integrity scanner and canonical namespace registry must be consulted before minting identifiers.

## 6. Engineering lifecycle

1. Requirement intake and clarification.
2. Functional decomposition and architecture alternatives.
3. Component research and evidence review.
4. Schematic design and electrical-rule checks.
5. Simulation and corner-case analysis.
6. PCB layout, constraints and design-rule checks.
7. Firmware implementation and reproducible build.
8. Controlled programming/flashing with explicit authorization.
9. Bench test, calibration and measurement.
10. Verification, issue recording and revision decision.
11. Release package, manufacturing documentation and traceable handoff.
12. Lessons learned and canonical knowledge update.

Not every project uses every step. Hardware safety and review gates cannot be skipped merely because a simulator reports success.

## 7. Simulation and reality boundary

Simulation is a model-based prediction under declared assumptions. It is not proof of physical correctness. Each result must record:
- Model source and version.
- Component model identity and parameter provenance.
- Solver, version, timestep, tolerances and analysis type.
- Initial conditions and boundary conditions.
- Temperature, voltage, load and other environmental assumptions.
- Warnings, convergence failures and unsupported model behaviors.
- Result artifact hashes and reviewer.

Physical test records must additionally include fixture, instrument make/model, calibration status, measurement method, operator, environment, uncertainty and safety procedure.

## 8. Hardware Digital Twin

The digital twin is a revision-linked set of models, not a single opaque 3D visualization. It connects:
- Logical requirements and interfaces.
- Schematic/netlist and PCB revisions.
- Component identities and datasheet revisions.
- Firmware source and build artifacts.
- Device/board serial or local inventory identity (avoid personal identifiers).
- Expected operating envelopes.
- Simulation results.
- Bench measurements and calibration.
- Defects, deviations, repair and revision history.

The twin must preserve differences between expected, simulated and measured behavior.

## 9. Safety and execution policy

- Default adapter mode is read-only.
- No arbitrary shell commands from agents.
- No automatic flashing, power switching, GPIO actuation or programming without explicit user approval for the specific operation.
- Enforce workspace path allowlists, symlink containment, timeouts, resource limits and audit logs.
- Treat imported project files, libraries and netlists as untrusted.
- Never energize unknown circuits or infer safe pinouts/ratings from visual resemblance.
- Require current datasheet evidence and qualified review for mains, high voltage, high current, RF exposure, batteries, thermal and other hazardous domains.
- Physical hardware test procedures must include stop conditions and isolation requirements.
- Device credentials and private keys must never enter source control or model context.

## 10. Initial delivery sequence

A. Documentation and source registry.  
B. Read-only project/tool discovery adapters.  
C. Schemas and traceability contracts.  
D. Safe simulation adapter spike.  
E. Arduino CLI build-only adapter with no flashing.  
F. Proteus/Altium exchange and automation spikes.  
G. Raspberry Pi inventory and non-invasive telemetry.  
H. Controlled device operations only after security/safety approval.

## 11. Acceptance tests

- Adapter capability declarations are schema-valid and deny undeclared operations.
- Missing proprietary tool is reported as unavailable; no fake success or silent fallback.
- Tool versions and exact inputs are captured.
- Imported assets are staged, hashed and provenance-linked.
- Simulation results are reproducible or explicitly marked non-reproducible.
- Firmware build does not flash a device.
- Device operations require explicit approval and a recorded target identity.
- HES records resolve references to EID and EKTA taxonomy without duplicating canonical identities.
