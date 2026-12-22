---
id: EKTA-CON-000012
canonical_name: System on Chip
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains:
  - semiconductor-ic
  - computer-engineering
  - embedded-firmware
  - electrical-electronic
layers:
  - hardware-architecture
  - physical-implementation
  - firmware-control
knowledge_types:
  - concept
  - component
  - architecture
  - specification
  - evidence
aliases:
  - SoC
  - System-on-Chip
  - سامانه روی تراشه
confidence: medium
sources:
  - id: ARM-ARCH
    url: https://developer.arm.com/Architectures/Learn-the-Architecture
    title: Arm Learn the Architecture
    source_type: architecture_learning_resource
    accessed: 2026-12-02
    relevance: Processor and system architecture context
  - id: RISC-V-SPEC
    url: https://docs.riscv.org/
    title: RISC-V Technical Specifications
    source_type: architecture_specification
    accessed: 2026-12-02
    relevance: ISA component that may be implemented within an SoC
  - id: NXP
    url: https://www.nxp.com/
    title: NXP Semiconductors product documentation
    source_type: manufacturer_product_documentation
    accessed: 2026-12-02
    relevance: Application processor and embedded SoC families
---
# System on Chip

## Definition
A System on Chip (SoC) integrates multiple system-level functions into one semiconductor die or tightly defined integrated device. It commonly includes CPU cores, memory controllers, interconnect, peripheral controllers and may include GPU, DSP, NPU, image/video, security, connectivity and analog subsystems.

## Scope
SoC describes a system-integration boundary, not a single ISA or processor class. It may contain MCU-like control cores, application CPU clusters, accelerators and interfaces. A multi-die package or SiP is not necessarily a monolithic SoC; record whether the integration is single-die, multi-die or package-level.

## Purpose
An SoC reduces external component count and integrates compute, connectivity, memory and control functions for a target platform.

## Role
The SoC often serves as the central platform device in mobile, embedded, networking, automotive, industrial and consumer systems.

## Mechanism
Internal IP blocks connect through on-chip fabrics and shared or dedicated memory paths. Clock/reset controllers, power domains, interrupt routing, DMA, security controllers and boot logic coordinate the subsystems. Software support spans boot ROM, firmware, drivers, operating systems and vendor SDKs.

## Trade-offs
SoCs improve integration and can reduce board size and system power, but increase thermal concentration, design complexity, software coupling, vendor dependence and repair difficulty. Internal block composition may vary by model, stepping, package or market.

## Verification
Use exact product documentation to establish die/package integration, CPU/GPU/NPU blocks, memory interfaces, IO, power domains, boot, security, package, thermal and lifecycle. Distinguish marketing-family diagrams from guaranteed capabilities of an exact orderable device.
