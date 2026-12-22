---
id: EKTA-CON-000031
canonical_name: 1N4148 High-Speed Switching Diode
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains: [semiconductor-ic, electrical-electronic]
layers: [physical-implementation]
knowledge_types: [component, specification, evidence]
aliases: [1N4148, Small Signal Switching Diode]
confidence: medium
sources:
  - id: NEXPERIA-1N4148
    url: https://www.nexperia.com/product/1N4148
    title: Nexperia 1N4148 product information
    source_type: manufacturer_product_information
    accessed: 2026-12-02
    relevance: Device description, package and manufacturing/support transfer notice
  - id: NEXPERIA-1N4148-DS
    url: https://assets.nexperia.com/documents/data-sheet/1N4148_1N4448.pdf
    title: 1N4148; 1N4448 High-speed diodes datasheet
    source_type: manufacturer_historical_datasheet
    accessed: 2026-12-02
    relevance: Original electrical and package specification; historical revision
---
# 1N4148 High-Speed Switching Diode

## Definition
The 1N4148 is a small-signal high-speed switching diode used for signal steering and general-purpose switching applications.

## Scope
This record describes the 1N4148 type and the referenced historical datasheet. Manufacturer support and production arrangements can vary; Nexperia states that production and selling of the glass-diode family have been transferred under license to TAK CHEONG.

## Purpose
It provides fast switching and unidirectional current conduction in low-power signal circuits.

## Role
It is used in logic protection/steering, clipping, switching, timing and signal-routing circuits within its rated electrical limits.

## Mechanism
The PN junction conducts forward current and blocks reverse current subject to voltage, current, temperature and transient limits. Reverse recovery behavior matters in switching applications.

## Trade-offs
The small glass axial package and fast switching are useful, but it is not a general power rectifier or a substitute for a TVS diode. Marking and source traceability matter because the type is widely second-sourced.

## Verification
Confirm cathode marking, package, exact manufacturer, reverse-voltage and current ratings, power dissipation, recovery characteristics and temperature. For unknown glass diodes, do not identify from appearance alone.
