# EPF-01A Wiring and Pin Map

**Controller update:** the final target is bare RP2040 QFN-56 on EPF-Core A, not a Pico module. The GPIO names remain the same; the board-specific physical pin numbering is defined in [BARE_CHIP_DESIGN.md](BARE_CHIP_DESIGN.md). The earlier Pico-header wording below applies only to a temporary dev-board bring-up fixture.

**Status:** PROPOSED — verify exact board revision before wiring. Known low-voltage fixture only.

## RP2040 / Pico-class fixture
| Function | Pico signal | Connection |
|---|---|---|
| LED output | GP2 | GP2 → 1 kΩ → LED anode; cathode → GND |
| Button input | GP3 | Button between GP3 and GND; internal pull-up |
| Analog test | GP26 / ADC0 | Pot wiper; outer ends to 3V3 and GND |
| PWM test | GP15 | Test point through series resistor / known load |
| UART TX | GP4 | AVR PD0/RXD |
| UART RX | GP5 | AVR PD1/TXD |

Do not connect an unknown external pin. GP26 is a 3.3 V-domain input; pot uses the same board's 3V3 and GND.

## ATmega8A DIP-28
| Signal | DIP-28 pin | Connection |
|---|---:|---|
| RESET | 1 | 10 kΩ pull-up to AVR VCC |
| PD0/RXD | 2 | RP2040 GP4 / UART TX |
| PD1/TXD | 3 | RP2040 GP5 / UART RX |
| VCC | 7 | Regulated 3.3 V for this fixture |
| GND | 8 | Common ground |
| AVCC | 20 | Same regulated 3.3 V rail |
| GND | 22 | Common ground |
| AREF | 21 | Follow datasheet guidance; do not blindly short to a rail |

Place 100 nF decoupling close to supply pins. Confirm exact package and datasheet before using pin numbers. Confirm clock source and fuse settings; a bare AVR may not use the intended clock.

## Voltage compatibility
Direct UART wiring is valid only when both controllers use compatible 3.3 V logic. If AVR VCC is 5 V, AVR TX can exceed RP2040 input limits; use an appropriate translator or calculated divider. Do not assume a divider works at every baud/load.

## Bring-up order
1. Inspect RP2040 board disconnected from all external fixtures.
2. Power RP2040 using a data cable; verify board's documented rail.
3. Flash firmware and confirm USB serial/LED.
4. Power AVR separately from a current-limited 3.3 V supply; verify VCC/AVCC/GND.
5. Program AVR with verified programmer settings; do not guess fuse values.
6. Test AVR UART independently using 3.3 V USB-UART.
7. Power down, connect crossed UART and common ground.
8. Power with current limit and observe exchange.
9. Add LED/button/pot fixture only after previous checks pass.

## Missing for a fabrication schematic
Exact RP2040 board/revision, regulator/power tree, arbitrary-target protection, mux/routing, Type-C CC/PD, footprints and PCB constraints remain unresolved. This file is not a full schematic.
