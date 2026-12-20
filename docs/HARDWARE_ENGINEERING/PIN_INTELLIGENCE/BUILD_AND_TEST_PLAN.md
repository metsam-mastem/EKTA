# EPF-01 Bare-Chip Build and Verification Plan

## Gate 0 — Design freeze
Select exact RP2040 part/footprint, flash suffix/package, crystal MPN, LDO, USB-C receptacle and ESD array. Complete schematic/netlist, ERC, PCB/DRC, USB impedance review, QSPI/crystal placement review and independent sign-off.

## Gate 1 — Core assembly
Prefer stencil/reflow for QFN-56. Inspect orientation, solder bridges, exposed pad and passive polarity. Before power, measure resistance VBUS-to-GND and 3V3-to-GND.

## Gate 2 — Power-only
Use current-limited source. Verify VBUS, +3V3, +1V1, regulator temperature/current and no backfeed to USB host. Stop on abnormal current, rail droop, heat or short.

## Gate 3 — Clock and boot
Check 12 MHz startup with suitable high-impedance probe. Verify RUN and BOOTSEL. Confirm SWD target identification. Load minimal blink/USB firmware.

## Gate 4 — USB Full-Speed
Confirm USB FS enumeration, CDC loopback and stable reconnect. Check D+/D- waveform if equipment is available. USB 3.x and PD tests are excluded.

## Gate 5 — Interface board
Power AVR from current-limited 3V3. Verify clock/fuses and ISP. Test UART loopback independently before connecting RP2040. Verify connector pinout and output-enable default-off.

## Gate 6 — Protected fixture
Start only with known onboard LED, button and potentiometer. Validate ADC with known 0..3.3 V source; PWM with scope/logic analyzer; test each protection path with bounded source. Unknown pins remain disconnected.

## Gate 7 — Software integration
Run EPCP parser/schema tests, host tests with simulated serial device, USB CDC integration and AVR UART ping. Record raw readings, instruments, operator, date, board revision and firmware hash.

Any unexplained rail current, hot component, unstable oscillator, QSPI boot fault, USB enumeration fault, reset loop or unexpected pin voltage blocks progression. All gates remain NOT RUN until actual evidence is attached.
