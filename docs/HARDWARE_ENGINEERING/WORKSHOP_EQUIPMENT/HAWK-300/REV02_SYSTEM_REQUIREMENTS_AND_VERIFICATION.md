# HAWK-300 Revision 0.2 — System Requirements & Verification Matrix

**Status:** Requirements baseline draft; no hardware validation claimed.  
**Purpose:** Turn the Rev 0.1 concept into testable requirements while keeping safety functions independent of firmware.

## 1. Design principles

- Modular blower, heater cartridge, control electronics, handpiece and nozzle interface.
- Repairable construction with documented part provenance.
- Reuse is conditional: safety, ratings and operating limits outrank salvage value.
- No single microcontroller, software routine or user setting is allowed to be the only protective layer.
- No mains-powered prototype until a qualified engineer approves the complete electrical and thermal design and test plan.
- A household hair-dryer rating is not a transferable rating for a modified tool.

## 2. Requirement register

| ID | Requirement | Verification method | Release state |
|---|---|---|---|
| SYS-001 | Blower and heater are separately replaceable modules | Mechanical inspection / serviceability review | OPEN |
| SYS-002 | Heater is a documented, rated cartridge; unknown donor coil is excluded | Datasheet and incoming inspection | BLOCKED |
| SYS-003 | Airflow is characterized over every approved nozzle | Appropriate calibrated flow measurement | BLOCKED |
| SYS-004 | Outlet temperature is checked against an independent calibrated reference | Multi-point thermal test with uncertainty record | BLOCKED |
| SYS-005 | Sensor open/short faults force heater inhibit | Fault-injection test on isolated low-energy control rig before power-stage integration | NOT RUN |
| SYS-006 | Independent thermal cutout interrupts heating without firmware | Component datasheet, design review and qualified fault test | BLOCKED |
| SYS-007 | Heater enable requires proven airflow | Interlock design review and qualified fault test | BLOCKED |
| SYS-008 | Loss of airflow initiates safe heater shutdown and controlled cooldown | Instrumented test under approved laboratory procedure | BLOCKED |
| SYS-009 | Handpiece rests securely without hot nozzle contacting the bench | Stability and hot-surface assessment | OPEN |
| SYS-010 | Cable entry, strain relief, enclosure and protective bonding meet the final product safety design | Qualified electrical/mechanical inspection and test | BLOCKED |
| SYS-011 | ESD suitability is not claimed until nozzle potential/resistance are tested to the applicable method | ESD measurement and documented acceptance criteria | NOT RUN |
| SYS-012 | Firmware failure cannot defeat independent thermal and electrical protection | Architecture review and fault analysis | OPEN |
| SYS-013 | All displayed temperature values identify units and calibration status | UI review and calibration traceability | OPEN |
| SYS-014 | Nozzle changes are mechanically retained and cannot expose live or unsafe parts | Mechanical inspection | OPEN |

## 3. Functional architecture — logical separation

**Measurement domain**
- Temperature sensor and signal-conditioning module.
- Airflow proof sensor.
- Independent reference instrument used only for validation.

**Control domain**
- User setpoint and display.
- Regulation logic.
- Fan/airflow command, if a compatible and verified blower drive is selected.

**Independent protection domain**
- Hardware thermal cutout / thermal fuse.
- Heater inhibit on absent/invalid airflow.
- Sensor fault inhibit.
- Overcurrent and protective-earth provisions determined by qualified design review.
- Emergency isolation device selected for the final architecture.

The control domain may request heat; the independent protection domain must be able to prevent it regardless of software state.

## 4. Verification stages

### Stage A — Documentation and visual inspection
- Verify model labels, datasheets, part provenance and mechanical interfaces.
- Record all unknowns rather than estimating them.
- No energization.

### Stage B — Cold mechanical mock-up
- Fit only non-powered mechanical modules.
- Verify retention, handpiece balance, stand stability, intake clearance, nozzle interchange and cable routing mock-ups.
- No heater or mains power.

### Stage C — Isolated low-energy control bench
- Validate display, sensor acquisition, alarms and software state handling using safe isolated simulation or sensor simulators.
- Do not connect a mains heater or unverified donor motor.
- Demonstrate fail-safe default states and watchdog behavior.

### Stage D — Qualified laboratory electrical/thermal validation
- Only after a qualified engineer signs the schematic, insulation system, protective measures, component ratings and test procedure.
- Use appropriate isolation, guarded test fixtures, calibrated instruments and documented risk controls.
- Verify independent cutout, airflow interlock, over-temperature response, leakage/insulation/protective-earth performance as applicable, and cooldown.
- The owner’s handheld multimeter alone is not sufficient for this stage.

### Stage E — Controlled electronics rework qualification
- Use sacrificial boards and documented component/nozzle/process profiles.
- Characterize repeatability, board temperature, adjacent-component exposure and fume extraction.
- Establish ESD claims only with the required measurements.

## 5. Failure-mode register

| Failure mode | Potential consequence | Required design response |
|---|---|---|
| Airflow blocked or fan stops | Heater overheats | Independent airflow proving and hardware heater inhibit |
| Temperature sensor open/short | Uncontrolled heat or false display | Detect invalid sensor; inhibit heater; latch fault |
| Controller hangs or output stuck on | Continuous heating | Independent thermal cutout not controlled by MCU |
| Heater insulation breakdown | Shock/fire | Certified cartridge, suitable insulation/enclosure, qualified safety tests |
| Nozzle/handpiece placed on bench | Burns/fire | Stable stand, thermal guard and cooldown indication |
| Dust accumulation | Reduced airflow/overheating | Removable filter and maintenance interval |
| Wrong nozzle fitted | Local overheating or poor process | Mechanically retained nozzle family and documented profiles |
| Cable strain/damage | Shock/fire | Rated cable, strain relief and inspection interval |
| ESD path misunderstood | Component damage | No ESD claim without measured nozzle-to-ground resistance and potential |

## 6. Release checklist

- [ ] Donor identity complete.
- [ ] Mechanical survey complete.
- [ ] Blower feasibility accepted or replaced with a documented blower module.
- [ ] Heater cartridge and thermal insulation fully specified.
- [ ] Independent thermal protection selected and independently reviewed.
- [ ] Airflow proving architecture independently reviewed.
- [ ] Electrical schematic and enclosure reviewed by qualified engineer.
- [ ] Test laboratory and instruments identified.
- [ ] Risk assessment and test procedure approved.
- [ ] Calibration and maintenance records defined.

Until these conditions are met, the device remains a concept/cold mock-up only and must not be energized.
