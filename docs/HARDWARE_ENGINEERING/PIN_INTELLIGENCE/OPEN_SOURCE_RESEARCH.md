# EPF-01 Open-Source Research Register

## Bare RP2040 hardware
- Raspberry Pi Hardware Design with RP2040: https://pip-assets.raspberrypi.com/categories/814-rp2040/documents/RP-008279-DS-2-hardware-design-with-rp2040.pdf — primary source for power, decoupling, QSPI flash, crystal, USB and layout.
- Janelia KiCad RP2040 Minimal: https://github.com/janelia-kicad/RP2040_minimal — KiCad 7 schematic/PCB/BOM reference; README metadata declares BSD-3-Clause. Treat as a baseline for review, not an EPF design.
- Shabaz RP2040 Custom Minimal: https://github.com/shabaz123/rp2040_custom_minimal — revised KiCad design variants including USB-C, 0603 option and ESD/layout improvements. Check current licence and revision before importing source files.

- **CIRCUITSTATE Mitayi-Pico-D1:** https://github.com/CIRCUITSTATE/Mitayi-Pico-D1 — bare RP2040 KiCad 9 project with USB-C, 16 MiB flash, MIC5219 3.3 V regulator, SWD and GPIO breakout. Repository declares MIT; retain its LICENSE if any source files are copied. This is the closest editable USB-C bare-chip reference found for EPF-Core, but it is not an EPF design and must be reviewed before adaptation.

## Firmware and USB
- Raspberry Pi Pico SDK: https://github.com/raspberrypi/pico-sdk — C/C++ SDK for GPIO, ADC, PWM, UART, PIO and USB.
- TinyUSB: https://github.com/hathach/tinyusb — USB device/host stack; CDC device examples and RP2040 integration.
- RP2040 Datasheet: https://pip-assets.raspberrypi.com/categories/814-rp2040/documents/RP-008371-DS-1-rp2040-datasheet.pdf — authoritative package pinout and electrical limits.

## Implementation rules
- Pin exact upstream commit SHA, file path, licence and modifications before vendoring any CAD/source.
- Never copy a board layout blindly; verify exact package, flash, crystal, connector and stack-up.
- USB-C receptacle, USB 2.0 data, USB-PD and USB 3.x SuperSpeed are separate scopes.
- GPIO are 3.3 V domain; no 5 V tolerant assumptions.
- EPF-01 Rev A is USB Full-Speed CDC only; no SuperSpeed PHY.
