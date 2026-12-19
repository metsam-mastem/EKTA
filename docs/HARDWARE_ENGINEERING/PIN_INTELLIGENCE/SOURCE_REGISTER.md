# EPF-01 Source Register

Initial research register. Verify exact revision and claim before design use.

| Ref | Source | Use | Boundary |
|---|---|---|---|
| SRC-EPF-001 | [RP2040 datasheet](https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf) | GPIO, ADC, USB, PIO and electrical limits | Exact board schematic still required |
| SRC-EPF-002 | [Pico documentation](https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html) | Board pinout, power and USB | Matching board revision only |
| SRC-EPF-003 | [Microchip ATmega8A](https://www.microchip.com/en-us/product/ATmega8A) | AVR operating limits, package and datasheet | Exact package, suffix and clock required |
| SRC-EPF-004 | [USB-IF document library](https://www.usb.org/documents) | USB specifications | Select applicable revision |
| SRC-EPF-005 | [USB Type-C specification](https://www.usb.org/document-library/usb-type-cr-cable-and-connector-specification-release-24) | CC, connector and cable behavior | Verify current applicable release |
| SRC-EPF-006 | [USB Power Delivery](https://www.usb.org/usb-charger-pd) | PD negotiation and power roles | Dedicated PD controller required |
| SRC-EPF-007 | [RP2040 Pico hardware template](https://github.com/AllenNeuralDynamics/harp.device.pico-template) | Open hardware design patterns | Reference only; inspect license |
| SRC-EPF-008 | [Faulty Cat firmware](https://github.com/ElectronicCats/faultycat-firmware) | RP2040 firmware/bus tooling patterns | Do not import hazardous functions |
| SRC-EPF-009 | [RP2040 design guide](https://github.com/calliah333/RP2040-designguide) | PCB placement/decoupling practices | Community reference, not vendor authority |
| SRC-EPF-010 | [EKTA EID](../../../../encyclopedia/electronics/eid/README.md) | Component identity/evidence | Canonical EKTA subsystem |
| SRC-EPF-011 | [EKTA UEIL device integration](../../../UNIVERSAL_ENGINEERING_LAB/DEVICE_INTEGRATION.md) | Adapter and safety contracts | Canonical EKTA guidance |

## Research notes
RP2040 supports USB Full-Speed and flexible GPIO/PIO; it is not a USB 3.x SuperSpeed controller. USB-C connector, USB data speed and USB PD are distinct concerns. ADS1115 and 74HC4051 are not universal protection devices. Recycled components require identity, condition and rating evidence.

For every new source, record publisher, exact title, revision/date, URL, access date, relevant section, supported claim, limitations, license and reviewer. Search snippets alone do not verify a claim.
