# EPF-Core A PCB Layout Definition

**Status:** layout specification only; KiCad EPF layout and Gerbers NOT RELEASED.

## Board
Target outline approximately 45 x 55 mm, subject to connector and enclosure fit. Prefer four layers for a robust ground reference and escape routing. A two-layer cost-down option is allowed only after USB 2.0 impedance calculation for the actual fabricator stack-up. 1.6 mm FR-4 is not automatically suitable without trace-width/spacing calculation.

## Placement zones
1. USB-C and ESD at board edge.
2. VBUS protection and 3.3 V LDO near connector, with thermal copper.
3. RP2040 centred with QFN escape fanout and exposed-pad ground vias.
4. QSPI flash immediately adjacent to RP2040.
5. Crystal/load network close to XIN/XOUT and isolated from switching/fast nets.
6. Decoupling capacitors on same side and as close as possible to supply pins.
7. BOOTSEL/RUN buttons reachable at board edge.
8. SWD header and test points accessible.
9. Keyed interface connectors on board edge.

## Routing priority
Power/decoupling -> QSPI -> crystal -> USB D+/D- -> SWD/reset -> GPIO and inter-board. Avoid QSPI vias if possible. USB pair requires continuous reference plane, no stubs, no split-plane crossings. No SuperSpeed lanes in Rev A.

## QFN-56
0.4 mm pitch and exposed ground pad. Use stencil/reflow and inspection. Design thermal vias and paste apertures to package/vendor guidance; avoid excessive paste that floats the package.

## Manufacturing package
KiCad project, schematic, PCB, symbol/footprint tables, PDF, Gerbers/ODB++, drill, board outline, BOM/AVL, CPL, stencil, DRC/ERC reports, netlist, 3D render, revision and hash manifest.

**Release gate:** do not order bare-chip PCB until schematic and layout are complete, independently reviewed and DRC/ERC clean.
