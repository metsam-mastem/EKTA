# EPF-01 CI evidence and release gates

**Evidence commit:** 131e2413af13f36e758d316975c7ff6967372ca9  
**Observed state:** 2026-12-19 (GitHub Actions)

## Automated runs

| Workflow | Run ID | Result | What it establishes |
|---|---:|---|---|
| EKTA validation | 50438752581 | SUCCESS | Repository documentation/runtime validation and test suite passed for the referenced commit |
| EPF-01 Contract and Firmware Checks | 50438752554 | SUCCESS | JSON syntax, Python compile check, EPF contract smoke tests, AVR firmware compile and bare RP2040 C SDK UF2 build passed |

### EPF-01 job detail
- `contracts-and-host`: SUCCESS
  - JSON syntax validation
  - Python source compile check
  - EPF contract smoke tests
  - AVR toolchain installation
  - ATmega8A auxiliary firmware compilation
- `bare-rp2040-firmware`: SUCCESS
  - ARM toolchain and build tools installed
  - Pico SDK fetched
  - bare RP2040 firmware configured
  - UF2 compiled

## What CI does not prove
- No KiCad EPF-specific schematic or PCB is currently released.
- No ERC/DRC, Gerber, drill, pick-and-place or fabrication package has been generated and reviewed.
- No physical board has been assembled or powered.
- No measured electrical protection, ADC accuracy, PWM load, USB enumeration, UART signal integrity or fault response has been verified.
- CI does not certify electrical safety and does not authorize fabrication.

## Release blockers
1. Freeze exact orderable MPNs, package variants, ratings and approved alternates in BOM.
2. Create Core A and Interface A KiCad schematics and PCB layouts.
3. Run ERC/DRC, resolve all errors and document justified exceptions.
4. Generate and review fabrication outputs and manufacturing BOM.
5. Assemble a controlled low-voltage prototype.
6. Record rail, current, clock, USB CDC, SWD, UART, ADC, PWM and fault-injection measurements.
7. Update the release checklist with traceable evidence and board revision/serial.

## Reproducibility
The run IDs above refer to GitHub Actions for the evidence commit. A later commit requires its own CI result; do not treat these results as proof for unbuilt or subsequently modified hardware.
