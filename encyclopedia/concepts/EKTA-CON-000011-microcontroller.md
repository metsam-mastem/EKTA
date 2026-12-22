---
id: EKTA-CON-000011
canonical_name: Microcontroller
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains:
  - embedded-firmware
  - computer-engineering
  - semiconductor-ic
  - electrical-electronic
layers:
  - firmware-control
  - hardware-architecture
  - physical-implementation
knowledge_types:
  - concept
  - component
  - architecture
  - specification
  - evidence
aliases:
  - MCU
  - Microcontroller Unit
  - میکروکنترلر
confidence: medium
sources:
  - id: ARM-ARCH
    url: https://developer.arm.com/Architectures/Learn-the-Architecture
    title: Arm Learn the Architecture
    source_type: architecture_learning_resource
    accessed: 2026-12-02
    relevance: Arm architecture concepts; exact core manuals remain necessary for device-specific claims
  - id: MICROCHIP
    url: https://www.microchip.com/en-us/products/microcontrollers-and-microprocessors
    title: Microchip microcontroller and microprocessor product documentation
    source_type: manufacturer_product_documentation
    accessed: 2026-12-02
    relevance: MCU family discovery and device datasheets
  - id: ST-MCU
    url: https://www.st.com/en/microcontrollers-microprocessors.html
    title: STMicroelectronics microcontroller and microprocessor documentation
    source_type: manufacturer_product_documentation
    accessed: 2026-12-02
    relevance: MCU product family, datasheets, reference manuals and errata
---
# Microcontroller

## Definition
A microcontroller (MCU) is an integrated computing device intended primarily for embedded control. It typically combines one or more processor cores with on-chip memory and a set of peripherals such as timers, GPIO, serial interfaces, interrupt logic and often analog functions.

## Scope
MCU integration varies. Some devices rely on external memory or companion ICs, while advanced MCUs may include wireless connectivity, security, motor-control accelerators or substantial analog subsystems. Distinguish MCU from MPU, application SoC, DSP, programmable logic and a CPU core implemented inside an FPGA.

## Purpose
An MCU provides deterministic, cost- and power-conscious control of a device, process or subsystem through firmware and hardware peripherals.

## Role
MCUs commonly supervise sensors, actuators, communication interfaces, power states, safety functions and real-time control loops in appliances, industrial equipment, vehicles, instruments and consumer electronics.

## Mechanism
The processor core executes firmware while memory stores program/data and integrated peripherals provide hardware functions. Interrupts, timers, DMA, clocks, reset, watchdogs and power domains coordinate operation. Exact peripheral availability and pin mapping are order-code and package dependent.

## Trade-offs
MCUs can simplify a design and reduce external components, but memory/peripheral limits, clock performance, pin multiplexing, real-time behavior, security lifecycle and vendor toolchain dependence constrain system design. An MCU's nominal bit width does not fully describe its capability.

## Verification
For an exact MCU record the full order code, core/ISA, flash/ROM/SRAM, peripheral instances, pin mux, electrical ratings, clock tree, boot modes, debug/programming interfaces, security features, package, temperature grade, errata and datasheet/reference-manual revisions. Validate pinout and supply limits before programming or energizing.
