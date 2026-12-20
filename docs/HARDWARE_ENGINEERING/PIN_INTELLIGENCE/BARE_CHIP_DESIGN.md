# EPF-Core A — Bare RP2040 QFN-56 Design

**Status:** Engineering definition; NOT RELEASED FOR FABRICATION. Target is RP2040 QFN-56, 7 x 7 mm, 0.4 mm pitch. Core and fixture are separate boards.

## 1. Architecture
EPF-Core owns the RP2040, 3.3 V supply, local decoupling, internal 1.1 V regulator capacitors, QSPI flash, 12 MHz crystal, USB, BOOTSEL, RUN, SWD and GPIO connectors. EPF-Interface owns the AVR, protected fixture, analog conditioning, output enables, routing and replaceable protocol modules.

## 2. Functional schematic
USB-C receptacle (USB 2.0 device only):
- VBUS -> resettable fuse/current-limit -> 3.3 V LDO -> +3V3.
- D+ and D- -> low-capacitance ESD array -> series resistors -> RP2040 USB_DP/USB_DM.
- CC1 -> 5.1 kOhm -> GND; CC2 -> separate 5.1 kOhm -> GND.
- SBU and SuperSpeed pairs are NC. No PD negotiation and no USB 3.x.
- USB shield/ground strategy must be reviewed against enclosure and EMC needs.

RP2040 power:
- IOVDD pins 1, 10, 23, 33, 42, 49 -> +3V3.
- ADC_AVDD pin 43 -> quiet +3V3 with local decoupling.
- VREG_VIN pin 45 -> +3V3 with 1 uF close.
- VREG_VOUT pin 44 -> +1V1 rail with 1 uF close.
- VDD pins 22, 46, 50 -> +1V1 rail with local 100 nF decoupling.
- Exposed pad pin 57 -> GND plane.
- Follow current RP2040 datasheet and hardware guide for every power pin and capacitor placement.

QSPI flash:
- Pin 56 QSPI_SS -> flash /CS and BOOTSEL network.
- Pin 52 QSPI_SCLK -> flash CLK.
- Pin 53 QSPI_SD0 -> flash IO0.
- Pin 55 QSPI_SD1 -> flash IO1.
- Pin 54 QSPI_SD2 -> flash IO2.
- Pin 51 QSPI_SD3 -> flash IO3.
- Flash VCC -> +3V3; local 100 nF; route QSPI directly and short.
- Initial capacity target 128 Mbit / 16 MiB, exact flash suffix/package must be verified.

Clock:
- Pin 20 XIN and pin 21 XOUT -> 12 MHz crystal network.
- Candidate reference crystal ABM8-272-T3, 12 MHz, 30 ppm, ESR <=50 ohm, CL 10 pF.
- Reference network uses two 15 pF C0G capacitors and 1 kOhm series resistor; recalculate and confirm with selected crystal data sheet.

USB:
- Pin 47 USB_DP; pin 48 USB_DM.
- Route as matched USB 2.0 differential pair with continuous reference plane, no stubs, and impedance calculated from the actual stack-up.
- Reference design shows 27 ohm series resistors; verify component placement and whether they are required for the selected layout.

Other mandatory pins:
- Pin 26 RUN -> pull-up to +3V3 and reset button to GND.
- QSPI_SS BOOTSEL circuit -> documented pull-down path through series resistor/button.
- Pins 24 SWCLK and 25 SWD -> SWD header with GND and target voltage reference.
- Pin 19 TESTEN -> follow datasheet/reference design; do not expose as a general GPIO.

## 3. Package GPIO mapping
GPIO0..7 = pins 2..9; GPIO8..11 = pins 11..14; GPIO12..15 = pins 15..18; GPIO16..21 = pins 27..32; GPIO22..25 = pins 34..37; GPIO26..29 = pins 38..41 (ADC0..ADC3 on GPIO26..29). Cross-check every pin against the selected datasheet revision and KiCad symbol before layout.

## 4. Rev A pin assignment
GP2 status LED; GP3 button input; GP4/GP5 UART1 to AVR; GP6/GP7 I2C1 candidate; GP8/GP9 SPI1 candidate; GP10..14 expansion; GP15 PWM test; GP16..25 PIO/general expansion; GP26..29 analog inputs through protected front-end only.

No RP2040 GPIO is 5 V tolerant. Unknown signals must never connect directly to GPIO/ADC.

## 5. Power design
Use USB-C VBUS 5 V default sink only. Candidate LDO AP2112K-3.3; verify exact suffix, current, dropout, stability, thermal derating and capacitor requirements. Use current limiting, reverse-current/backfeed analysis, ESD and test points. Internal RP2040 regulator generates 1.1 V; do not externally drive that rail.

## 6. QFN and clock assembly
The QFN-56 pitch is 0.4 mm and exposed pad is ground. Prefer stencil/reflow or assembly service with inspection; hand soldering is not the recommended low-risk route. Keep crystal loop compact and away from fast/switching nets.

## 7. Mandatory test points
VBUS, +3V3, +1V1, GND, RUN, QSPI_SS/BOOTSEL, SWD, SWCLK, USB_DP, USB_DM, UART1_TX, UART1_RX.

## 8. Release gate
Exact MPNs; reviewed complete schematic/netlist; power/decoupling calculations; QSPI and crystal checks; USB-C CC/ESD/VBUS review; QFN footprint and pad review; ERC/DRC; USB impedance review; assembly and first-article test evidence. This document is a design input, not a released schematic.
