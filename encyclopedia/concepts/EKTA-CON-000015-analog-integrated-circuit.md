---
id: EKTA-CON-000015
canonical_name: Analog Integrated Circuit
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains: [semiconductor-ic, electrical-electronic]
layers: [physical-implementation, hardware-architecture]
knowledge_types: [concept, component, specification, evidence]
aliases: [Analog IC, Linear IC, تراشه آنالوگ]
confidence: medium
sources:
  - id: TI-LM358
    url: https://www.ti.com/product/LM358
    title: Texas Instruments LM358 product documentation
    source_type: manufacturer_product_documentation
    accessed: 2026-12-02
    relevance: Dual operational amplifier example
---
# Analog Integrated Circuit

## Definition
An analog IC processes continuous-time or continuous-amplitude electrical signals using semiconductor circuits such as amplifiers, comparators, references, filters, regulators and signal-conditioning blocks.

## Scope
Includes op-amps, comparators, instrumentation amplifiers, voltage references, filters, oscillators, PLLs, ADC/DAC front ends, audio/RF blocks and analog power-control devices. Mixed-signal devices combine analog and digital functions and should be classified accordingly.

## Purpose
Analog ICs amplify, compare, condition, convert, regulate or generate signals and power.

## Role
They connect physical sensors, transducers and power systems to digital controllers and communication systems.

## Mechanism
Analog behavior depends on transistor operating regions, feedback networks, biasing, compensation, device noise and parasitic effects. Datasheet behavior is conditional on supply, load, frequency, common-mode range and temperature.

## Trade-offs
Precision, bandwidth, noise, power, stability, input/output range, cost and package are interdependent. Rail-to-rail, low-noise or high-speed labels require parameter-level verification.

## Verification
Record topology, channel count, supply, common-mode range, output swing, gain-bandwidth, slew rate, offset, bias current, noise, stability, load and temperature. Never select an op-amp by pin count alone.
