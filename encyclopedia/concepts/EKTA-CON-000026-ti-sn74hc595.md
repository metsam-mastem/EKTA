---
id: EKTA-CON-000026
canonical_name: Texas Instruments SN74HC595
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains: [semiconductor-ic, electrical-electronic, computer-engineering]
layers: [physical-implementation, hardware-architecture]
knowledge_types: [component, specification, interface, evidence]
aliases: [SN74HC595, 74HC595, 8-bit serial-in parallel-out shift register]
confidence: high
sources:
  - id: TI-SN74HC595-PRODUCT
    url: https://www.ti.com/product/SN74HC595
    title: Texas Instruments SN74HC595 product page
    source_type: manufacturer_product_documentation
    accessed: 2026-12-02
    relevance: Active status, package and functional details
  - id: TI-SN74HC595-DS
    url: https://www.ti.com/lit/ds/symlink/sn74hc595.pdf
    title: SNx4HC595 8-Bit Shift Registers With 3-State Output Registers Datasheet, Rev J
    source_type: manufacturer_datasheet
    accessed: 2026-12-02
    relevance: Pinout, timing and electrical characteristics
---
# Texas Instruments SN74HC595

## Definition
The SN74HC595 is an 8-bit serial-in, parallel-out shift register with a separate storage register and three-state parallel outputs.

## Scope
This record covers the TI SN74HC595 and the corresponding SNx4HC595 datasheet family. It does not imply every 74HC595 second-source device has identical electrical limits or package options.

## Purpose
It expands serial control into multiple parallel logic outputs and supports cascading multiple registers.

## Role
The device commonly provides GPIO expansion for microcontrollers, LED indicators and simple digital control circuits.

## Mechanism
Serial data is shifted through an 8-bit shift register; a separate storage-register clock transfers the value to output latches. Output enable controls high-impedance output state, and serial output supports cascading. The datasheet lists a 2–6 V supply range for the family; exact ratings depend on suffix and package.

## Trade-offs
It reduces MCU pin usage but adds serial update latency and does not provide power switching for loads beyond its specified output drive. External drivers may be required for LEDs, motors, relays or high-current loads.

## Verification
Use the exact TI datasheet revision to confirm pin numbers, clock limits, VIH/VIL, output current, propagation delay, package and temperature rating. Check the power-up state and output-enable behavior before connecting loads.
