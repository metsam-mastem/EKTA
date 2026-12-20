# EKTA PIN INTELLIGENCE / EPF-01

**Project ID:** EKTA-HW-PIN-001  
**Status:** SOFTWARE FOUNDATION CI-PASS; HARDWARE DESIGN NOT RELEASED  
**Parent:** EKTA Hardware & Embedded Systems Engineering

## Purpose
A modular, evidence-led platform to discover, describe, safely test, monitor and reuse electrical pins, signals, interfaces and device capabilities. It is not a universal electrical autodetector. Unknown pins remain quarantined until documentary or measured evidence establishes a bounded test envelope.

## Target configuration
- Bare RP2040 QFN-56 Core PCB; ATmega8A auxiliary Interface PCB.
- Recycled-first fixture modules; known-good traceable core semiconductors and clock.
- Protected low-voltage test fixture.
- EPCP command protocol over USB CDC and restricted UART.
- Local host service with shared Desktop/Web UI target.
- Git-native profiles, test procedures and evidence.

USB-C connector use does not imply USB 3.x capability. The first prototype uses the USB Full-Speed capability of a bare RP2040 QFN-56 core. USB 3.x, USB-C Power Delivery and SuperSpeed analysis are separate modules requiring dedicated controllers/PHYs and suitable measurement equipment.

## EKTA integration
- Component identity and evidence: [EID](../../../encyclopedia/electronics/eid/README.md)
- Hardware lifecycle: [HES](../README.md)
- Device adapter safety: [UEIL](../../UNIVERSAL_ENGINEERING_LAB/DEVICE_INTEGRATION.md)
- Bus/interface metadata: [bus interface schema](../../../schemas/bus-interface.schema.json)

EPF references existing EID/component records. It must not create a parallel component identity taxonomy.

## Core operations
DISCOVER → IDENTIFY → PROFILE → VERIFY → CONFIGURE → MONITOR → REUSE.
ACTUATE is separate and permission-gated. Discovery defaults to read-only. Active tests require a documented voltage/current envelope, fixture configuration and operator approval.

## Bare-chip design
- [Bare RP2040 QFN-56 core design](BARE_CHIP_DESIGN.md)
- [Core BOM](CORE_BOM.csv)
- [Core connection/net schedule](CORE_NETLIST.csv)
- [Interface connector net schedule](INTERFACE_NETLIST.csv)
- [Core PCB layout specification](CORE_PCB_LAYOUT.md)
- [Dual-controller interface board](INTERFACE_BOARD_DESIGN.md)
- [Build and test gates](BUILD_AND_TEST_PLAN.md)
- [Mechanical and assembly plan](MECHANICAL_ASSEMBLY.md)
- [Revision A release checklist](REV_A_RELEASE_CHECKLIST.md)
- [Open-source research register](OPEN_SOURCE_RESEARCH.md)
- [Bare-chip C SDK firmware](firmware/rp2040_c/README.md)
- [CI evidence and remaining gates](CI_STATUS.md)

## Documents
- [Architecture](ARCHITECTURE.md)
- [PCB design strategy](PCB_DESIGN.md)
- [Interface intelligence and USB roadmap](INTERFACE_INTELLIGENCE.md)
- [Pin DNA model](PIN_DNA.md)
- [Value and use cases](VALUE_AND_USE_CASES.md)
- [Electrical safety](SAFETY.md)
- [BOM](BOM.md)
- [Wiring](WIRING.md)
- [EPCP](EPCP.md)
- [Pin profile schema](PIN_PROFILE.schema.json)
- [Illustrative pin profile](examples/pin-profile.example.json)
- [Contract tests](tests/README.md)
- [Roadmap](ROADMAP.md)
- [Sources](SOURCE_REGISTER.md)
- [RP2040 firmware](firmware/rp2040/main.py)
- [AVR firmware](firmware/avr/epf_avr.c)
- [Host service](host/README.md)

## Honest maturity
| Item | Status |
|---|---|
| Architecture, data contracts and safety policy | DOCUMENTED |
| RP2040 C SDK firmware | COMPILED IN CI; UF2 produced |
| ATmega8A auxiliary firmware | COMPILED IN CI |
| Host Python and contract smoke tests | PASSED IN CI |
| Browser UI and optional desktop shell | PROTOTYPE SOURCE PRESENT |
| BOM and wiring | PRELIMINARY; exact MPN/ratings review open |
| KiCad schematic and PCB | NOT CREATED |
| ERC/DRC and fabrication outputs | NOT RUN / NOT GENERATED |
| Physical assembly and measurements | NOT RUN |
| Electrical safety validation | NOT RUN |
| USB-C PD / USB 3.x | OUT OF REV-A SCOPE |

See [CI_STATUS.md](CI_STATUS.md) for run IDs and exact evidence. CI success is software/build evidence only, not hardware certification or permission to fabricate.

## First acceptance target
A known RP2040 core and verified ATmega8A fixture communicate over 3.3 V UART. A known fixture supports one digital input, one digital output, one ADC input and one PWM output. Host software lists and reads allowlisted pins, controls bounded outputs and records evidence. No unknown external board is connected during this first test.

## Non-goals
No arbitrary pin scanning, mains/high-voltage/high-current connection, USB 3.x PHY implementation on RP2040 GPIO, unrestricted debug access to unknown targets, or unattended firmware flashing/power switching.
