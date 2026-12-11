# TP2040 — Capability Architecture

**Document ID:** EKTA-TP2040-ARCH-0001  
**Version:** 0.1.0  
**Status:** PROPOSED capability model

## 1. Architecture objective

Define the capability system required to move from research to repeatable products and industrial operations. This is a capability map, not a new EKTA taxonomy, runtime, laboratory or organizational registry.

## 2. Capability domains

| ID | Capability domain | Required outcomes | Existing EKTA authority to reuse |
|---|---|---|---|
| CAP-01 | Scientific foundations | Valid models, assumptions, units and uncertainty | Scientific Engineering Atlas; MUA |
| CAP-02 | Technology intelligence | Vendor, patent, standards, market and supply-chain evidence | GTCSA; research/source registries |
| CAP-03 | Systems architecture | Requirements, interfaces, trade-offs and architecture decisions | UMSF; systems engineering |
| CAP-04 | Compute architecture | CPU/GPU/NPU/FPGA, memory, interconnect and scheduling | EDPA; GTCSA; NCEA |
| CAP-05 | Semiconductor engineering | Device, RTL, verification, physical design and packaging knowledge | Semiconductor Atlas; EDPA |
| CAP-06 | Software platforms | OS, drivers, compiler, runtime, SDK, APIs and developer tools | Runtime; software engineering |
| CAP-07 | AI systems | Model lifecycle, inference, evaluation, deployment and safety | AI/ML domains; Agent Ecosystem |
| CAP-08 | Embedded and edge | Firmware, connectivity, sensing, control and lifecycle | HES; EID; UEIL |
| CAP-09 | Robotics and automation | Perception, planning, control, integration and safety | UEIL; robotics/control domains |
| CAP-10 | Materials and manufacturing | Materials, process planning, fabrication and quality | Manufacturing/materials domains; UEIL |
| CAP-11 | Energy and thermal | Power conversion, energy efficiency, thermal design and cooling | PESA; power/thermal knowledge |
| CAP-12 | Verification and reliability | Test strategy, traceability, reliability and failure analysis | VES; HES; UEIL |
| CAP-13 | Product engineering | Product requirements, lifecycle, configuration and release | UPDS; Engineering Enablement |
| CAP-14 | Industrial operations | Supply chain, procurement, production planning and service | Industrial/manufacturing knowledge |
| CAP-15 | Commercialization | Customer discovery, pricing, sales, support and partnerships | Decision Lab; project controls |
| CAP-16 | IP and standards | Patent strategy, licensing, standards and freedom-to-operate review | References; legal review workflow |
| CAP-17 | Finance and capital | Budget, runway, unit economics and investment gates | Decision Lab; project controls |
| CAP-18 | Organization and talent | Skill matrix, recruiting, training and technical leadership | Engineering Enablement |
| CAP-19 | Security and governance | Threat models, access, privacy, safety and audit | Existing security/governance contracts |

## 3. Capability maturity

Each capability shall be tracked independently using these states:

- DISCOVERED — capability identified; scope unreviewed.
- RESEARCHED — sources and alternatives assessed.
- SPECIFIED — requirements and interfaces defined.
- PROTOTYPED — bounded implementation exists.
- TESTED — test executed with recorded result.
- VALIDATED — acceptance criteria met for stated conditions.
- OPERATIONAL — repeatable process and support ownership exist.
- INDUSTRIALIZED — production process, quality controls and supply path exist.
- COMMERCIALIZED — paying customer and delivery evidence exist.

A capability may be mature in one product context and immature in another. Never infer maturity across contexts.

## 4. Cross-cutting engineering planes

1. **Knowledge plane:** canonical knowledge, evidence, source lineage and decisions.
2. **Design plane:** requirements, models, architecture, CAD/EDA and configuration.
3. **Compute plane:** processors, accelerators, memory, storage, network and runtime.
4. **Execution plane:** controlled tool and lab operations through existing UEIL boundaries.
5. **Product plane:** lifecycle, BOM, build, release, support and change management.
6. **Commercial plane:** customer, pricing, contracts, delivery, service and financial metrics.
7. **Trust plane:** identity, access, security, safety, compliance and audit.

These are logical views. They do not mandate separate microservices or parallel control planes.

## 5. Reference product architecture candidate

**Universal Heterogeneous Compute System (UHCS)** is a product hypothesis for exploration. Its candidate elements are:

- Resource inventory and capability descriptors.
- Workload and hardware compatibility model.
- Benchmark and telemetry collection.
- Policy-aware workload placement.
- Runtime adapters for available CPU/GPU/FPGA/edge targets.
- Reproducible packaging and deployment profiles.
- Operator interface and API.
- Evidence bundle for each benchmark and deployment.

The first implementation should be software-first and may use a simulator or commodity hardware. It must not claim to be a universal scheduler, compiler or hardware fabric until interoperability and workload evidence demonstrate that scope.

## 6. Interface principles

- Capability description is not authorization.
- Planning is not execution.
- Execution is not verification.
- Vendor APIs are isolated behind replaceable adapters.
- Device access requires explicit permission and safety review.
- Benchmark results are bound to exact hardware/software/configuration.
- All persistent outputs carry provenance and version information.

## 7. Architecture decision gates

Before implementation: approve product hypothesis, target workload, interfaces, non-goals, threat model, data model and acceptance tests. Before physical integration: approve device-specific safety, electrical, thermal, firmware and recovery procedures. Before commercial deployment: approve security, licensing, support, warranty and serviceability.
