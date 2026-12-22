# Vendor Ecosystem Atlas — Execution Roadmap

**Parent:** Global Technology & Computing Systems Atlas (GTCSA)  
**Related deep dive:** NVIDIA Computing & Engineering Atlas (NCEA)  
**Status:** PROPOSED  
**Date:** 2026-12-09

## Existing repository assets

- `encyclopedia/technology-systems/`: company ecosystem overview, cross-vendor comparison, heterogeneous computing reference architecture and research register.
- `encyclopedia/nvidia-engineering/`: ten-document NVIDIA technical atlas spanning GPU execution, mathematics, geometry, simulation, AI/HPC, source reconstruction and verification.
- `docs/semiconductor-atlas/`: 16 specialist semiconductor and processor documents; indexed canonical concept records through EKTA-CON-000035.
- `architecture/umsf/`, `docs/MATHEMATICAL_UNIVERSE/`, `schemas/`, `taxonomy/`: shared engineering and data foundations.

## Vendor dossier acceptance contract

Each vendor dossier should contain:
1. Organization role and value-chain position.
2. Product and platform family map with exact generation boundaries.
3. Silicon and system architecture, where public evidence exists.
4. Firmware, drivers, operating systems and virtualization.
5. Compiler, runtime, SDK, API and developer tooling.
6. AI, HPC, cloud, edge and embedded execution paths.
7. Security, reliability, lifecycle and compatibility.
8. Open-source and standards participation.
9. Competitor/partner/supplier dependencies.
10. Source register, claim ledger, uncertainty and research backlog.

## Prioritized sequence

| Priority | Workstream | Primary focus | Deliverable |
|---|---|---|---|
| P0 | NVIDIA reconciliation | NCEA ↔ GTCSA, CUDA stack, architecture generations | crosswalk and gap register |
| P0 | Apple | Apple silicon, Metal, Core ML, OS/platform integration | vendor dossier |
| P0 | Intel | CPU/Xe, oneAPI/SYCL, OpenVINO, FPGA lineage | vendor dossier |
| P0 | Google | TPU, JAX/XLA, Android, distributed/cloud infrastructure | vendor dossier |
| P0 | Microsoft | Windows, WSL, DirectX, .NET, Azure and developer stack | vendor dossier |
| P1 | AMD | Zen, chiplets, Instinct, ROCm/HIP | vendor dossier |
| P1 | Arm | ISA, Cortex/Neoverse, IP licensing, platform firmware | vendor dossier |
| P1 | Qualcomm | Snapdragon, modem/RF, DSP/NPU, edge/automotive | vendor dossier |
| P1 | AWS/Meta/IBM | hyperscale compute, custom silicon, open platforms | vendor dossiers |
| P1 | TSMC/Samsung/ASML | foundry, memory, packaging and lithography | manufacturing value-chain atlas |
| P2 | Synopsys/Cadence/Broadcom/Micron/SK hynix | EDA, networking and memory | specialist dossiers |

## Research maturity

A vendor dossier is not complete because its product page is listed. It becomes RESEARCHED only when source-backed claims, exact scope and gaps are recorded. VERIFIED is reserved for claims supported by appropriate primary evidence or reproducible tests. Hardware behavior requires exact model/configuration and test artifacts.

## Commercial and practical lens

For each platform, evaluate cost-to-useful-work, power/thermal envelope, hardware availability, software lock-in, migration effort, open-source alternatives, support window and local/offline feasibility. Prioritize reproducible work that can run on available devices before proposing custom silicon or expensive infrastructure.
