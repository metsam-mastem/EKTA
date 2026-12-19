# EPF-01 PCB Design Strategy

**Status:** PROPOSED — no schematic, layout or Gerber released.

## 1. Board strategy
Use two replaceable assemblies for the first custom revision:
1. EPF-Core A: bare RP2040 QFN-56, flash, crystal, 3.3 V power, USB-C USB2, BOOTSEL, RUN, SWD and GPIO connectors.
2. EPF-Interface A: ATmega8A, protected low-voltage test fixture, input conditioning, output-enable, measurement points and later replaceable routing modules.

See BARE_CHIP_DESIGN.md and INTERFACE_BOARD_DESIGN.md for the engineering definitions. The detailed KiCad schematic/layout remain NOT RELEASED.

The first proof-of-concept should use a breadboard/perfboard. Do not design a custom PCB around an unverified donor board footprint.

## 2. Functional zones
- Zone A: RP2040 controller and USB connector.
- Zone B: AVR auxiliary controller and UART header.
- Zone C: low-voltage power entry, regulation and test points.
- Zone D: protected input conditioning.
- Zone E: signal acquisition and generation.
- Zone F: pin bank and external connectors.
- Zone G: optional MUX/routing expansion header.

## 3. Placement and routing constraints
- Follow the exact RP2040 board reference design if the MCU is placed directly on the PCB; otherwise treat the Pico as a module and route only its documented pins.
- Place decoupling capacitors close to each IC supply pin.
- Keep ADC input routing short and away from PWM, clock and switching-power traces.
- Use continuous reference ground where appropriate; do not create accidental ground loops through external instruments.
- Keep USB differential routing within the applicable USB electrical and impedance requirements. Do not route SuperSpeed lanes on this revision.
- Separate unknown-target terminals physically from MCU headers.
- Provide silkscreen pin IDs, voltage-domain labels, orientation marks and test-point IDs.
- Include test pads for 3V3, GND, UART TX/RX, reset and safe-enable.
- Keep all external paths disconnected or high impedance by default.

## 4. Connector policy
Every external connector needs a unique identifier, pin-1 marker, signal name, voltage-domain label, direction and allowed-use note. Avoid ambiguous unlabeled Dupont headers as the only interface.

## 5. Power architecture
The initial prototype is USB-powered through the selected development board. Do not backfeed the USB rail. Do not power both controller boards from separate supplies while their grounds/signals are connected unless the power tree explicitly allows it. Define one documented source of 3.3 V and verify current limits before connecting AVR.

## 6. Design review gates
Before PCB release:
- exact RP2040/AVR part and package confirmed;
- complete schematic and netlist reviewed;
- power tree and decoupling reviewed;
- input protection calculations reviewed;
- ERC/DRC clean with documented exceptions;
- footprint and pin-1 orientation cross-checked;
- connector labels and test points checked;
- USB layout rules checked for the supported speed;
- BOM lifecycle/substitutes reviewed;
- assembly and test procedure written.

## 7. Release artifacts
A PCB release must include editable CAD sources, schematic PDF, board renders, BOM, placement/CPL if applicable, Gerbers/ODB++, drill files, fabrication notes, revision ID, DRC report and hash manifest.

**Current state:** conceptual zoning only. PCB files and manufacturing outputs NOT CREATED.
