# 03 — Device family atlas

This document defines the family-level navigation vocabulary. It is not a part-number catalog. Individual devices, families and architectures require separate canonical records and source-backed claims.

## 1. Integrated-circuit scale and integration

| Classification | Typical meaning | Identification note |
|---|---|---|
| SSI | Small-scale integration | A few logic gates/functions; historical convention |
| MSI | Medium-scale integration | Counters, decoders, registers, multiplexers |
| LSI | Large-scale integration | More complex logic/memory/processor functions |
| VLSI / ULSI | Very/ultra large-scale integration | Broad historical/industry descriptors; thresholds vary |
| SoC | System on Chip | Multiple system functions integrated on one die/package |
| SiP | System in Package | Multiple dies/components in one package; not necessarily one monolithic die |
| MCM | Multi-Chip Module | Multiple dies on a common substrate/module |
| Chiplet system | Disaggregated die architecture | Inter-die links, package topology and die provenance matter |

These are integration descriptors, not mutually exclusive device function categories.

## 2. Logic families and functional blocks

Capture logic family, supply range, input thresholds, output drive, propagation delay, temperature grade and package. Do not assume 74xx parts with similar function are pin/electrically interchangeable.

Functional groups: gates; buffers/inverters; latches/flip-flops; counters/timers; shift registers; multiplexers/demultiplexers; decoders/encoders; bus transceivers; level translators; logic translators; programmable logic.

## 3. Analog and mixed-signal groups

Record channel count, input/output range, bandwidth, noise, offset, slew rate, common-mode range, supply topology, precision, reference requirements and protection limits as applicable.

Groups: op-amps; comparators; instrumentation amplifiers; voltage/current references; ADCs; DACs; CODECs; PLLs; clock synthesizers; filters; sensor interfaces; power converters; regulators; PMICs; battery management; motor/gate drivers; audio/RF front ends.

## 4. Memory groups

Record technology, volatile/non-volatile property, organization, density, bus width, timing, voltage, endurance/retention where applicable, interface, package and ECC behavior.

Groups:
- ROM/PROM/EPROM/EEPROM.
- NOR/NAND Flash and managed NAND/eMMC/UFS controllers.
- SRAM and cache memory.
- DRAM, SDRAM, DDR/LPDDR/GDDR/HBM.
- Emerging/nonvolatile: MRAM, FRAM, ReRAM and other technologies only where primary documentation supports the classification.

## 5. Microprocessor (MPU) family

An MPU is a processor device, commonly CPU-centric, whose system implementation may require external memory, PMIC, clocking, reset, storage and I/O support. This is a useful functional distinction, not a universal package-level rule.

Capture:
- CPU architecture and ISA revision.
- Core count, core types and microarchitecture.
- Clock/frequency conditions and power envelope.
- Cache, MMU, privilege and exception model.
- Memory controller and supported memory technologies.
- External bus and high-speed I/O.
- Boot ROM, secure boot and debug capabilities.
- Package, process information only if officially disclosed, and product lifecycle.

Historical families may include 4-bit, 8-bit, 16-bit and 32-bit microprocessors; modern application processors include multi-core heterogeneous systems. Word width alone does not determine overall capability.

## 6. Microcontroller (MCU) family

An MCU integrates a CPU core with memory and peripherals for embedded control. Integration differs substantially across families; some use external memory or companion devices.

Capture:
- Core/ISA/profile, core count and clock limits.
- Flash/ROM, SRAM, EEPROM/data flash and retention.
- GPIO count and electrical drive/limits.
- Timers, PWM, capture/compare, watchdog and RTC.
- ADC/DAC, comparators, analog front ends.
- UART/USART, SPI, I²C, CAN/LIN, USB, Ethernet and other interfaces.
- DMA, interrupt controller, boot ROM and memory protection.
- Debug/programming: JTAG, SWD, UPDI, ICSP, ISP, UART bootloader or vendor-specific.
- Package, pin mux, supply, temperature and security features.

MCU subfamilies include 4/8/16/32-bit, ultra-low-power, real-time, automotive, safety, wireless, secure, motor-control and application-specific controllers.

## 7. SoC and heterogeneous compute

A SoC may combine CPU clusters, GPU, DSP, NPU, ISP, video codec, memory controller, security engine, connectivity, display, audio, peripheral and power domains. Document the topology and integration boundary. A marketing name does not establish exact die composition or enabled features.

## 8. DSP, GPU, NPU and accelerators

| Type | Primary role | Important distinction |
|---|---|---|
| DSP | Deterministic/high-throughput signal processing | DSP capability may also be an ISA extension or integrated core |
| GPU | Parallel graphics and compute | Integrated GPU can be part of an SoC |
| NPU/AI accelerator | Matrix/vector ML workloads | Performance depends on precision, sparsity, memory and software stack |
| Crypto accelerator | Cryptographic primitives | Not necessarily a secure element or key vault |
| ISP | Image signal processing | Often integrated into application SoCs |
| Network/packet processor | Packet classification, forwarding and network workloads | May be programmable or fixed-function |

## 9. Chipset and controller family

A chipset is a coordinated set of support controllers or a single integrated platform controller, depending on generation and architecture. Identify the exact function and system topology.

Families: memory controller; I/O hub; platform controller hub; PCIe root complex/switch/bridge; USB host/controller; SATA/SAS; Ethernet MAC/PHY; audio codec/controller; storage controller; display bridge; legacy bus controller; embedded companion controller.

Northbridge/southbridge are historical platform roles, not universal modern components. A memory controller may be integrated into the CPU/SoC; do not expect a separate northbridge.

## 10. Programmable logic and reconfigurable compute

PAL/PLA/GAL, CPLD and FPGA devices must be distinguished from MCU/MPU. Record logic resources, LUT/FF counts, block RAM, DSP slices, transceivers, configuration memory, boot/configuration interface, supported toolchain, speed grade and package. A soft CPU implemented in FPGA fabric is not the same as a hard CPU core.

## 11. Semiconductor packaging and marking

Package families include through-hole DIP, SIP, TO, QFP, TQFP, LQFP, QFN, DFN, SOIC, SOP, PLCC, PGA, BGA, CSP, WLCSP, LGA, wafer-level and multi-die packages. Package name alone is not unique: dimensions, pitch, body thickness, lead form, thermal pad and pin-1 marking are required.

Top markings may encode order code, abbreviated code, manufacturer, lot, date, assembly site, revision or customer code. Marking systems vary by manufacturer and time. Use manufacturer marking documentation where available.

## 12. Lifecycle and provenance

Record active, NRND, obsolete, last-time-buy, discontinued or unknown lifecycle state only from dated manufacturer evidence. Keep historical and replacement status distinct. A “drop-in replacement” claim requires pinout, electrical, timing, firmware, package, thermal, qualification and supply-chain comparison.
