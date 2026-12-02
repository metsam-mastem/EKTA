---
id: EKTA-CON-000010
canonical_name: Microprocessor
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains:
  - computer-engineering
  - semiconductor-ic
  - embedded-firmware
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
  - MPU
  - CPU microprocessor
  - ریزپردازنده
confidence: medium
sources:
  - id: INTEL-SDM
    url: https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html
    title: Intel 64 and IA-32 Architectures Software Developer Manuals
    source_type: manufacturer_architecture_manual
    accessed: 2026-12-02
    relevance: ISA and programmer-visible architecture; not a complete physical implementation reference
  - id: RISC-V-SPEC
    url: https://docs.riscv.org/
    title: RISC-V Technical Specifications
    source_type: architecture_specification
    accessed: 2026-12-02
    relevance: Open ISA specification and extensions
---
# Microprocessor

## Definition
A microprocessor (MPU) is a processor implemented as an integrated semiconductor device or processor package, centered on executing instructions for general-purpose or domain-specific computation. Depending on generation and product class, it may require external memory, clock, power-management, storage or I/O support; modern MPUs may integrate many of these functions.

## Scope
The term describes a processor component and does not by itself specify ISA, word width, core count, performance, memory integration or intended application. It must be distinguished from an MCU, DSP, GPU, NPU, soft CPU core, CPU IP block and complete SoC. Commercial usage sometimes overlaps with application processor and SoC; record the actual integration boundary.

## Purpose
A microprocessor executes software-controlled operations and coordinates computation, memory access, interrupts and system interfaces.

## Role
The MPU is commonly the main computation element of a computer or embedded platform. It may operate with external DRAM, nonvolatile storage, chipset/platform controllers and companion ICs, or may integrate these functions into a larger SoC.

## Mechanism
A processor fetches, decodes and executes instructions according to its ISA and microarchitecture. Implementation may include pipelines, execution units, caches, branch prediction, MMU, interrupt logic, coherency and power management. These features are implementation-specific and must not be inferred solely from ISA compatibility.

## Trade-offs
MPUs can provide broad software ecosystems and high compute capability but may require more complex board design, memory interfaces, power sequencing, thermal management and firmware/OS integration than a small MCU. Integration level varies widely.

## Verification
Record exact part number and suffix, ISA revision/profile, core/microarchitecture, package, memory interface, boot/reset, power rails, clock limits, thermal conditions, errata and lifecycle. Use architecture manuals for ISA behavior and the exact device datasheet/reference manual for physical product capabilities.
