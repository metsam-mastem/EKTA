# 07 — Historical timeline and architecture lineages

**Status:** RESEARCHED framework; individual historical claims require source-level records.  
**Rule:** dates below are approximate milestones, not universal invention or first-commercial-shipment claims.

## 1. Why a timeline is not a family tree

A chronology answers when technologies emerged. A lineage records technical inheritance, compatibility, design ownership, ISA continuity or product succession. These are different relationships. Do not infer that a newer processor is a direct descendant of an older one merely because it has a larger word size or shares a brand.

Each timeline entry must distinguish:
- invention/public announcement;
- first working prototype;
- sampling;
- commercial introduction;
- volume production;
- later revision or successor;
- archival source date versus event date.

## 2. Semiconductor technology eras

| Era / approximate period | Technology themes | Evidence focus |
|---|---|---|
| Before integrated circuits | Vacuum tubes, discrete diodes, germanium and silicon transistors | Device physics, early component catalogs, museum archives |
| Late 1950s–1960s | Early monolithic ICs, planar process, early logic and analog ICs | Original patents, manufacturer data books, contemporary technical papers |
| 1960s–1970s | SSI/MSI, RTL/DTL/TTL/ECL, calculator and control ICs | Logic-family data books, military/industrial variants |
| 1970s | 4-bit and 8-bit microprocessors, ROM/RAM, early microcontrollers | Original datasheets, instruction manuals, board schematics |
| 1980s | 16-bit/32-bit CPUs, 8-bit MCU expansion, CMOS scaling, PC chipsets | Architecture manuals, chipset data books, platform diagrams |
| 1990s | Superscalar/out-of-order CPUs, integrated cache, DSPs, advanced MCU peripherals | Core manuals, errata, process/product briefs |
| 2000s | Multicore CPUs, SoCs, mobile application processors, advanced wireless | Platform documentation, memory/IO topology |
| 2010s | Heterogeneous compute, GPU compute, low-power IoT MCUs, RISC-V ecosystem growth | ISA specs, SoC manuals, developer reference manuals |
| 2020s onward | Chiplets, advanced packaging, HBM, NPUs, security islands, heterogeneous systems | Package architecture, die topology, interconnect and software-stack evidence |

These periods overlap. Different markets and process technologies evolve at different rates.

## 3. Historical processor families — research map

### Early and classic 4/8-bit processors
- Intel 4004, 8008, 8080 and 8085 lineages.
- MOS Technology 6502 family and derivatives.
- Zilog Z80 and compatible/related implementations.
- Motorola 6800 family and related 8-bit controllers.
- RCA 1802 and other historically significant architectures.
- Early single-chip microcontrollers and calculator/control processors.

For each family record architecture, bus width, addressing model, instruction encoding, clocking, interrupt model, memory interface, package variants, power requirements and original documentation.

### 16/32-bit and workstation/embedded lineages
- Intel 8086/8088 and x86 evolution.
- Motorola 68000 family.
- National Semiconductor 32000, DEC VAX implementations and other historical architectures where primary evidence is available.
- MIPS, SPARC, Power/PowerPC and Arm architecture lineages.
- Embedded 32-bit families and DSP architectures.

### Microcontroller lineages
- Intel MCS-48 and MCS-51/8051.
- Microchip PIC families.
- Atmel AVR and successor Microchip AVR families.
- Arm Cortex-M implementations across multiple vendors.
- Renesas RL78/RX/RA, NXP LPC/MCX, STM32, TI MSP430/C2000 and other vendor families.
- Wireless MCUs such as ESP-class devices; classify exact SoC/MCU integration accurately.

### Modern application and heterogeneous processors
- x86-64 desktop/server/mobile processor families.
- Arm application processor and server families.
- RISC-V application and embedded implementations.
- GPU compute architectures, AI accelerators and integrated SoCs.
- Chiplet and multi-die packages.

This is a research queue, not a claim that every named family has already been cataloged or that all examples are directly related.

## 4. Lineage relationship rules

Use the repository's typed predicates:
- `EXTENDS`: an ISA/specification revision extends a prior specification.
- `IMPLEMENTS`: a physical processor implements an ISA or architecture profile.
- `SUPERSEDES`: an explicitly documented successor replaces a product.
- `DERIVED_FROM`: documented technical derivation or design lineage.
- `PART_OF`: core/die/component is part of a larger package or SoC.
- `ALTERNATIVE_TO`: possible substitute; must not imply drop-in compatibility.

Avoid unsupported labels such as "clone", "compatible", "successor", "same architecture" or "based on". State whether compatibility is binary/API/ISA/source-level, pin-level, electrical, timing, peripheral, toolchain or firmware compatibility.

## 5. Historical record template

For each device:
1. Manufacturer and legal product identity.
2. Exact model and ordering suffix.
3. Announced, sampled and commercial dates with source for each.
4. Architecture and implementation lineage.
5. Process/fabrication claims only when published.
6. Package, pinout and voltage variants.
7. Clock and timing limits with conditions.
8. Original documentation revision and archived copy provenance.
9. Known derivatives, compatible implementations and disputed claims.
10. Current lifecycle state and successor evidence.

## 6. Research priority

Prioritize representative, historically influential devices with surviving primary documents and strong educational value. Expand by architecture lineage and family variants only after the parent record is stable.
