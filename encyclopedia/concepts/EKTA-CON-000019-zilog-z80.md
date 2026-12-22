---
id: EKTA-CON-000019
canonical_name: Zilog Z80 CPU
status: RESEARCHED
revision: 0.1.0
created: 2026-12-02
updated: 2026-12-02
domains: [computer-engineering, semiconductor-ic, embedded-firmware]
layers: [hardware-architecture, physical-implementation, firmware-control]
knowledge_types: [component, architecture, specification, evidence]
aliases: [Z80, Zilog Z80, Z84C00 family]
confidence: medium
sources:
  - id: ZILOG-Z80-MANUAL
    url: https://www.zilog.com/docs/z80/z80cpu_um.pdf
    title: Zilog Z80 Family CPU User Manual
    source_type: manufacturer_user_manual
    accessed: 2026-12-02
    relevance: CPU architecture, registers, instruction set and bus operation
  - id: ZILOG-Z80-SPEC-ARCHIVE
    url: https://zxe.io/depot/documents/technical/Z80%20Family%20Data%20Book%20%281989-01%29%28Zilog%29%28%2300-2490-01%29%28en%29.pdf
    title: Zilog Z80 Family Data Book, January 1989
    source_type: historical_manufacturer_document_archive
    accessed: 2026-12-02
    relevance: Historical product specifications and ordering variants; archived scan
---
# Zilog Z80 CPU

## Definition
The Zilog Z80 is an 8-bit microprocessor architecture and processor family with a long-lived ecosystem of compatible and derivative implementations.

## Scope
This record covers the Z80 CPU family at architecture/family level. Exact NMOS/CMOS ordering codes, speed grades, packages and later derivatives require individual part records.

## Purpose
The Z80 provided a general-purpose 8-bit processor for embedded control, terminals, instruments, calculators, computers and other digital systems.

## Role
It acts as a CPU connected to program/data memory and peripheral controllers through address, data and control buses.

## Mechanism
The Z80 architecture includes an 8-bit data path, 16-bit address registers, alternate register sets, interrupt modes and memory-refresh behavior described in Zilog's CPU manual. Exact electrical behavior varies by device variant and speed grade.

## Trade-offs
Its mature software ecosystem and broad historical adoption are valuable for maintenance and retrocomputing. Legacy voltage, timing, power and toolchain constraints require exact variant identification.

## Verification
Use the Zilog CPU user manual for architectural behavior and exact product specification for clock, package, pinout and electrical ratings. Archived family data books are useful historical evidence but should be cross-checked against the exact device revision.
