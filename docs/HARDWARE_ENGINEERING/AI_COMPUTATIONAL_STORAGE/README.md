# AI Computational Storage (AICS)

**Workstream ID:** EKTA-HES-AICS-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — architecture baseline and implementation plan  
**Parent:** Hardware & Embedded Systems Engineering (HES)  
**Created:** 2026-12-11

## Purpose
Define and incrementally validate a modular computational-storage platform that moves selected data-processing operations closer to persistent storage. Target workloads include AI model asset management, vector-index operations, retrieval preprocessing, compression, filtering and measured data-movement reduction.

AICS does not claim that NAND flash replaces DRAM, system RAM, GPU memory or a general-purpose accelerator. Model execution is partitioned across storage, device memory, host memory and accelerators according to measured latency, bandwidth, capacity, power and thermal constraints.

## Initial product decision
The first prototype is a **Computational Storage Processor (CSP)** attached to an ordinary NVMe SSD through a host platform. It is not a custom NAND controller or custom NVMe SSD. This reduces initial silicon, firmware, signal-integrity, qualification and supply-chain risk.

Integrated **Computational Storage Drive (CSD)** development is a later phase gated by prototype evidence and a cost/performance case.

## Scope
- NVMe-backed model and dataset storage.
- Host-side control plane and device capability discovery.
- Optional FPGA-based data-processing plane.
- Device-local volatile memory for bounded working sets.
- AI data-path experiments: vector search, filtering, compression, quantization transforms and chunk preprocessing.
- Reproducible benchmarks against host-only baselines.
- Security, isolation, update, thermal and power controls.
- Hardware/software interface contracts and replaceable accelerator adapters.

## Non-goals for v0.1
- Replacing CPU, GPU, system RAM or VRAM.
- Running arbitrary full LLM inference on NAND.
- Designing or fabricating a NAND flash controller.
- Claiming CXL, SNIA or NVMe conformance without platform qualification and applicable conformance evidence.
- Unattended firmware flashing, power switching or destructive device operations.

## Architecture classification

| Dimension | Decision |
|---|---|
| Product class | Modular computational storage processor |
| Deployment | Local-first; host-attached |
| Storage interface | NVMe SSD; PCIe host interface |
| Compute | Host CPU first; FPGA optional |
| Device memory | Platform-dependent; explicitly budgeted |
| Control plane | Linux service + versioned capability manifest |
| Data plane | Host I/O initially; accelerator offload after measurement |
| AI integration | Storage-aware runtime adapters |
| Extensibility | Replaceable storage, accelerator and runtime adapters |

## Workstream status

| Deliverable | Status |
|---|---|
| Product boundary and architecture | PROPOSED |
| Requirements and acceptance criteria | PROPOSED |
| Initial BOM profile | PROPOSED; no parts procured |
| Standards/source review | RESEARCHED; bounded to source register |
| Prototype hardware | NOT_RUN |
| Firmware / driver | NOT_RUN |
| Benchmark | NOT_RUN |
| Safety and security validation | NOT_RUN |
| Product readiness | NOT_RUN |

## Navigation
- [Architecture](ARCHITECTURE.md)
- [Requirements](REQUIREMENTS.md)
- [Implementation plan](IMPLEMENTATION_PLAN.md)
- [BOM profiles](BOM_PROFILES.md)
- [Verification and acceptance](VERIFICATION_AND_ACCEPTANCE.md)
- [Source register](SOURCE_REGISTER.md)
- [Architecture decision](ADR-0001-modular-csp-first.md)

No performance, interoperability, safety, compatibility, power or cost claim is promoted to VERIFIED or VALIDATED without an identified test, configuration, raw result, analysis method and review record.
