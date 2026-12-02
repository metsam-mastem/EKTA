---
id: EKTA-CON-000022
canonical_name: STM32F103 Medium-Density Performance Line
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains: [embedded-firmware, computer-engineering, semiconductor-ic]
layers: [firmware-control, hardware-architecture, physical-implementation]
knowledge_types: [component, architecture, specification, evidence]
aliases: [STM32F103 medium-density, STM32F1 medium-density]
confidence: medium
sources:
  - id: ST-STM32F103-DOCS
    url: https://www.st.com/en/microcontrollers-microprocessors/stm32f103/documentation.html
    title: STMicroelectronics STM32F103 documentation
    source_type: manufacturer_documentation_portal
    accessed: 2026-12-02
    relevance: DS5319 family datasheet, RM0008 reference manual and errata
---
# STM32F103 Medium-Density Performance Line

## Definition
The STM32F103 medium-density performance line is a family of 32-bit Arm-based microcontrollers from STMicroelectronics.

## Scope
This is a family-level record, not a single ordering code. It must not be used as a substitute for exact STM32F103C8, R8, RB or other package/density variants.

## Purpose
The family provides general-purpose embedded processing with integrated Flash, SRAM, timers, analog peripherals and communication interfaces.

## Role
It is used in control, instrumentation, communication, motor and embedded application boards. Board compatibility depends on exact pin/package and peripheral variant.

## Mechanism
ST's family documentation describes Arm-based 32-bit MCUs with 64 or 128 KB Flash in the medium-density line, USB and CAN support, timers, ADCs and communication interfaces. RM0008 is the reference manual for the broader STM32F101/F102/F103/F105/F107 families; the exact device datasheet determines the available subset.

## Trade-offs
The family has a mature ecosystem and broad peripheral support, but exact package and silicon variants differ. Clock, memory and peripheral claims must be checked against the exact suffix and errata.

## Verification
Use the exact device datasheet, RM0008 and relevant errata. Do not infer the available Flash size, pin count, ADC channels or peripheral count from the family name alone.
