---
id: EKTA-CON-000027
canonical_name: Texas Instruments LM358
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains: [semiconductor-ic, electrical-electronic]
layers: [physical-implementation, hardware-architecture]
knowledge_types: [component, specification, evidence]
aliases: [LM358, dual operational amplifier]
confidence: high
sources:
  - id: TI-LM358-PRODUCT
    url: https://www.ti.com/product/LM358
    title: Texas Instruments LM358 product page
    source_type: manufacturer_product_documentation
    accessed: 2026-12-02
    relevance: Device variants, lifecycle and electrical parameters
---
# Texas Instruments LM358

## Definition
The LM358 is a dual operational amplifier IC in a widely used bipolar-input amplifier family.

## Scope
This record distinguishes the original LM358 from later LM358B/BA variants and other vendor implementations. Specifications must be tied to the exact suffix and manufacturer.

## Purpose
It amplifies and conditions analog signals in low-cost sensor, control and signal-processing circuits.

## Role
The device often provides two analog amplifier channels between sensors, references, filters and downstream ADC/controller inputs.

## Mechanism
Each amplifier uses feedback to establish closed-loop gain and behavior. Input common-mode range, output swing, gain-bandwidth, slew rate, offset, bias current, load and supply topology constrain usable circuits.

## Trade-offs
The device is low-cost and broadly available, but classic LM358 characteristics are not equivalent to modern precision, low-noise or rail-to-rail amplifiers. Output swing and common-mode behavior must be checked against actual circuit rails.

## Verification
TI identifies LM358 as an active dual 30-V, 700-kHz operational amplifier; its product page distinguishes LM358B/BA variants with different specifications. Use the exact datasheet and suffix; do not transfer B/BA specifications to the original LM358.
