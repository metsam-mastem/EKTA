# 16 — Extended component catalog: analog, logic, memory and legacy platforms

**Catalog revision:** 0.1.0  
**Review date:** 2026-12-02  
**Status:** RESEARCHED seed set; individual records remain subject to independent review.

## 1. New canonical records

| EKTA ID | Canonical record | Functional family |
|---|---|---|
| EKTA-CON-000028 | [Texas Instruments NE555](../../encyclopedia/concepts/EKTA-CON-000028-ti-ne555.md) | Timer IC |
| EKTA-CON-000029 | [Texas Instruments LM393](../../encyclopedia/concepts/EKTA-CON-000029-ti-lm393.md) | Dual comparator |
| EKTA-CON-000030 | [Texas Instruments SN74LS00](../../encyclopedia/concepts/EKTA-CON-000030-ti-sn74ls00.md) | TTL logic / NAND |
| EKTA-CON-000031 | [1N4148](../../encyclopedia/concepts/EKTA-CON-000031-nexperia-1n4148.md) | Discrete switching diode |
| EKTA-CON-000032 | [Winbond W25Q128JV](../../encyclopedia/concepts/EKTA-CON-000032-winbond-w25q128jv.md) | Serial NOR Flash |
| EKTA-CON-000033 | [Intel 440BX AGPset](../../encyclopedia/concepts/EKTA-CON-000033-intel-440bx-chipset.md) | Legacy PC chipset |
| EKTA-CON-000034 | [Intel 8080](../../encyclopedia/concepts/EKTA-CON-000034-intel-8080.md) | Historical 8-bit MPU |
| EKTA-CON-000035 | [Intel MCS-51](../../encyclopedia/concepts/EKTA-CON-000035-intel-mcs51-family.md) | Historical 8-bit MCU architecture |

## 2. Important identification lessons

### NE555
"555" identifies a broad timer family, not a single guaranteed electrical specification. Manufacturer, suffix, temperature grade, output drive, package and datasheet revision must be captured.

### LM393
The open-collector output requires a suitable pull-up. A comparator is not an op-amp and should not be substituted as one without circuit analysis. LM393 and LM393B have different published limits.

### SN74LS00
The LS TTL family is electrically distinct from HC CMOS. Logic-function and pinout similarity do not establish VIH/VIL, drive, current or timing compatibility.

### 1N4148
This is a discrete diode, not an IC. It is included because board-level component identification must classify all semiconductor devices, not just packages containing multiple circuits. Manufacturer supply-chain/production arrangements may change; verify traceability.

### W25Q128JV
A 128-Mbit serial NOR family has multiple orderable suffixes. Package, temperature, STR/DTR capability and qualification are suffix-specific. 128 Mbit is not 128 MByte.

### Intel 440BX
A chipset must be represented as a platform topology and set of controller functions, not as a generic CPU. The 440BX ecosystem includes host-bridge and companion I/O controller documentation and board-level reference designs.

### Intel 8080
The original 8080 requires external memory and support circuitry. The 8080 and 8085 are related but distinct devices; do not combine their pinouts or electrical requirements.

### MCS-51 / 8051
"8051-compatible" is an architectural claim whose scope varies by derivative. Vendor-specific memory, peripherals, instruction extensions, clocking, power and programming behavior must be captured independently.

## 3. Source and archive policy

- Manufacturer product pages and current datasheets take precedence for current electrical claims.
- Original manuals in Bitsavers or museum archives are archival evidence, not automatically authoritative for a current derivative.
- Record original publication date separately from archive upload date and current access date.
- When a manufacturer has transferred production or support to another licensed entity, capture that relationship and its effective date.
- Do not use search snippets as the only evidence for a critical pinout or rating.

## 4. Remaining major family gaps

The following families remain underrepresented and should be expanded with primary-source-backed records:
- Power semiconductors: MOSFETs, IGBTs, SCRs, TRIACs, gate drivers, buck/boost controllers, LDOs, PMICs and battery-management ICs.
- Memory: EPROM, parallel EEPROM, SRAM, SDRAM, DDR, NAND Flash, eMMC/UFS controllers and MRAM/FRAM.
- Interface: UART, RS-232/RS-485, CAN, USB, Ethernet MAC/PHY, PCIe bridges and level translators.
- RF/connectivity: Wi-Fi/Bluetooth, GNSS, cellular baseband, RF transceivers, PLLs and front-end modules.
- Sensors: accelerometers, gyroscopes, magnetometers, pressure, temperature, optical/image and touch controllers.
- Programmable logic: representative CPLD/FPGA parts and configuration-memory architectures.
- Historical platforms: 8085, 6800/68000, 6502 variants, 8086/8088, early PC chipsets and classic DSP families.
- Contemporary compute: Arm application SoCs, x86-64 server/mobile platforms, RISC-V MCUs/SoCs, GPUs and NPUs.

## 5. Next expansion rule

Each new record must be independently useful, uniquely identified, tied to exact source material and correctly scoped as device, family, architecture, package, module or platform. Do not inflate record counts by creating aliases as separate devices or treating a board as a chip.
