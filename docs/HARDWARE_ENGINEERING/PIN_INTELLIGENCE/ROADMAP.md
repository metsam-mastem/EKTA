# EPF-01 Roadmap and Acceptance

**Baseline:** 2026-12-19 · **Overall maturity:** initial repository package

| Phase | Deliverable | Exit gate | Status |
|---|---|---|---|
| 0 | Charter, architecture, safety, interface contracts | Reviewed docs and traceability | IMPLEMENTED (docs) |
| 1A | RP2040 + AVR bench | UART, GPIO, ADC, PWM demonstrated | NOT RUN |
| 1B | Host service and local UI | Device list/read/write and profile storage | NOT RUN |
| 1C | Pin registry/evidence model | Schema validation and sample records | NOT RUN |
| 2 | Protected acquisition fixture | Reviewed schematic and bounded tests | BLOCKED: donor parts unknown |
| 3 | MUX/routing fabric | Fault isolation and switch validation | PROPOSED |
| 4 | Protocol Studio | UART/I2C/SPI capture/decode | PROPOSED |
| 5 | USB-C module | CC detection and PD via dedicated controller | PROPOSED |
| 6 | USB 3.x | PHY, controlled-impedance PCB and analyzer | PROPOSED |
| 7 | Agentic intelligence | Evidence-grounded suggestions with human approval | PROPOSED |

## Acceptance matrix
RP2040 enumeration: NOT RUN. Firmware startup: NOT RUN. AVR programming: NOT RUN. UART bidirectional: NOT RUN. GPIO input/output: NOT RUN. ADC reference comparison: NOT RUN. PWM frequency/duty measurement: NOT RUN. Host API tests: NOT RUN. Schema validation: NOT RUN. Safety review: NOT RUN.

## TEIR loop
Test → Evaluate → Identify deviation → Correct → Retest → Re-evaluate.

Do not infer progress from authored files alone. Documentation, source implementation, successful compilation, bench bring-up and physical validation are separate progress dimensions.

## Current blockers
1. Exact RP2040 board revision and pinout not supplied.
2. Exact AVR package, clock source and programmer settings not physically verified.
3. Recycled component inventory not confirmed.
4. Schematic/PCB and protection review not complete.
5. No firmware compile, hardware build or runtime test performed.
