# EPF-01 System Architecture

**Status:** PROPOSED · **Revision:** 0.1.0

## Logical topology
~~~text
HOST COMPUTER: Desktop / Browser / CLI
             |
       EPF Host Service
       API + Device Registry
             |
       USB CDC (RP2040 USB FS)
             |
       RP2040 QFN-56 MAIN MCU
       command broker / pin allowlist / GPIO / ADC / PWM
             |
       UART 3.3 V
             |
       AVR AUX MCU
             |
       bounded low-voltage fixture
             |
       protected test points
             |
       KNOWN LOW-VOLTAGE TARGET
~~~

This is a logical architecture, not a released schematic or PCB.

## Controller responsibilities
**RP2040:** USB device link, EPCP parser, pin allowlist/state machine, GPIO/ADC/PWM, UART bridge, watchdog and health reporting.

**AVR:** independent low-speed GPIO/timing tasks, auxiliary fixture control, UART status endpoint and safe reset state. AVR is not a safety-rated controller. Current limiting, isolation and output-disable remain independent hardware functions.

## Pin lifecycle
UNKNOWN → DOCUMENTED → PASSIVE_OBSERVED → VERIFIED → CONFIGURED → ACTIVE/MONITORED.
Any state can become FAULT or QUARANTINED. Only reviewed evidence can promote a pin to VERIFIED. AI hypotheses never establish electrical ratings.

## Identity
A pin is scoped as device / board / connector / pin. Its record separates physical identity, electrical domain/limits, capabilities, protocol associations, runtime mode, evidence and allowed operations. See PIN_PROFILE.schema.json.

## Hardware modules
| Module | Responsibility | First revision |
|---|---|---|
| H01 | RP2040 + AVR controllers | Bare RP2040 custom Core PCB |
| H02 | Replaceable labeled pin bank | Breadboard/perfboard |
| H03 | Input protection | Known 3.3 V fixture only |
| H04 | Signal acquisition | Internal ADC first |
| H05 | Signal generation | GPIO/PWM with bounded loads |
| H06 | Routing | Deferred mux/switch module |
| H07 | Protocol | UART first |
| H08 | Measurement | Manual DMM/logic analyzer |
| H09 | Power | Protected low-voltage rails |
| H10 | Host bridge | USB Full-Speed |

## Reconfiguration levels
1. Logical: change firmware mode of an already-known safe MCU pin.
2. Peripheral: assign a supported peripheral to an MCU pin.
3. Physical: switch external paths using a correctly rated analog/digital switch.

Software cannot create a missing electrical capability. PWM is not a true DAC; GPIO is not a USB SuperSpeed PHY; a mux is not an isolation barrier unless its datasheet and circuit support that use.

## Host architecture
USB CDC serial; EPCP JSON-lines bring-up; Python/FastAPI/pySerial host service; SQLite and JSON profiles; local browser UI; desktop wrapper may reuse the same frontend. No cloud dependency is required.

## Extension strategy
UART, I2C, SPI, CAN, RS-485 and Ethernet adapters; target-specific ISP/SWD/JTAG; USB-C CC/PD controller module; USB 3.x controller/PHY and high-speed test equipment; FPGA/PIO signal engine; evidence-grounded agents with human approval.
