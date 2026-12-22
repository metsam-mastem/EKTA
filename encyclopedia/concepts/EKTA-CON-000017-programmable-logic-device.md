---
id: EKTA-CON-000017
canonical_name: Programmable Logic Device
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains: [semiconductor-ic, computer-engineering, electrical-electronic]
layers: [hardware-architecture, physical-implementation]
knowledge_types: [concept, component, architecture, specification, evidence]
aliases: [PLD, PAL, PLA, GAL, CPLD, FPGA, منطق قابل برنامه‌ریزی]
confidence: medium
sources:
  - id: AMD-XILINX
    url: https://www.amd.com/en/products/adaptive-socs-and-fpgas.html
    title: AMD Adaptive SoC and FPGA product documentation
    source_type: manufacturer_product_documentation
    accessed: 2026-12-02
    relevance: FPGA and adaptive compute product families
---
# Programmable Logic Device

## Definition
A programmable logic device (PLD) is a semiconductor device whose digital logic behavior or interconnect can be configured after fabrication using a supported programming or configuration mechanism.

## Scope
Includes PROM-based logic, PAL, PLA, GAL, CPLD and FPGA. Programmable SoC devices may combine hard processor subsystems with programmable fabric. A soft CPU instantiated in FPGA fabric is not a separate physical MCU die.

## Purpose
PLDs allow custom logic, state machines, interfaces, acceleration and hardware prototyping without manufacturing a custom ASIC for every design.

## Role
They implement reconfigurable digital logic and can bridge, preprocess, accelerate or control other system components.

## Mechanism
Configuration data defines logic functions and routing. Architecture varies from product-term arrays to macrocells and LUT-based fabrics with flip-flops, block RAM, DSP resources and high-speed transceivers.

## Trade-offs
Reconfigurability shortens hardware iteration and supports field updates, but adds configuration memory, toolchain, timing closure, power and verification complexity. Resource counts alone do not guarantee timing or system performance.

## Verification
Record exact device, family, speed grade, package, logic resources, memory/DSP/transceiver resources, configuration mode, bitstream format, supported tools, security and power-up behavior. Verify toolchain support and configuration compatibility for exact silicon.
