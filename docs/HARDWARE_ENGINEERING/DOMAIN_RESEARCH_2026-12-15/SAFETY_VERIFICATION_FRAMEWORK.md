# Hardware Safety & Verification Framework

**Purpose:** Establish minimum evidence and review gates for EKTA electronics, electrotechnology, robotics and mechatronics content. This is an engineering workflow, not a substitute for qualified safety assessment or applicable law.

## 1. Hazard classes

| Hazard class | Examples | Required engineering controls |
|---|---|---|
| Electric shock | mains, high voltage, exposed conductors, charged capacitors | isolation, enclosure, protective earth where applicable, rated probes, discharge verification, competent-person review |
| Arc / fire / thermal | short circuits, battery faults, undersized wiring, overheated semiconductors | current limiting, fusing, thermal design, conductor sizing, fault testing and fire containment |
| Stored energy | capacitors, inductors, batteries, flywheels | energy calculation, discharge path, isolation, guarded access and verified zero-energy state |
| Mechanical motion | robot arms, wheels, belts, gears, linear actuators | guards, interlocks, safe torque removal, speed/force limits, emergency stop and controlled test area |
| Battery chemistry | lithium cells, charging, puncture, thermal runaway | approved cells/pack/BMS, manufacturer charge limits, temperature monitoring and fire-risk assessment |
| Optical / laser | direct/reflected beam, high-power LEDs | wavelength/power classification, enclosure, interlocks, eye-safety assessment |
| RF / EMC | transmitters, antennas, high-power RF, interference | legal spectrum/power limits, RF exposure review, shielding and EMC testing |
| Chemical / process | solder flux, etchants, solvents, fumes | SDS review, ventilation, PPE, waste handling and local regulations |

## 2. Energy and exposure screening

Before any build-ready procedure, record:
- supply voltage range and maximum available current;
- peak and continuous power;
- stored energy in capacitors, inductors, batteries and moving parts;
- accessible conductive parts and insulation boundaries;
- expected fault current and protection response;
- maximum component and surface temperatures;
- mechanical speed, torque, force and reachable workspace;
- environmental conditions and foreseeable misuse.

Do not label a design "low voltage" as a blanket safety conclusion. Risk depends on current capability, energy, environment, exposure and applicable standards.

## 3. Minimum lifecycle gates

1. **G0 — Scope:** intended use, users, environment, jurisdiction and exclusions.
2. **G1 — Requirements:** measurable requirements, operating limits and acceptance criteria.
3. **G2 — Hazard analysis:** identify hazards, estimate risk, define controls and residual risk.
4. **G3 — Design review:** ratings, derating, isolation, thermal, EMC, mechanical and software failure behavior.
5. **G4 — Pre-power inspection:** polarity, clearances, wiring, fuse, earth/ground, connector orientation and no visible damage.
6. **G5 — Controlled energization:** current-limited source, staged power-up, accessible emergency disconnect and monitored temperatures.
7. **G6 — Functional test:** instrumented test under declared load and operating envelope.
8. **G7 — Fault test:** safe and controlled fault injection where justified; never improvise hazardous short-circuit or battery abuse tests.
9. **G8 — Release review:** evidence, traceability, operating instructions, maintenance, licensing and residual-risk disclosure.

## 4. Robotics-specific controls

- Validate robot description, joint limits, collision geometry and workspace before enabling motion.
- Verify direction, scaling, encoder polarity, homing and limit switches with actuators disabled or mechanically decoupled where feasible.
- Test emergency stop, protective stop, interlocks, communication-loss behavior and safe state independently.
- Use low speed/force and a guarded, access-controlled test zone for first motion.
- Simulation is useful for design iteration but does not validate physical stopping distance, friction, payload, structural strength or sensor reliability.
- A ROS controller or hardware interface that can issue commands is a safety-relevant actuation path; default to read-only/disarmed behavior.

## 5. Evidence states (never collapse these)

- DOCUMENTED: a source or design is described.
- CALCULATED: analysis performed with recorded assumptions and equations.
- SIMULATED: a model executed with recorded tool/version/inputs.
- BUILT: physical assembly exists with revision and BOM.
- COMPILED: firmware/software build completed.
- BENCH_TESTED: measurements recorded using identified equipment.
- VALIDATED: intended use and operating envelope demonstrated with suitable evidence.
- CERTIFIED: external conformity/certification evidence exists and is in scope.

A project can be compiled but not built; built but not tested; simulated but not validated. Do not infer one state from another.

## 6. Standards discovery register

Standards below are discovery references. Check the current edition, national adoption, amendments, scope and legal applicability before use. Do not copy copyrighted standards text into EKTA.

| Reference | Scope to investigate | Notes |
|---|---|---|
| ISO 10218-1:2025 | Industrial robot safety requirements — robots | Edition 3, published February 2025; robot itself |
| ISO 10218-2:2025 | Industrial robot applications and robot cells | Integration/application requirements; assess alongside Part 1 |
| ISO 12100 | Machinery risk assessment and risk reduction | General machinery safety framework |
| IEC 60204-1 | Electrical equipment of machines | Verify current edition and national adoption |
| IEC 61010-1 | Safety requirements for measurement, control and laboratory equipment | Product scope must match |
| IEC 62368-1 | Audio/video, ICT and communication technology equipment safety | Not a universal electronics standard |
| IEC 60601 series | Medical electrical equipment | Medical scope only; specialized regulatory requirements |
| IEC 61508 series | Functional safety of electrical/electronic/programmable electronic safety-related systems | Sector-specific derivations may apply |
| IEC 61800 series | Adjustable speed electrical power drive systems | Drive-specific scope |
| CISPR / IEC 61000 series | EMC emissions and immunity | Product and environment-specific test plan |
| IPC-2221 / IPC-2152 | PCB generic design / current-carrying capacity guidance | Verify applicable edition and use conditions |

## 7. Mandatory safety language for EKTA labs

Every lab must state:
- required skill level and supervision;
- permitted supply and operating envelope;
- prohibited substitutions and unsafe shortcuts;
- required instruments and their ratings;
- protective equipment and environmental controls;
- pre-power checklist;
- emergency shutdown method;
- test stop conditions;
- evidence required before advancing to the next stage.

## 8. Stop conditions

Stop and mark BLOCKED if ratings are unknown, isolation is unverified, protection is missing, a battery pack lacks validated management/protection, the mechanical workspace is uncontrolled, test equipment is improperly rated, or a safety-critical claim cannot be supported.
