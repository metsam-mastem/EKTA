# 05 — Research sources and reference strategy

**Review date:** 2026-12-02  
**Status:** RESEARCHED starting index; each source's current revision and license must be checked before use.

## 1. Architecture and processor specifications

| Source | Primary use |
|---|---|
| [RISC-V Specifications](https://docs.riscv.org/) | Normative ISA and privileged architecture specifications |
| [Arm Architecture and CPU](https://www.arm.com/architecture/cpu) | Architecture overview and profile distinctions; use the relevant Arm Architecture Reference Manual and core TRM for implementation detail |
| [Arm Learn the Architecture](https://developer.arm.com/Architectures/Learn-the-Architecture) | Documentation navigation, architecture fundamentals and developer learning |
| [Intel Software Developer Manuals](https://www.intel.com/content/www/us/en/developer/articles/technical/intel-sdm.html) | IA-32/Intel 64 architecture, instruction set, system programming and model-specific registers |
| [AMD Documentation Hub](https://www.amd.com/en/developer.html) | AMD architecture manuals and processor documentation |
| [OpenPOWER Foundation](https://openpower.foundation/) | Power ISA and ecosystem specifications |
| [MIPS documentation and archive](https://www.mips.com/) | MIPS architecture lineage; verify availability and version per document |

Architecture manuals specify programmer-visible behavior; processor/core technical reference manuals describe implementation-specific behavior. Do not treat ISA documentation as a complete physical design description.

## 2. MCU, MPU and embedded platforms

| Source | Primary use |
|---|---|
| [Microchip Product Documentation](https://www.microchip.com/en-us/products) | PIC, AVR, SAM, dsPIC, memory and interface product documents |
| [STMicroelectronics STM32 documentation](https://www.st.com/en/microcontrollers-microprocessors.html) | STM32 datasheets, reference manuals, errata and application notes |
| [NXP Semiconductors](https://www.nxp.com/) | i.MX application processors, LPC/MCX MCUs, automotive and connectivity |
| [Texas Instruments](https://www.ti.com/) | MSP430, C2000, Sitara, DSP, analog and power IC documentation |
| [Renesas Electronics](https://www.renesas.com/) | RA/RX/RL78/RH850, RZ and legacy MCU/MPU families |
| [Infineon Technologies](https://www.infineon.com/) | AURIX, XMC, PSoC, power and security semiconductor families |
| [Silicon Labs](https://www.silabs.com/) | Wireless MCUs and embedded connectivity |
| [Espressif Documentation](https://docs.espressif.com/) | ESP32 family datasheets, technical reference manuals and SDK documentation |

For each product, capture the exact device suffix, package, datasheet revision, reference-manual revision, errata and lifecycle status.

## 3. Semiconductor and package standards

- [JEDEC](https://www.jedec.org/) — memory, semiconductor packaging, reliability and interface standards. Record exact standard number, revision, title and access rights; do not redistribute restricted standards text.
- [JEITA](https://www.jeita.or.jp/english/) — electronics industry standards and terminology where applicable.
- [IPC](https://www.ipc.org/) — PCB, assembly, workmanship and electronic packaging practices.
- [IEEE Standards](https://standards.ieee.org/) — interfaces, computing and electronic standards.
- [IEC](https://www.iec.ch/) — electrical/electronic safety, EMC, component and system standards.
- [ISO](https://www.iso.org/standards.html) — quality, environmental, reliability and lifecycle standards.

Standards must be referenced by exact designation and edition. A standards landing page is not evidence that a specific clause applies.

## 4. Historical and archival research

- [Computer History Museum](https://computerhistory.org/) — processor, IC and computing history collections.
- [Smithsonian National Museum of American History](https://americanhistory.si.edu/) — historical electronics and semiconductor artifacts.
- [IEEE Annals of the History of Computing](https://www.computer.org/csdl/magazine/an) — peer-reviewed computing history.
- [Bitsavers](http://bitsavers.org/) — historical manuals and technical literature archive; verify document provenance and rights.
- [Internet Archive](https://archive.org/) — historical datasheets and manuals; check scan completeness, edition and rights.
- Manufacturer historical product archives and original data books take precedence where available.

Historical sources may have OCR errors, missing pages or uncertain revisions. Cite the exact scan and page, and mark uncertain transcriptions.

## 5. Datasheet discovery and component catalogs

- [Octopart](https://octopart.com/) — cross-distributor part search and datasheet discovery.
- [DigiKey](https://www.digikey.com/) and [Mouser](https://www.mouser.com/) — manufacturer-attributed product and availability data.
- [LCSC](https://www.lcsc.com/) — catalog and datasheet discovery, especially for current production parts.
- Manufacturer product selectors and official parametric search remain authoritative for orderable variants.

Distributor listings help discover candidates; manufacturer documentation is required for final technical claims.

## 6. Research capture requirements

Every source record should include:
- canonical title and publisher/author;
- URL and access date;
- publication/update date if known;
- exact document revision, part number, architecture revision, standard edition or repository commit;
- source type and evidence tier;
- claims supported and limitations;
- license/copyright/reuse constraints;
- archive copy or hash only where legally and technically appropriate.

## 7. Open-source tools for investigation

- [sigrok / PulseView](https://sigrok.org/) — logic analyzer and test equipment ecosystem; verify supported hardware and electrical limits.
- [sigrok decoders](https://github.com/sigrokproject/sigrok-dumps) — protocol decode examples and captures.
- [flashrom](https://flashrom.org/) — supported flash-chip read/write operations; verify exact programmer and voltage support before use.
- [OpenOCD](https://openocd.org/) — debug adapter and target support; check target configuration and voltage compatibility.
- [Ghidra](https://ghidra-sre.org/) — firmware/binary analysis; architecture and processor module support must match target.
- [Renode](https://renode.io/) — embedded system simulation for supported platforms.
- [QEMU](https://www.qemu.org/) — processor/system emulation for supported targets; emulation is not electrical validation.
- [KiCad](https://www.kicad.org/) — schematic/PCB analysis and reconstruction.

Tool support is version- and hardware-dependent. A tool's ability to recognize a device does not prove full functional compatibility.

## 8. Source maintenance

Review source URLs and product status periodically. Manufacturer sites move, product families are renamed, and datasheets are superseded. Preserve historical revisions where legally permissible and link current revisions separately.
