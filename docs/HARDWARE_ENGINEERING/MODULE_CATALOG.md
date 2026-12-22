# HES — Module Catalog and Ownership Boundaries

**Status:** PROPOSED target subsystem catalog  
**Date:** 2026-12-09

HES consists of nine functional subsystems plus the cross-cutting Hardware Digital Twin. They are logical modules within EKTA, not ten separate databases or mandatory microservices.

## 1. Component Intelligence

Owns component candidate normalization, manufacturer part references, package/marking attributes, ratings, lifecycle and evidence links. Reuses EID and semiconductor atlas as canonical authorities. Never promotes an ambiguous marking to a verified identity without convergent evidence.

## 2. Circuit Architect

Owns functional decomposition, circuit requirements, interface contracts, block diagrams, netlists, power/signal domains and design rationale. It links to canonical component records and design artifacts.

## 3. PCB Engineering

Owns board revisions, layer stack-up, footprints, placement/routing constraints, design-rule results, DFM/DFT findings and manufacturing deliverable manifests. Native EDA documents remain canonical within their authoring tool.

## 4. Simulation Engine

Owns simulator discovery, model provenance, reproducible simulation manifests, solver settings, result ingestion, convergence warnings and model-vs-measurement comparison. A simulation result is never relabeled as physical verification.

## 5. Firmware Factory

Owns board/core/toolchain selection, dependency locks, source revisions, build flags, compile logs, binary artifacts, upload recipes and debug metadata. Build and flash are separate capabilities.

## 6. Device Manager

Owns physical/virtual device inventory, board and OS identity, connectivity, peripheral capabilities, provisioning state, telemetry and remote job handoff. Secrets are external to repository and model context.

## 7. Signal Intelligence

Owns acquisition plans, sampling rates, channel metadata, filtering, transforms, time/frequency analysis, calibration, uncertainty and hardware/software partitioning. It must preserve raw data alongside derived outputs and parameters.

## 8. Hardware Verification

Owns requirements coverage, test procedures, fixtures, instrument metadata, calibration evidence, SIL/PIL/HIL runs, measurements, anomalies, acceptance and release gates.

## 9. Engineering Knowledge Graph

Connects requirements, decisions, components, pins, nets, designs, firmware, devices, simulations, tests, measurements, evidence and releases through typed, provenance-bearing, revision-aware relations. It reuses EKTA's graph and stable IDs rather than creating a parallel graph authority.

## 10. Hardware Digital Twin (cross-cutting)

A versioned, queryable model joining component identities and datasheet revisions; schematic/netlist and PCB revisions; pins, nets, power domains and interfaces; firmware source/build and device state; expected behavior and operating envelopes; simulation models, assumptions and outputs; physical measurements, calibration and uncertainty; and known deltas between intended, simulated, assembled and measured states.

The twin is not a single 3D scene, a live telemetry promise, or a certification. It must expose stale, missing and contradictory links.

## Shared module contract

Each module declares owner and canonical source of truth; input/output schema versions; stable EKTA identity references; allowed relation predicates; provenance and evidence requirements; API and adapter dependencies; read/write/execute capabilities; tests, maturity state and known gaps.

## Dependency and authority rules

Component Intelligence depends on EID and semiconductor atlas. Circuit Architect consumes component records and requirement records. PCB Engineering consumes circuit/netlist and library references. Simulation Engine consumes circuit models and records its assumptions. Firmware Factory consumes board/MCU contracts and source revisions. Device Manager consumes exact hardware/OS identities. Signal Intelligence consumes acquisition metadata and raw measurement artifacts. Hardware Verification consumes outputs from all preceding modules. Engineering Knowledge Graph connects all records but does not replace their owning authorities. Hardware Digital Twin is a projection over these versioned records and evidence, not an independent source of truth.
