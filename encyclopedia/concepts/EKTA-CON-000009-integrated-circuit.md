---
id: EKTA-CON-000009
canonical_name: Integrated Circuit
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains:
  - semiconductor-ic
  - electrical-electronic
layers:
  - physical-implementation
  - hardware-architecture
knowledge_types:
  - concept
  - component
  - architecture
  - specification
  - evidence
aliases:
  - IC
  - Integrated Circuit
  - تراشه مجتمع
confidence: medium
sources:
  - id: TI-AN-IC
    url: https://www.ti.com/lit/an/szza036/szza036.pdf
    title: Texas Instruments — Semiconductor and Integrated Circuit technology learning material
    source_type: manufacturer_technical_document
    accessed: 2026-12-02
    relevance: Semiconductor and IC technology context; validate exact revision and scope before extracting claims
  - id: JEDEC
    url: https://www.jedec.org/
    title: JEDEC standards organization
    source_type: standards_body
    accessed: 2026-12-02
    relevance: Semiconductor terminology, packaging and memory standards discovery
---
# Integrated Circuit

## Definition
An integrated circuit (IC) is a semiconductor-based electronic circuit in which multiple devices and/or circuit elements are fabricated and interconnected as an integrated structure, typically on a semiconductor die. An IC may implement digital logic, analog signal processing, memory, computation, power management, sensing, radio-frequency functions or mixed-signal combinations.

## Scope
This concept covers monolithic ICs and provides distinctions from discrete semiconductor devices, multi-chip modules, systems-in-package and chiplet packages. A package containing multiple dies is not automatically one monolithic integrated circuit. A complete electronic board is not an IC.

## Purpose
ICs integrate circuit functions to improve size, repeatability, performance, power, reliability, manufacturability or cost relative to a particular discrete implementation.

## Role
An IC is a component-level building block in electronic systems. Its role may be signal acquisition, computation, storage, control, power conversion, communication, protection or interface translation.

## Mechanism
A typical IC contains semiconductor devices and interconnect structures formed through wafer fabrication processes, then electrically connected to package terminals through an assembly process. Functional behavior depends on circuit topology, device physics, fabrication variation, package parasitics, operating conditions and external circuit context.

## Trade-offs
Integration can reduce board area and interconnect parasitics but can increase thermal density, supply-chain concentration, repair complexity and dependence on proprietary documentation or tooling. A highly integrated SoC may reduce component count while increasing platform-level coupling.

## Verification
Verify the exact device identity, ordering code, package and pinout against manufacturer documentation. Electrical claims require the exact datasheet revision, conditions and limits. Distinguish typical characteristics from guaranteed limits and absolute maximum ratings. Use EKTA's unknown-IC identification protocol for unidentified components.
