# 15 — Representative device records and source-backed seed catalog

**Catalog revision:** 0.1.0  
**Review date:** 2026-12-02  
**Status:** RESEARCHED seed set; no laboratory identification has been performed.

## 1. Purpose

This is a deliberately small, evidence-backed seed catalog demonstrating how EKTA's canonical concept records represent real semiconductor devices. It is not a complete semiconductor database and does not imply that one representative device stands for every variant in its family.

## 2. Canonical seed records

| EKTA ID | Device | Class | Record |
|---|---|---|---|
| EKTA-CON-000018 | Intel 4004 | Historical 4-bit MPU | [Intel 4004](../../encyclopedia/concepts/EKTA-CON-000018-intel-4004.md) |
| EKTA-CON-000019 | Zilog Z80 CPU | 8-bit MPU family | [Zilog Z80](../../encyclopedia/concepts/EKTA-CON-000019-zilog-z80.md) |
| EKTA-CON-000020 | W65C02S | 8-bit CMOS MPU | [W65C02S](../../encyclopedia/concepts/EKTA-CON-000020-w65c02s.md) |
| EKTA-CON-000021 | Microchip ATmega328P | 8-bit AVR MCU | [ATmega328P](../../encyclopedia/concepts/EKTA-CON-000021-atmega328p.md) |
| EKTA-CON-000022 | STM32F103 medium-density | 32-bit Arm MCU family | [STM32F103](../../encyclopedia/concepts/EKTA-CON-000022-stm32f103-medium-density.md) |
| EKTA-CON-000023 | Raspberry Pi RP2040 | Dual-core MCU | [RP2040](../../encyclopedia/concepts/EKTA-CON-000023-raspberry-pi-rp2040.md) |
| EKTA-CON-000024 | Espressif ESP32-D0WD-V3 | Wireless SoC | [ESP32-D0WD-V3](../../encyclopedia/concepts/EKTA-CON-000024-esp32-d0wd-v3.md) |
| EKTA-CON-000025 | Microchip 24LC256 | Serial EEPROM | [24LC256](../../encyclopedia/concepts/EKTA-CON-000025-microchip-24lc256.md) |
| EKTA-CON-000026 | TI SN74HC595 | Digital logic / shift register | [SN74HC595](../../encyclopedia/concepts/EKTA-CON-000026-ti-sn74hc595.md) |
| EKTA-CON-000027 | TI LM358 | Analog IC / dual op-amp | [LM358](../../encyclopedia/concepts/EKTA-CON-000027-ti-lm358.md) |

## 3. Historical anchors without canonical device records yet

These entries remain research targets until exact device identity, primary-source documentation and a complete concept record are established:

| Family / device | Current evidence path | Next action |
|---|---|---|
| Intel 8080 | [Computing History archive record](https://www.computinghistory.org.uk/det/51218/Intel-8080-Microcomputer-System-Manual/) | Find and cross-check original Intel data sheet and system manual |
| Intel MCS-51 / 8051 | [Bitsavers Intel 8051 archive](https://bitsavers.trailing-edge.com/components/intel/8051/) | Establish original Intel manual revision, exact 8051 part code and variant boundaries |
| Intel 8085 | Intel historical product literature and archived data books | Locate original data sheet and electrical specification |
| MOS 6502 | WDC 65xx documentation and historical manufacturer sources | Separate original NMOS 6502 from CMOS derivatives |
| Motorola 6800 / 68000 | Motorola/Freescale/NXP archives and museum records | Resolve product lineage, suffixes and package variants |
| Intel 4004 companion MCS-4 devices | Intel historical archive and original MCS-4 data books | Add separate records for 4001/4002/4003 with evidence |
| Early TTL/CMOS logic | Manufacturer data books and JEDEC records | Build family-level and exact-part records separately |

## 4. Source-specific cautions

### Intel 4004
Intel's historical record supports the 1971 introduction and Busicom development context. Smithsonian's object record describes the museum specimen, including its marking, 16-pin ceramic DIP package and release date. These facts identify the historical specimen; they do not prove every 4004 package or marking variant.

### Zilog Z80
The Zilog CPU User Manual is the primary architectural reference. Historical family data books hosted by archives can help resolve order codes and older electrical variants, but exact scans should be checked for page completeness and revision.

### W65C02S
Use the WDC datasheet for the exact CMOS part. Do not equate it with every NMOS 6502 or other second-source 65xx part.

### ATmega328P
Microchip currently labels the ATmega328P Not Recommended for New Designs (NRND). The record must preserve this lifecycle label and date; it is not equivalent to EOL or unavailable.

### STM32F103
The ST documentation portal lists multiple datasheet density lines and RM0008. Family-level information must not be assigned to every exact package/order code.

### RP2040
The chip is distinct from the Raspberry Pi Pico board. The board contains additional circuitry and storage; do not attribute every board component to the RP2040 die.

### ESP32-D0WD-V3
The bare SoC is distinct from WROOM modules. Espressif's series datasheet distinguishes chip revisions, package and in-package memory variants. The exact silicon suffix matters.

### 24LC256
The 24AA256, 24LC256 and 24FC256 share a datasheet family but have different supply/clock specifications. Never merge those variants into one electrical specification.

### SN74HC595
The TI datasheet defines the shift and storage registers, output enable and serial cascade path. A logic register is not a load driver; check output-current limits before connecting LEDs or other loads.

### LM358
The original LM358 and LM358B/BA variants have different published specifications. Do not transfer the newer variant's bandwidth, offset or supply claims to the original.

## 5. Next seed expansion targets

Recommended next canonical records:
- Intel 8080 and 8085; 8051 original and selected derivatives.
- MOS 6502 historical device and W65C816S.
- PIC16F84A and representative PIC18.
- AVR tiny/mega family variants.
- 74LS00, CD4011, 74HC14, 74HC165, 74HC595.
- NE555, LM393, LM358 variants, TL072, LM324.
- 7805, LM317, AMS1117, common buck/boost controllers.
- 24C02/24LC256, 28C256 EEPROM, 27C256 EPROM, 29F/39F NOR, W25Q NOR Flash, SRAM and DRAM examples.
- FPGA/CPLD examples with exact package and speed grade.
- Legacy PC chipsets and contemporary platform controller examples.

## 6. Catalog acceptance

A device record may be added when:
- exact identity and variant boundary are explicit;
- primary source(s) are linked;
- claims include source revision and scope;
- package and pinout are not inferred from a family name;
- electrical claims retain conditions;
- lifecycle and errata are reviewed;
- canonical ID is unique;
- taxonomy and required concept headings validate.

Records remain RESEARCHED until a defined independent review establishes each claim's verification scope.
