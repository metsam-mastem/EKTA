# EPF-Interface A — Dual Controller and Protected Fixture

**Status:** engineering definition; production schematic/PCB NOT RELEASED.

## Role split
- RP2040 Core: primary USB device, EPCP, GPIO/ADC/PWM, UART bridge, watchdog and command policy.
- ATmega8A module: auxiliary low-speed fixture control, local status and bounded I/O tasks.
- Independent hardware: current limit, default-off output enable, fault line, connector segregation and input clamps. Neither MCU is safety-rated.

## J3 proposed 2x10 inter-board connector
1 GND; 2 +3V3_AUX current-limited; 3 GP4/UART1_TX to AVR RXD; 4 GP5/UART1_RX from AVR TXD; 5 GP6/I2C_SDA; 6 GP7/I2C_SCL; 7 GP10/SPI1_SCK; 8 GP11/SPI1_TX; 9 GP12/SPI1_RX; 10 GP13/SPI1_CS; 11 FIXTURE_ENABLE_N default disabled; 12 FAULT_N; 13 GP26/ADC0 protected analog; 14 GP27/ADC1 protected analog; 15 GP14 digital; 16 GP15 PWM bounded output; 17 GP16; 18 GP17; 19 SWDIO; 20 SWCLK.

Use keyed housing, pin-1 marker and printed signal/voltage labels. Do not expose this connector as a generic unknown-board port.

## AVR module
ATmega8A at 3.3 V using its nominal 1 MHz internal RC default for the first UART bring-up; this matches the current AVR source build setting F_CPU=1000000. Confirm the actual fuse/clock state before programming or changing F_CPU. Add local 100 nF decoupling, RESET 10 kOhm pull-up, ISP header and UART header. Check exact datasheet/package. Direct UART is allowed only when both sides use compatible 3.3 V logic.

## Fixture banks
A: known 3.3 V digital input with series resistance and clamps.
B: analog inputs with calculated attenuator, series impedance and clamps.
C: bounded digital/PWM outputs with independent hardware output-enable and current limit.
D: optional analog/digital switch matrix, disabled by default.
E: measurement points for DMM/logic analyzer.
Unknown target terminals remain physically separate and labelled QUARANTINE.

## Recycled-first
Reuse passive components, switches, headers, enclosures and verified AVR modules. Use known-good traceable RP2040, flash, crystal, LDO and ESD parts for Core. Do not infer ratings of salvaged TVS, MOSFET, regulator, optocoupler or logic IC without exact identification and verification.

Rev A excludes mains, high voltage, automotive/industrial buses, unknown batteries, USB-PD and USB 3.x.
