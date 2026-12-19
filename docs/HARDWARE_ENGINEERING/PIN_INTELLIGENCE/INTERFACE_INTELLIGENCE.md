# EKTA Interface Intelligence — EPF Extension Roadmap

**Status:** PROPOSED. This document distinguishes connector, electrical interface, protocol, controller and test equipment.

## 1. Five different things
1. Connector/mechanical form: shape, contacts, keying, orientation and cable.
2. Electrical signaling: voltage, current, impedance, differential/single-ended signaling, timing and protection.
3. Protocol: framing, addressing, transactions, enumeration, roles and error handling.
4. Controller/PHY: silicon that implements the electrical and protocol layers.
5. Test/analysis equipment: analyzer, scope, fixture, probes and compliance software.

A connector does not itself implement a protocol. A GPIO pin cannot become an arbitrary high-speed PHY through software.

## 2. Initial EPF interface scope
| Interface | Initial role | Required hardware |
|---|---|---|
| USB CDC | Host link to RP2040 | Bare RP2040 USB device support, QFN-56 core circuit |
| UART | RP2040 ↔ AVR | Compatible 3.3 V logic |
| I2C | Future sensor/module bus | Pull-ups and voltage-domain review |
| SPI | Future peripheral bus | Clock/data routing and target selection |
| GPIO/ADC/PWM | Known low-voltage fixture | Series limits and bounded loads |

## 3. USB family
RP2040 USB peripheral is USB 1.1 Full-Speed/Low-Speed class capability, not USB 3.x SuperSpeed. The EPF-01A host link is therefore USB CDC at Full-Speed, not USB 3.

USB 2.0 data signaling, USB 3.x SuperSpeed lanes, Type-C connector behavior and USB Power Delivery are separate concerns. EPF records each separately.

## 4. USB Type-C module
A future Type-C module should treat these groups independently:
- CC1/CC2: attachment/orientation and role/current advertisement; controlled by a suitable Type-C port controller or correctly implemented CC circuitry.
- D+/D−: USB 2.0 data path.
- SuperSpeed TX/RX pairs: high-speed data path requiring suitable PHY/controller and controlled-impedance layout.
- VBUS/GND: power path with protection, measurement and power-role constraints.
- SBU: alternate-mode/sideband path where applicable.

A Type-C receptacle alone does not provide CC policy, USB PD negotiation, over-current protection or safe power switching. The EPF module must use a dedicated, documented controller and a reviewed power-path design.

## 5. USB Power Delivery
USB PD negotiation is not implemented by the RP2040 GPIO firmware. A future module needs a compliant PD controller, appropriate firmware/configuration, power-path switches, current/voltage sensing, protection, thermal design and test procedure. Never use an experimental EPF fixture to negotiate or source high-power PD until the module has independent electrical review.

## 6. USB 3.x / SuperSpeed
A future USB 3.x module needs:
- SuperSpeed-capable host/device controller and PHY;
- suitable connector and high-quality cable/fixture;
- controlled-impedance differential routing and stack-up;
- low-loss materials and appropriate via/return-path design;
- ESD protection selected for high-speed signal integrity;
- reference clock and power integrity;
- high-bandwidth analyzer or compliance-capable equipment.

RP2040 GPIO, ADC, PIO or 74HC logic cannot replace a SuperSpeed PHY. EPF can orchestrate a separate analyzer or module and store test results, but the EPF-01A itself cannot electrically decode USB 3.x.

## 7. Wider protocol families
| Family | EPF strategy |
|---|---|
| UART / RS-232 | UART adapter; RS-232 transceiver and voltage inversion |
| RS-485 | Differential transceiver, termination/bias review and isolation as needed |
| I2C | Open-drain bus, pull-up and capacitance budget |
| SPI | Controller/target roles, mode, frequency and chip-select policy |
| CAN / CAN-FD | CAN controller and transceiver; bus segmentation and termination |
| Ethernet | MAC/PHY or external network controller; magnetics and layout rules |
| JTAG / SWD / ISP | Target-specific programmer/debug adapter; never assume universal pinout |
| PCIe | Dedicated PHY/controller and high-speed layout/test ecosystem; not GPIO |
| MIPI / LVDS | Dedicated PHY and controlled differential routing; specialized instruments |

## 8. EPCP's role
EPCP is the host-facing abstraction for device discovery, capability listing, test orchestration and evidence capture. It does not replace USB, CAN, Ethernet or other wire protocols. A protocol adapter maps bounded EPCP operations to a supported controller/analyzer.

## 9. Development sequence
USB CDC → UART → I2C/SPI → RS-485/CAN → Type-C CC inspection → USB PD controller integration → separate USB 3.x analyzer/PHY platform. Every stage has independent schematic, source, safety and test gates.
