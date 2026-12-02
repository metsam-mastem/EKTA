---
id: EKTA-CON-000023
canonical_name: Raspberry Pi RP2040
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains: [embedded-firmware, computer-engineering, semiconductor-ic]
layers: [firmware-control, hardware-architecture, physical-implementation]
knowledge_types: [component, architecture, specification, evidence]
aliases: [RP2040, Raspberry Pi microcontroller]
confidence: high
sources:
  - id: RPI-RP2040-SPECS
    url: https://www.raspberrypi.com/products/rp2040/specifications/
    title: Raspberry Pi RP2040 specifications
    source_type: manufacturer_product_documentation
    accessed: 2026-12-02
    relevance: Core, SRAM, peripheral and lifecycle details
  - id: RPI-RP2040-DATASHEET
    url: https://datasheets.raspberrypi.org/rp2040/rp2040-datasheet.pdf
    title: Raspberry Pi RP2040 Datasheet
    source_type: manufacturer_datasheet
    accessed: 2026-12-02
    relevance: Device architecture, pinout, electrical characteristics and package
---
# Raspberry Pi RP2040

## Definition
The RP2040 is a microcontroller device designed by Raspberry Pi Ltd for embedded applications.

## Scope
This record describes the RP2040 silicon. It must be distinguished from Raspberry Pi Pico boards and other board-level products that include external flash, regulator, USB connector and supporting components.

## Purpose
The RP2040 provides general-purpose embedded processing with flexible IO and peripheral support.

## Role
It is the central controller in Raspberry Pi Pico-family boards and may be integrated into third-party designs with external nonvolatile storage and power circuitry.

## Mechanism
Raspberry Pi documents a dual-core Arm Cortex-M0+ processor, 264 KB on-chip SRAM, UART/SPI/I²C controllers, PWM, USB 1.1 controller/PHY and Programmable I/O state machines. The manufacturer states an expected production horizon through at least January 2041; lifecycle should be rechecked at time of design.

## Trade-offs
PIO provides flexible custom digital interfaces, but the device's memory and compute resources remain constrained compared with application processors. External QSPI flash and board power design are important parts of a complete system.

## Verification
Use the RP2040 datasheet and hardware design guide for pinout, boot, QSPI flash, power and timing. Do not confuse RP2040 chip features with Raspberry Pi Pico board features.
