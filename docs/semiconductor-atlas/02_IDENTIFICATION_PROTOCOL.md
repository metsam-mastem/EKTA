# 02 — Unknown IC identification protocol

**Protocol ID:** EKTA-PROC-HW-IC-ID-001  
**Revision:** 0.1.0  
**Status:** PROPOSED — bench procedure requires review before operational approval

## 1. Objective

Identify an unknown semiconductor device on a board or as a loose component while minimizing false positives and preventing damage to the component, board, operator or test equipment.

## 2. Safety and stop conditions

- Disconnect mains, batteries and external power before visual inspection, continuity checks or desoldering.
- Confirm capacitors have discharged using an appropriate rated meter and safe procedure; do not short capacitors with tools.
- Do not use resistance/continuity/diode mode on an energized circuit.
- Do not inject voltage, use a programmer, apply clock signals or probe unknown pins until supply and pin functions are established from credible evidence.
- Observe ESD controls and package handling precautions.
- Do not assume exposed metal, heatsink, tab, substrate or package center pad is ground.
- Stop if board voltage, stored energy, isolation boundary, battery chemistry, mains connection or pinout is unknown and could create a hazard.
- For mains-connected, high-voltage, RF power, automotive safety or medical equipment, use the relevant specialist safety procedure and qualified supervision.

## 3. Evidence capture — before searching

Assign a temporary observation ID; do not allocate a canonical component ID until identity is resolved.

Capture:

1. Board/device context: equipment, model, board number, revision, approximate date, location and function.
2. Reference designator: U/IC, Q, D, VR, Y, etc. A board designator is evidence of board convention, not proof of device class.
3. All package surfaces: top, bottom, sides, pin-1 marker, logo, laser marks, date/lot codes.
4. Marking transcription exactly as seen, preserving line breaks, punctuation, orientation and ambiguous characters.
5. Package: body dimensions, lead count, pitch, lead style, exposed pad, pin-1 indicator, package material.
6. Board context: neighboring ICs, connectors, crystals, inductors, transformers, memory devices, power rails and trace destinations.
7. Physical condition: corrosion, sanding, re-marking, heat damage, cracked package, missing pins or conformal coating.
8. Photograph scale, lighting, focus and orientation. Retain original image and annotate a separate copy.

Do not clean, scrape, sand, reflow or remove coatings before evidence capture.

## 4. Marking normalization

Maintain two values:

- `raw_marking`: literal transcription, never edited.
- `normalized_candidates`: search-oriented variants with uncertain glyphs and separators represented explicitly.

Common ambiguities include O/0, I/1, S/5, B/8, Z/2, G/6, Q/0 and manufacturer-specific logo/date/lot codes. Do not silently replace a character.

Search strategies:
- Exact quoted marking plus manufacturer/logo.
- First and last line separately.
- Marking plus package code and pin count.
- Candidate family plus date/lot-code hypotheses.
- Manufacturer marking-code lookup, product selector and archived datasheet search.
- Cross-check package outline and pin count against the candidate datasheet.

A short top-mark may be a house code, abbreviated order code, assembly code, die code, lot/date code or customer-specific marking. It may not uniquely identify a public part.

## 5. Candidate generation and scoring

Generate multiple candidates where ambiguity remains. Score each candidate on independent evidence:

| Evidence dimension | Example | Suggested weight |
|---|---|---:|
| Manufacturer marking/logo agreement | Verified logo and documented marking convention | 15 |
| Full/partial part-number match | Official marking guide or exact ordering code | 20 |
| Package and pin-count agreement | Datasheet package drawing | 10 |
| Pinout agreement | Pin functions align with board topology | 20 |
| Electrical characteristics | Supply range, absolute maximums, I/O levels | 10 |
| Functional context | Surrounding circuit matches intended role | 10 |
| Date/technology plausibility | Production window and board generation | 5 |
| Primary-source confirmation | Manufacturer datasheet, PCN, errata, archive | 10 |

This score is a triage aid, not a statistical probability. Do not report “90% certain” from this weighted score. Any hard contradiction in package, pinout, supply voltage or device function is a rejection/hold condition regardless of score.

Suggested internal interpretation:
- **Candidate:** one or more plausible matches, weak evidence.
- **Probable:** multiple independent clues agree; no hard contradiction; primary source not yet decisive.
- **Confirmed identity:** manufacturer primary source or multiple authoritative records establish the exact device and package/variant, with board-level consistency.
- **Unresolved:** markings are insufficient, conflicting or proprietary.

The record status still follows EKTA's global maturity vocabulary. A candidate is generally PROPOSED; a source-backed investigation may be RESEARCHED; identity can be VERIFIED only when evidence meets the stated gate.

## 6. Board-level functional triangulation

Before powering, map likely connections using visual tracing and safe unpowered measurements:

- Power: input, ground, decoupling capacitors, regulators, ferrites, power planes.
- Clock: crystal/resonator, oscillator, clock buffer, PLL.
- Reset and boot: reset supervisor, pull-ups, boot straps, flash/ROM.
- Memory: parallel address/data buses, serial flash, SDRAM/DDR, EEPROM.
- Communication: differential pairs, magnetics, connector pins, line termination.
- Analog: op-amp stages, ADC/DAC paths, sensors, filters, references.
- Power stage: inductors, MOSFETs, shunts, gate drivers, current sense.
- Control: GPIO expanders, motor drivers, relays, optocouplers and feedback.

Continuity does not prove a signal's logical role. In-circuit readings may be affected by parallel components, protection structures and semiconductor junctions. Record meter mode, polarity, test points and instrument model.

## 7. Datasheet and document validation

For every candidate, inspect:
- Datasheet ordering information and exact suffix.
- Package drawing and pin-1 orientation.
- Pin configuration and functional block diagram.
- Recommended operating conditions and absolute maximum ratings.
- DC/AC electrical characteristics and timing.
- Reset, boot, clock and power sequencing.
- Memory map, peripheral map and register descriptions (for MCU/SoC).
- Programming/debug interface and security/lock states.
- Thermal, soldering, ESD and reliability information.
- Errata, silicon revision, PCN, product change and end-of-life notices.

Never treat Absolute Maximum Ratings as recommended operating conditions. Never substitute a similar family member without checking pin compatibility, electrical compatibility, timing, firmware, package, thermal and lifecycle constraints.

## 8. Safe verification ladder

Proceed only as far as the evidence and equipment allow:

1. Passive visual inspection and documentation.
2. Unpowered continuity/diode measurements on known-safe nets.
3. Compare board topology to datasheet reference designs.
4. Inspect existing board power rails with rated equipment, after safe energization review.
5. Measure current-limited power-up only when pinout and supply requirements are established.
6. Observe clock/reset/activity using suitable probes and bandwidth.
7. Read identification registers or debug ID only using documented interface and safe voltage levels.
8. Program or execute firmware only after exact device and security state are known.

A successful read of a generic JTAG/SWD/ID code may identify a family or core, not necessarily a full orderable part number.

## 9. Required report

Each investigation must report:
- Observation ID and board context.
- Raw marking and normalized candidates.
- Package and pin count.
- Candidate list with evidence for and against each.
- Datasheet and document revisions.
- Pinout/topology consistency.
- Electrical safety status and tests actually performed.
- Confidence category and unresolved questions.
- Conclusion: CONFIRMED / PROBABLE / CANDIDATE / UNRESOLVED / REJECTED.
- Reviewer, date, equipment and environmental conditions.

## 10. Decision rule

When evidence is insufficient, the correct engineering result is **UNRESOLVED**, not a guessed part number. Preserve the observation so future marking databases, manufacturer archives or board schematics can resolve it.
