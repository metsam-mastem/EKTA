# 01 — Scope and taxonomy

## 1. Scope

The atlas covers semiconductor devices and integrated circuits at four levels:

- **Device physics and fabrication:** semiconductor materials, junctions, transistors, fabrication generations, packaging and reliability.
- **Functional device families:** logic, analog, power, memory, processors, controllers, interfaces, programmable devices and mixed-signal systems.
- **Architecture and implementation:** ISA, microarchitecture, buses, memory hierarchy, peripherals, clocking, power domains, security and debug.
- **Identification and lifecycle:** marking interpretation, datasheet discovery, board-level tracing, testing, sourcing, obsolescence, repair, reuse and substitution.

The historical scope is open-ended: early semiconductor devices, discrete transistors and diodes, early integrated circuits, SSI/MSI/LSI/VLSI eras, classic 4/8/16/32-bit systems, contemporary multicore and heterogeneous compute, chiplets and advanced packages. Historical boundaries are approximate and must be tied to specific evidence, not used as rigid dating rules.

## 2. Classification axes

Every record retains EKTA's existing independent axes:

| EKTA axis | Allowed approach |
|---|---|
| Territory | Derive through existing 26-territory registry; principally electronics-semiconductors, computer-architecture-processors, chip-design, pcb-electronic-systems, firmware-embedded-systems |
| Domain | Existing IDs only: semiconductor-ic, computer-engineering, electrical-electronic, embedded-firmware, operating-systems-platforms, testing-verification-validation-quality |
| Layer | Existing IDs only: physical-implementation, hardware-architecture, firmware-control; add others only when justified |
| Knowledge type | Existing controlled values: component, concept, architecture, specification, standard, technique, method, test, evidence, implementation, research |

## 3. Device family hierarchy

### A. Semiconductor primitives and discrete devices
- PN junction and Zener diodes, Schottky and fast-recovery diodes, LEDs, photodiodes, varactors, TVS and rectifiers.
- BJTs (NPN/PNP), JFETs, MOSFETs (enhancement/depletion), IGBTs, thyristors, TRIACs, DIACs and power modules.
- Optocouplers, phototransistors, isolation devices and sensor dies.
- Discrete devices are included because they are often mistaken for ICs during board reverse-engineering.

### B. Digital logic and glue logic
- Standard logic families: RTL, DTL, TTL, ECL, I²L, CMOS and BiCMOS.
- SSI/MSI functions: gates, inverters, buffers, latches, flip-flops, counters, decoders, multiplexers, shift registers, comparators and bus transceivers.
- Logic families and voltage variants: 4000 series, 74xx families (74, 74LS, 74ALS, 74HC, 74HCT, 74AC, 74ACT, 74LVC and related),  CD4000, 54/74 military/industrial variants.
- Programmable logic: PAL, PLA, GAL, PROM-based logic, CPLD and FPGA. Distinguish fixed-function ICs from field-programmable devices.

### C. Analog, mixed-signal and signal-chain ICs
- Op-amps, comparators, instrumentation amplifiers, references, regulators, LDOs, DC/DC controllers, PMICs, supervisors and reset ICs.
- ADC, DAC, CODEC, PLL, clock generator, clock buffer, filters, sensor interface and data-acquisition ICs.
- Audio amplifiers, codecs, RF front ends, mixers, synthesizers, transceivers, modems and baseband devices.
- Battery chargers, fuel gauges, motor/gate drivers, LED drivers and power-management controllers.

### D. Memory and storage semiconductors
- ROM, PROM, EPROM, EEPROM, Flash (NOR/NAND), SRAM, DRAM, SDRAM, DDR generations, LPDDR, GDDR, HBM, MRAM, FRAM, ReRAM and cache memories.
- Memory controllers, buffers, PHYs and storage-interface controllers.
- Identify memory technology, organization, density, bus width, timing grade, voltage, package and speed bin separately.

### E. Processor and computation devices
- **Microprocessor (MPU):** CPU-centric device typically requiring external memory and/or substantial external support, although integration varies by generation.
- **Microcontroller (MCU):** processor core plus integrated memory and peripherals intended for embedded control; integration varies.
- **SoC:** system-level integration of CPU cores and multiple subsystems; may include GPU, DSP, NPU, memory controllers, I/O, security and accelerators.
- **CPU cores and IP:** distinguish licensable IP/core from a manufactured physical chip.
- **DSP:** processor architecture optimized for signal-processing workloads; can be standalone or embedded in an SoC/MCU.
- **GPU:** graphics/parallel-compute processor, discrete or integrated.
- **NPU/AI accelerator:** dedicated or semi-programmable matrix/vector inference/training accelerator.
- **Vector, network, packet, crypto, media, image and baseband processors.**
- **FPGA/CPLD/programmable SoC:** programmable fabric is not a general-purpose microcontroller by default.
- **RISC, CISC, VLIW, SIMD, vector, dataflow and domain-specific architectures** are architectural descriptors, not chip categories at the same taxonomy level.

### F. Chipsets and platform controllers
- Northbridge/southbridge and legacy PC chipsets.
- Memory-controller hubs, I/O controller hubs, platform controller hubs.
- Bus/bridge controllers: PCI/PCIe, AGP, PCI-X, ISA, LPC, SMBus, I²C, SPI, USB, SATA, SAS, Ethernet, CAN, LIN and legacy peripheral buses.
- Embedded chipset families, industrial control companion ICs, application-specific support controllers.
- Modern platforms may integrate former chipset functions into CPU/SoC packages. Record function and topology rather than assuming a separate chip.

### G. Interface, connectivity and communication ICs
- UART, USART, USB, Ethernet PHY/MAC, CAN/LIN, RS-232/422/485, PCIe retimers/redrivers, HDMI/DisplayPort, MIPI, I²C/SPI bridges.
- Cellular, GNSS, Wi-Fi, Bluetooth, NFC, RF transceivers, optical interfaces and line drivers.
- Identify protocol controller, PHY, transceiver, bridge and switch as separate functional roles.

### H. Security, supervision and support ICs
- Secure elements, TPMs, HSM controllers, cryptographic accelerators, authentication ICs, key storage, anti-tamper devices.
- RTCs, watchdogs, reset supervisors, voltage monitors, temperature sensors, fan controllers, GPIO expanders and level shifters.
- Smart-card, SIM/UICC and embedded security controllers.

### I. ASICs and application-specific devices
- ASIC, ASSP, custom logic, gate arrays, standard-cell SoCs, sensor ASICs, display/touch controllers, motor-control ICs, printer/telephony controllers and proprietary companion chips.
- ASIC is a design/market category; its implementation may contain CPU, memory, analog and digital blocks.

## 4. Processor-specific classification

Record these dimensions independently:

- ISA: x86/IA-32, x86-64, Arm A/R/M profiles and generations, AArch64, RISC-V, Power ISA, MIPS, SPARC, 68k, Z80, 6502, 8051, AVR, PIC, Xtensa, ARC, proprietary and unknown.
- Word/data width: architectural register width, address width, external bus width and datapath width must not be conflated.
- Core organization: single/multi-core, symmetric/asymmetric, heterogeneous, cluster and chiplet.
- Execution: in-order/out-of-order, scalar/superscalar, pipeline, SIMD/vector, VLIW, DSP extensions and accelerator coupling.
- Memory: Harvard/von Neumann/modifications, cache hierarchy, MMU/MPU, TLB, ECC, external/internal memory and coherency.
- Privilege/security: privilege levels, TrustZone-like isolation, secure boot, debug authentication, TPM/secure element relationships.
- Integration: discrete CPU, MCU, SoC, SiP, multi-chip module, chiplet package or system-in-package.
- Performance and power: frequency range, TDP or power envelope, voltage, thermal limits, performance-per-watt; always source and condition these values.

## 5. Historical and contemporary coverage

The atlas must not equate “oldest to newest” with a simplistic linear list of chip brands. Organize by technology generation, architecture lineage, functional family and evidence availability.

Historical examples for research coverage (not an exhaustive catalog): early germanium/silicon transistors; early planar ICs; Apollo-era and early commercial IC families; TTL/CMOS logic; Intel 4004/8008/8080/8085/8086 lineages; Zilog Z80; MOS 6502; Motorola 6800/68000; RCA 1802; 8051; PIC; AVR; classic DSPs; early PC chipset generations; ARM microcontrollers and application processors; x86-64; RISC-V; contemporary multicore SoCs, GPUs, NPUs and chiplet-based processors. Each named part requires its own verified source record before being treated as an established atlas entry.

## 6. Out of scope unless explicitly added

- A promise to catalog every semiconductor part number ever manufactured.
- Unverified die-revision decoding or reverse engineering of proprietary mask data.
- Electrical characterization beyond available safe equipment and competence.
- Reproduction of copyrighted datasheets or standards text.
- Treating a package marking database as definitive without manufacturer confirmation.
