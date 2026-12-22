# UEIL Implementation Roadmap

**Baseline:** 0.1.0 architecture and proposed contracts  
**Execution principle:** build the smallest useful local workflow first; expand only after evidence.

## Phase 0 — Repository and contract alignment
Reconcile UEIL with Unified Architecture, Engineering Enablement, HES, CESA, NCEA, Agent Ecosystem, Execution Lab and EEF proposal. Confirm identifier namespaces and schema ownership. Approve ADRs and define participant/capability/device contracts. Exit: no duplicate registry/control plane; contracts validate; owners and statuses explicit.

## Phase 1 — Local foundation
Local setup profile, project workspace and Git-native manifest; integration through existing EKTA Studio/runtime boundaries; read-only capability catalog and device inventory; health and resource monitoring. Exit: clean local install, offline documentation and deterministic smoke test.

## Phase 2 — Engineering toolchain
First adapters: Git, Python environment, and one selected CAD/EDA tool plus one local simulator. Add import/export, version detection, artifact hashing, sandboxed builds and simulation. Exit: reproducible project with source revision and validated outputs.

## Phase 3 — AI and agents
Model adapter and local inference option; retrieval with provenance and abstention; planner and policy integration; no autonomous physical actuation. Exit: agent plans and executes a harmless sandbox task with complete evidence.

## Phase 4 — Device and instrumentation
Device schema, discovery and adapter test harness; one non-hazardous instrument or development board as pilot; read-only status, bounded acquisition and calibration metadata. Exit: HIL, disconnect/fault tests and evidence traceability.

## Phase 5 — Fabrication and robotics
Machine-specific adapters and simulation-first workflow; safety case, local interlocks and supervised operation; manufacturing package and inspection procedure. Exit: independently reviewed pilot on selected equipment.

## Phase 6 — Distributed and hybrid compute
Node identity, resource inventory, queue and scheduler; private network and artifact transfer; cloud cost/privacy/residency approval. Exit: fail-closed remote execution, quota and recovery tests.

## Phase 7 — Productization
Versioned installer and deployment profiles; SBOM, license review, vulnerability process and support matrix; user/operator documentation, backup and restore drills; packaging, commercial offer, support boundaries and cost model. Exit: release gates pass on a clean environment.

## Prioritization

Prefer low-cost capabilities that unlock useful work: documentation, local Git, component research, CAD/EDA, Python analysis, basic instrumentation, reproducible build/test and small local AI. Defer GPU clusters, industrial robotics and high-risk machinery until there is a measured workload and business case.

Version 0.1.0 is an architecture baseline, not a runtime release. Runtime milestones require code, tests, installation instructions and evidence.
