---
id: EKTA-CON-000029
canonical_name: Texas Instruments LM393
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains: [semiconductor-ic, electrical-electronic]
layers: [physical-implementation, hardware-architecture]
knowledge_types: [component, specification, evidence]
aliases: [LM393, Dual Comparator]
confidence: high
sources:
  - id: TI-LM393
    url: https://www.ti.com/product/LM393
    title: Texas Instruments LM393 product page
    source_type: manufacturer_product_documentation
    accessed: 2026-12-02
    relevance: Product status, output topology, voltage range and package variants
---
# Texas Instruments LM393

## Definition
The LM393 is a dual voltage comparator IC with open-collector/open-drain style outputs in the documented product family.

## Scope
This record distinguishes original LM393 from LM393B and other related LM193/LM293/LM2903 variants. Their specifications and temperature grades must not be merged.

## Purpose
It compares analog input voltages and provides a logic-compatible output state according to the differential input condition.

## Role
It is used for threshold detection, zero-crossing, window comparison, sensor switching and voltage supervision.

## Mechanism
Each comparator compares two input voltages and drives an output transistor stage. The open-collector output requires an external pull-up and permits wired logic when designed within limits.

## Trade-offs
The topology supports flexible pull-up voltage and wired logic, but output-high behavior depends on the external pull-up and load. Propagation delay, offset, common-mode range and input bias must be checked.

## Verification
Record exact suffix, supply range, common-mode range, input offset, propagation delay, output sink capability, pull-up voltage, package and temperature grade. Do not apply LM393B specifications to the original LM393.
