---
id: EKTA-CON-000025
canonical_name: Microchip 24LC256
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains: [semiconductor-ic, electrical-electronic, embedded-firmware]
layers: [physical-implementation, hardware-architecture, firmware-control]
knowledge_types: [component, specification, interface, evidence]
aliases: [24LC256, 256-Kbit I2C EEPROM]
confidence: high
sources:
  - id: MICROCHIP-24LC256-PRODUCT
    url: https://www.microchip.com/en-us/product/24LC256
    title: Microchip 24LC256 product documentation
    source_type: manufacturer_product_documentation
    accessed: 2026-12-02
    relevance: Device status and published specifications
  - id: MICROCHIP-DS20001203
    url: https://ww1.microchip.com/downloads/en/DeviceDoc/24AA256-24LC256-24FC256-256-Kbit-I2C-Serial-EEPROM-20001203X.pdf
    title: 24AA256/24LC256/24FC256 256-Kbit I2C Serial EEPROM Datasheet
    source_type: manufacturer_datasheet
    accessed: 2026-12-02
    relevance: Exact device selection table, package and electrical details
---
# Microchip 24LC256

## Definition
The Microchip 24LC256 is a 256-Kbit serial EEPROM organized as 32K × 8 with an I²C-compatible two-wire interface.

## Scope
This record covers the 24LC256 member of the 24AA256/24LC256/24FC256 datasheet family. These variants have different supply and clock characteristics and must not be conflated.

## Purpose
It provides nonvolatile storage for configuration, calibration, counters, small logs and other persistent data.

## Role
The device is commonly attached to an MCU/MPU through an I²C bus and may share the bus with other addressable peripherals.

## Mechanism
The datasheet describes a 64-byte page-write buffer, self-timed erase/write cycle, hardware write protection and random/sequential read support. The 24LC256 operating-voltage range is 2.5–5.5 V and its specified maximum clock is 400 kHz; confirm conditions and current revision in the datasheet.

## Trade-offs
Serial EEPROM offers simple byte-addressable nonvolatile storage but lower capacity and write throughput than many Flash devices. Page boundaries, write-cycle timing and endurance must be handled in firmware.

## Verification
Confirm the exact 24LC256 order code, package, address-pin behavior, write-protect pin, bus pull-ups, voltage, timing and temperature grade. Do not apply 24AA256 or 24FC256 limits to the 24LC256 variant without checking the selection table.
