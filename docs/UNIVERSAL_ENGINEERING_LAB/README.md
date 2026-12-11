# Universal Engineering & Intelligence Laboratory (UEIL)

**Version:** 0.1.0  
**Status:** PARTIAL IMPLEMENTATION — architecture baseline and read-only catalog runtime; hardware execution integrations remain proposed  
**Canonical repository:** https://github.com/metsam-mastem/EKTA  
**Deployment intent:** Local-first, offline-capable, networked and cloud-optional

UEIL defines an integrated engineering environment for research, computational design, simulation, electronics, embedded systems, robotics, scientific instrumentation, digital fabrication, testing and product realization. It connects physical equipment with local compute, software toolchains, controlled automation, evidence capture and governed knowledge reuse.

UEIL is a specialist domain within EKTA, not a separate repository, competing knowledge base, duplicate control plane or mandatory microservice platform.

## Product objective

Enable a user or authorized engineering agent to define measurable requirements; discover relevant knowledge, standards, components and tools; design and simulate; plan fabrication; execute bounded operations on local or remote equipment; measure and validate physical results; preserve designs, configurations, source lineage and evidence; and package reproducible deliverables.

Lifecycle: Discover → Specify → Model → Design → Simulate → Build → Integrate → Test → Verify → Release → Learn.

## Scope

- Local AI inference, model adapters and engineering agents.
- CPU/GPU compute, workload scheduling and storage.
- CAD, EDA, CAE, numerical computing and scientific visualization.
- Electronics, PCB, firmware, embedded and semiconductor workflows.
- Robotics, machine vision, sensing, control and edge systems.
- Additive, subtractive, laser and manual fabrication.
- Instrumentation, calibration, metrology and data acquisition.
- Digital twins and model-to-physical traceability.
- XR/AR/VR, spatial computing and immersive engineering visualization through open interfaces and optional vendor adapters.
- Local networks, distributed nodes, remote workers and optional cloud.
- Project, artifact, provenance, security, safety and evidence integration.
- Product development, manufacturing handoff and commercialization.

## Integration with existing EKTA assets

| Existing asset | UEIL responsibility |
|---|---|
| Shared Knowledge Control Plane | Reuse identity, taxonomy, evidence and governance |
| Engineering Fabric, PR #93 | Candidate participant/interface contracts; adoption remains pending approval |
| Engineering Enablement | Reuse engineering capability and practice foundations |
| CESA | Numerical, geometry, simulation and scientific computing |
| NCEA | NVIDIA-specific GPU/CUDA knowledge |
| HES / Hardware Engineering | Electronics, EDA, firmware and device workflows |
| EID | Component identification and evidence |
| Semiconductor Atlas | Semiconductor and processor knowledge |
| EKTA Studio | Workbench experience and tool integration |
| Agent Ecosystem | Agent roles, orchestration and policy |
| Execution Lab | Controlled procedures and execution evidence |
| VES | Validation and quality evidence |
| Invention Factory | Research-to-prototype and commercialization |

Existing subsystem records remain authoritative. UEIL references their canonical paths and identifiers and does not copy their knowledge records.

## System planes

Experience; Knowledge; Engineering; Compute; Device; Automation; Data; Connectivity; Trust. These are logical boundaries, not a requirement for one service per plane.

## Operational modes

| Mode | Required behavior |
|---|---|
| Local offline | Core projects, local models and installed toolchains remain useful without internet |
| Local online | Local authority retained; external sources and APIs accessed under policy |
| LAN / multi-node | Authenticated nodes share explicitly exported capabilities and artifacts |
| Remote private network | Encrypted authenticated connectivity and node-level policy |
| Hybrid cloud | Selected jobs delegated with cost, privacy, residency and retention controls |
| Air-gapped | Verified offline packages and controlled transfer media |

Offline-capable does not mean every optional model or tool is bundled. Each deployment declares its dependency closure and offline coverage.

## Current implementation boundary

Implemented in this branch:
- Draft 2020-12 device and capability schemas.
- Validated, read-only capability and deployment-profile catalogs.
- UEIL catalog repository integrated into the existing EKTA FastAPI application.
- GET list/detail endpoints for capabilities and deployment profiles.
- Automated schema, catalog, API, safety-default and navigation tests.

Not implemented:
- Hardware discovery or device drivers.
- Instrument acquisition or calibration workflow.
- CAD/EDA/CAE tool execution adapters.
- Job scheduler, remote worker or cloud dispatch.
- Autonomous agent execution or permission broker.
- Firmware flashing, GPIO, robot motion or fabrication actuation.
- Hardware-in-the-loop, physical safety certification or production deployment.

The current branch CI validation passed on commit d928c3e94fd3c82841817d906d32e672b3839b90 (push run 2007). A later documentation revision must be revalidated independently.

## Status vocabulary

Use PROPOSED, RESEARCHED, CONTRACTED, IMPLEMENTED, VALIDATED, NOT_RUN, BLOCKED and DEPRECATED distinctly. A documented target is not an implemented capability. A software test is not proof of physical safety or measurement accuracy.

## Navigation

- [Architecture](ARCHITECTURE.md)
- [Read-only API contract](API_CONTRACT.md)
- [Integration crosswalk](INTEGRATION_CROSSWALK.md)
- [Capability model](CAPABILITY_MODEL.md)
- [Deployment topologies](DEPLOYMENT_TOPOLOGIES.md)
- [Hardware platform](HARDWARE_PLATFORM.md)
- [Device integration](DEVICE_INTEGRATION.md)
- [AI and automation](AI_AGENT_AND_AUTOMATION.md)
- [Engineering toolchains](ENGINEERING_TOOLCHAINS.md)
- [Safety and security](SAFETY_SECURITY.md)
- [Data and evidence](DATA_EVIDENCE_AND_LIFECYCLE.md)
- [Roadmap](IMPLEMENTATION_ROADMAP.md)
- [Acceptance criteria](ACCEPTANCE_CRITERIA.md)
- [Source register](SOURCE_REGISTER.md)
- [ADR-0001](ADR-0001-LOCAL-FIRST-INTEGRATED-LAB.md)
- [Capability catalog](../../catalogs/ueil/capabilities.json)
- [Deployment profiles](../../catalogs/ueil/deployment-profiles.json)
- [Device schema](../../schemas/ueil-device.schema.json)
- [Capability schema](../../schemas/ueil-capability.schema.json)

EKTA remains the engineering knowledge and techniques environment. UEIL is its connected engineering execution and laboratory domain. Any future JARYAN integration requires an explicit project decision and interface contracts.
