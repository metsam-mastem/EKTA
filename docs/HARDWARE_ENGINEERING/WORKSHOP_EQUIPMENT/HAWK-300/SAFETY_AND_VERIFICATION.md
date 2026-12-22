# HAWK-300 — Safety and Verification Plan

**Status:** REQUIRED BEFORE BUILD RELEASE; all physical/electrical tests currently NOT RUN.  
**Critical boundary:** This dossier is not permission or instruction to connect a prototype to mains.

## 1. Principal hazards

| Hazard | Credible cause | Required design control | Evidence |
|---|---|---|---|
| Electric shock | Damaged insulation, exposed conductor, failed bonding | Enclosure, insulation coordination, protective bonding as applicable, qualified test | Electrical safety report |
| Fire / runaway heating | Fan stops, blocked nozzle, control fault, wrong heater rating | Independent thermal cutout, airflow interlock, overcurrent protection, non-combustible hot zone | Fault-injection and thermal test report |
| Burns | Exposed nozzle/heater, unstable stand | Guard, stable stand, warning labels, cooldown logic | Mechanical and temperature inspection |
| Motor overheating | Heat conduction/radiation into blower | Cool-side placement, thermal break, airflow path | Temperature measurements at motor/bearings |
| Toxic fumes | Flux, solder, coatings or contaminated board heated | Local exhaust ventilation and suitable filtration | Ventilation assessment |
| ESD damage | Charged nozzle/workpiece or poor bonding | ESD design and measurement if required | ESD verification; not inferred from earth continuity |
| Mechanical failure | Loose nozzle, hose pull, sharp edges | Positive retention, strain relief, edge finishing | Retention and stability inspection |

## 2. Non-negotiable architecture requirements

- The heater must be a rated, enclosed cartridge with documented insulation and mounting requirements.
- Unknown donor heater wire/coil is not accepted as a build component.
- The donor plastic hair-dryer shell is excluded from the hot zone.
- Blower and ordinary wiring remain on the cool side.
- Heater enable requires proven airflow.
- Sensor open/short or implausible reading must force heater-off.
- Independent thermal cutout must not depend on firmware, display or software.
- Loss of power must leave the heater de-energized; cooldown behavior must be analyzed for both normal stop and supply failure.
- Protective earth/bonding, overcurrent protection, insulation, creepage/clearance and leakage requirements must be designed for the final architecture by a qualified person.
- The nozzle and accessible metal parts require a defined grounding/ESD strategy if used on ESD-sensitive assemblies.

## 3. Test sequence

### Gate 0 — Documentation and donor identification (no power)
- Photograph rating labels, motor, fan, heater markings, thermal devices, switches and cable.
- Identify motor topology and ratings from manufacturer markings/datasheet; “AC motor” is not a sufficient specification.
- Record all donor dimensions and material markings.
- Reject cracked, heat-damaged, brittle, corroded or previously improvised safety parts.

### Gate 1 — Mechanical inspection (no power)
- Verify heater cartridge retention, nozzle retention and guard security.
- Verify there is no loose fiber or insulation in the air path.
- Verify strain relief, edge protection and stable stand.
- Verify cool-side/hot-side separation and that the grip is not a heat sink.
- Record inspection photos and measured dimensions.

### Gate 2 — Low-energy control and sensor bench tests
Only after a qualified design review, test the controller and sensor using an isolated, current-limited, low-energy test setup that cannot energize the heater or mains circuit.
- Check sensor polarity, open/short detection and displayed values against a reference simulator/calibrator.
- Confirm default output state is heater disabled.
- Confirm airflow-interlock input inhibits heater enable.
- Confirm emergency stop and fault states latch or otherwise fail safe as specified.
- Confirm controller reset, brownout and watchdog conditions cannot re-enable heat unexpectedly.

### Gate 3 — Independent safety testing by a qualified person
Before any mains energization, obtain documented tests appropriate to the final equipment classification and jurisdiction:
- Protective-earth continuity/bonding with an appropriate test current and method.
- Insulation resistance and dielectric withstand where required.
- Leakage/touch current under defined operating and fault conditions.
- Overcurrent protective-device selection and coordination.
- Thermal cutout trip function and independent operation.
- Enclosure, cable, strain-relief, creepage/clearance and accessible-temperature review.

A handheld multimeter cannot perform or certify these tests. Do not improvise high-voltage insulation tests.

### Gate 4 — Controlled thermal/airflow characterization
Only after Gates 0–3 pass and a qualified person authorizes the test:
- Use an appropriate calibrated temperature reference; do not trust the display alone.
- Characterize airflow with each nozzle and record the measurement method.
- Record sensor location, setpoint, actual outlet temperature, stabilization, overshoot and uncertainty.
- Measure temperatures at the grip, motor, cable, enclosure and nearby insulation.
- Verify blocked/low-airflow response, sensor faults, thermal cutout and cooldown behavior using an approved test plan.
- Start with a sacrificial PCB and record repeatability; never validate on a valuable board.

## 4. Acceptance criteria

A gate passes only with a dated report, test equipment identification/calibration status, exact configuration, results and reviewer. A checklist tick without evidence is not a pass.

| Gate | Pass criterion | Current status |
|---|---|---|
| G0 | Donor identity and ratings documented | NOT RUN |
| G1 | Mechanical/hot-zone inspection accepted | NOT RUN |
| G2 | Low-energy controls fail safe | NOT RUN |
| G3 | Qualified electrical safety report accepted | BLOCKED |
| G4 | Calibrated thermal/airflow report accepted | BLOCKED |
| G5 | Sacrificial-board rework repeatability accepted | NOT RUN |

## 5. Stop-work conditions

Stop and isolate the project if any rating is unreadable, heater insulation is unknown, airflow cannot be proven, sensor readings are implausible, wiring is heat-damaged, the enclosure cannot be bonded as designed, or a seller/datasheet does not support a selected safety-critical part.

## 6. Workshop operation

- Use local fume extraction for flux/solder decomposition products.
- Keep flammable materials and loose debris away from the hot-air stream.
- Use a stable stand; never leave the handpiece pointed at the bench.
- Allow the defined cooldown cycle before storage.
- Label the prototype clearly as experimental until all gates pass.
