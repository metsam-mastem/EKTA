---
id: EKTA-CON-000021
canonical_name: Microchip ATmega328P
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains: [embedded-firmware, computer-engineering, semiconductor-ic]
layers: [firmware-control, hardware-architecture, physical-implementation]
knowledge_types: [component, architecture, specification, evidence]
aliases: [ATmega328P, megaAVR 328P]
confidence: high
sources:
  - id: MICROCHIP-ATMEGA328P
    url: https://www.microchip.com/en-us/product/ATmega328P
    title: Microchip ATmega328P product page and datasheet index
    source_type: manufacturer_product_documentation
    accessed: 2026-12-02
    relevance: Exact device features, ordering variants and lifecycle state
---
# Microchip ATmega328P

## Definition
The ATmega328P is an 8-bit AVR RISC microcontroller from Microchip's megaAVR family.

## Scope
This record describes the device family as documented by Microchip. Package and ordering suffixes must be separated into distinct variant records when they change physical or electrical characteristics.

## Purpose
It provides embedded control with on-chip program/data memory and integrated digital/analog peripherals.

## Role
The MCU is widely used in small control boards and educational/embedded platforms. Board-level implementations may add external USB-to-serial, power, clock or interface components.

## Mechanism
Microchip describes 32 KB ISP Flash, 2 KB SRAM, 1 KB EEPROM, 23 general-purpose I/O lines, timers, USART, SPI, TWI/I²C and ADC capability. Exact ADC channel availability depends on package variant.

## Trade-offs
Its small memory footprint and 8-bit core suit simple control tasks, while memory, throughput, peripheral and pin-count limits constrain more complex workloads. Microchip currently marks the product Not Recommended for New Designs (NRND); this status must be rechecked before a new design decision.

## Verification
Use the exact Microchip datasheet and silicon errata. Check package-specific pinout, ADC channel count, operating voltage/frequency conditions, fuse configuration, bootloader and programming interface. Do not treat NRND as discontinued or unavailable; record lifecycle terminology exactly as published.
