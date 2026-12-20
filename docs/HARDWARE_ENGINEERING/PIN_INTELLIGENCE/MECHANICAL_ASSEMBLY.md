# EPF-01 Mechanical and Physical Assembly Plan

**Status:** concept and assembly procedure; enclosure CAD and board fabrication files NOT RELEASED.

## 1. Physical stack
- Core A: bare RP2040 board, USB-C at one short edge, SWD and BOOTSEL accessible.
- Interface A: separate fixture board mounted parallel or perpendicular on standoffs.
- Interconnect: keyed 2x10 cable/header; do not use loose Dupont wires as the permanent interconnect.
- Front panel: labeled known-voltage test points, fixture-enable switch, fault indicator, reset and status.
- Rear/side panel: USB-C, power-off access, SWD header and mounting points.
- Unknown-target quarantine connector is physically separated and capped in Rev A.

## 2. Low-cost construction sequence
1. Validate design and BOM before buying PCB.
2. Build the first fixture on breadboard/perfboard using known low-voltage components.
3. Build/assemble Core A professionally; QFN-56 requires stencil/reflow and inspection.
4. Test Core A without Interface A.
5. Assemble AVR auxiliary module and test ISP/UART separately.
6. Assemble Interface A passive protection and output-enable first; populate optional mux/ADC only after base tests pass.
7. Join boards only with power removed and pinout continuity checked.
8. Fit into a nonconductive enclosure with strain relief and accessible test points.

## 3. Workshop tools
Required: DMM, current-limited bench supply, data USB cable, fine tweezers, soldering station, flux, magnification and continuity fixture.
Strongly recommended for Core A: stencil, controlled hotplate/reflow oven, microscope, solder paste inspection and SWD probe.
For validation: oscilloscope or logic analyzer for clock/USB/PWM; USB protocol analyzer is optional and not required for initial CDC bring-up.

## 4. Salvage policy
Reuse enclosure, standoffs, headers, switches, LEDs, resistors and verified passive parts. Do not rely on unidentified salvaged semiconductor devices in the Core power, clock, flash or USB path. Mark every salvaged part OWNED/RECOVERED/VERIFIED/REJECTED in the EKTA component inventory.

## 5. Mechanical constraints
- Provide clearance under the RP2040 exposed-pad region and avoid enclosure contact.
- Keep USB-C connector mechanically supported and cable strain away from solder joints.
- Do not let mounting hardware short exposed test pads.
- Use keyed connectors and pin-1 markers.
- Keep the crystal away from switching power components and mechanical stress.
- Provide airflow/thermal copper area for the 3.3 V LDO.

## 6. Not included yet
No enclosure STEP/STL, board outline, 3D render, panel drawing, KiCad project, Gerbers or pick-and-place files are released. These depend on the frozen connector, exact component footprints and reviewed PCB.
