# 14 — Device-family coverage matrix and completion model

## 1. Coverage dimensions

The atlas is not complete merely because every family has a heading. Measure coverage across:
- family and subfamily;
- historical era and architecture lineage;
- manufacturer and second source;
- exact part number and orderable suffix;
- package and silicon revision;
- application sector;
- primary documentation;
- evidence depth and independent review;
- test/measurement coverage;
- lifecycle and obsolescence;
- compatibility and substitution knowledge.

## 2. Family coverage matrix

| Family | Subfamilies to cover | Minimum technical record |
|---|---|---|
| Discrete semiconductors | Diodes, BJT, JFET, MOSFET, IGBT, thyristor, opto | device polarity/type, ratings, package, curves |
| Logic | TTL, CMOS, ECL, buffers, gates, counters, registers | logic family, thresholds, drive, timing, pinout |
| Analog | Op-amp, comparator, reference, amplifier, filter | input/output, noise, offset, bandwidth, supply |
| Power | LDO, buck, boost, PMIC, charger, gate driver | topology, rails, limits, thermal, protection |
| Memory | ROM, SRAM, DRAM, Flash, EEPROM, MRAM | density, organization, interface, timing, endurance |
| MPU | 4/8/16/32/64-bit historical and current | ISA, bus, memory, timing, package |
| MCU | 4/8/16/32-bit, wireless, safety, automotive | core, memory, peripherals, pin mux, debug |
| SoC | Application, embedded, mobile, server | block topology, memory, IO, power, security |
| DSP | Fixed/floating point, audio, control, comms | MAC/vector, memory, instruction model |
| GPU | Integrated/discrete, graphics/compute | architecture, memory, interfaces, software |
| NPU/accelerator | Matrix, vision, crypto, media, network | precision, throughput, memory, compiler/runtime |
| Chipset | Legacy PC, platform controller, embedded | platform topology, buses, integration |
| Interface | USB, PCIe, Ethernet, CAN, serial, RF | protocol role, PHY/MAC/controller distinction |
| Programmable logic | PAL, PLA, GAL, CPLD, FPGA | fabric, resources, configuration, tools |
| Security | TPM, secure element, crypto, authentication | trust boundary, interfaces, lifecycle, certification |
| Sensor IC | MEMS, image, temperature, pressure, inertial | sensing principle, range, noise, calibration |
| Display/touch | LCD/OLED timing, touch, bridge, driver | panel interface, timing, resolution, power |
| RF/wireless | RF front end, transceiver, baseband, connectivity | bands, modulation, sensitivity, power, matching |
| Clock/timing | Crystal oscillator, PLL, clock generator, buffer | frequency, jitter, phase noise, stability |
| Automotive/industrial | Safety MCU, power, isolation, motor control | qualification, temperature, safety evidence |

## 3. Maturity ladder per family

- L0 — family named and scope defined.
- L1 — taxonomy and terminology reviewed.
- L2 — primary source set indexed.
- L3 — representative canonical records created.
- L4 — variants, package and lifecycle dimensions mapped.
- L5 — relationships and lineage verified.
- L6 — test/measurement procedures reviewed.
- L7 — coverage gap analysis and independent review complete.

A family may be L3 in one dimension and L1 in another. Publish a vector/matrix, not a single misleading percentage.

## 4. Completion metrics

Report:
- number of canonical records by family and maturity;
- percentage with manufacturer primary sources;
- percentage with exact orderable part numbers;
- percentage with datasheet revision and page references;
- number of unresolved identities and contradictory claims;
- family/era/manufacturer coverage;
- missing package, lifecycle and errata data;
- number of independently reviewed records;
- validation/test evidence status.

Do not count aliases, duplicate variants or family headings as separate verified component records.

## 5. Prioritization

Prioritize by reuse value, repair demand, historical significance, safety relevance, source availability and learning value. A high-impact device family with excellent primary documents is a better initial target than an enormous low-evidence catalog.
