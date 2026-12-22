# 12 — Compatibility, substitution and obsolescence

## 1. Compatibility is multidimensional

A part is not a replacement merely because it has the same function or package.

Assess each dimension independently:
1. Pin count, pinout, pin-1 and footprint.
2. Supply rails, polarity, sequencing and current.
3. Input/output thresholds, drive, leakage and protection.
4. Timing, clocking, setup/hold and propagation.
5. Protocol, register map, command set and boot behavior.
6. Memory size, organization, timing and retention.
7. Firmware, ABI, toolchain and debug compatibility.
8. Thermal, package, MSL, reflow and mechanical constraints.
9. Safety, EMC, automotive/industrial qualification and reliability.
10. Lifecycle, sourcing, counterfeit risk and traceability.

## 2. Replacement classes

- **Form-fit-function candidate:** package and interface appear similar; still requires validation.
- **Pin-compatible:** pin assignments match; does not prove electrical or functional compatibility.
- **Electrical-compatible:** specified voltage/current/threshold/timing conditions align.
- **Firmware-compatible:** binary/source/software behavior meets documented compatibility.
- **Drop-in validated:** exact board and operating conditions pass the defined acceptance suite.
- **Functional alternative:** same system role but requires design/firmware changes.
- **Not compatible / unknown:** contradiction or insufficient evidence.

Do not call a candidate drop-in until the target board, firmware, environment and qualification requirements are tested.

## 3. Comparison matrix

For original and candidate record:
- exact order code and revision;
- source document/revision;
- package and pinout;
- all power and I/O limits;
- timing and clock;
- memory/peripheral differences;
- boot/debug/security;
- thermal/reliability/qualification;
- lifecycle and supply chain;
- tests required and results.

## 4. Obsolescence lifecycle

Use manufacturer terms as published: active, NRND, end-of-life, last-time-buy, discontinued or unknown. Record notice date, last order date, last shipment date, recommended replacement and conditions. Distributor stock is not evidence that a device is active.

## 5. Second-source and counterfeit controls

Verify authorized channel, date/lot traceability, packaging, certificate of conformance, electrical screening and supplier quality. Marking similarity and low price are not proof of authenticity. For critical systems follow applicable procurement, counterfeit avoidance and quality standards.

## 6. Design-in risk

Evaluate single-source dependence, lifecycle horizon, firmware/toolchain lock-in, package availability, lead times, minimum order quantities, qualification burden and migration cost. Maintain a migration plan for critical components.

## 7. Acceptance

A replacement decision must state scope, conditions, evidence, untested dimensions, residual risk, required modifications and approval authority. Unknown dimensions remain open, not assumed compatible.
