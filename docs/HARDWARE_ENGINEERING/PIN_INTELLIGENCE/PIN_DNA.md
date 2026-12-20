# EPF Pin DNA

**Status:** PROPOSED — semantic model for evolving pin records.

## 1. Purpose
Pin DNA is a revisioned profile of what a physical pin is, what it can electrically do, what behavior has been observed, and how confidently each claim is supported. It is not a claim that pins have biological or immutable properties.

## 2. Seven dimensions
| Dimension | Fields |
|---|---|
| Identity DNA | Device, board revision, connector, contact and physical pin number |
| Electrical DNA | Voltage domain, min/nominal/max voltage, current limits, impedance, pull configuration and protection |
| Signal DNA | Digital/analog/clock/differential/power/ground/RF class; amplitude, frequency and timing |
| Capability DNA | GPIO, ADC, PWM, UART, SPI, I2C, interrupt and documented alternate functions |
| Behavior DNA | Runtime mode, state transitions, reset state and measured response |
| Evidence DNA | Datasheet, schematic, photo, measurement, controlled test, reviewer and confidence |
| Application DNA | Validated use cases, adapter/driver references, constraints and known failures |

## 3. Evidence hierarchy
- Manufacturer datasheet or board schematic: documentary claim.
- Passive measurement on unpowered target: observed electrical relationship, not complete identity.
- Instrumented signal capture: observed behavior within the measurement setup.
- Controlled active test: behavior under a declared fixture and bounded conditions.
- Independent review: quality check of the evidence and inference.

Do not collapse these into a single AI confidence score. Store source, method, environment and reviewer separately.

## 4. Confidence and status
Identity status and confidence are independent. A pin can have high-confidence physical location but unknown electrical function. A documentary pinout can be well sourced while the physical donor board remains unverified.

Unknown or contradictory claims remain visible. A new measurement does not erase prior evidence; it creates a new revision or test record.

## 5. Capability graph
Device → Board → Connector → Pin → Electrical Profile → Signal Profile → Capability → Protocol → Driver/Adapter → Test → Evidence → Application.

The graph should link EID's component identity and EKTA's existing bus-interface records rather than duplicating their canonical records.

## 6. Agent constraints
Agents may extract candidate pin labels, compare datasheets, propose passive tests and generate reports. They cannot promote identity/electrical limits to VERIFIED, actuate quarantined pins, or infer safe operation from visual similarity. Promotion requires evidence and human review.
