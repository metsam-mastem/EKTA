# Domain Taxonomy — Electronics, Electrical Engineering, Robotics & Mechatronics

**Status:** Proposed knowledge organization; additive to EKTA's existing taxonomy  
**Rule:** These are subject areas and relationships, not new canonical ID namespaces.

## 1. Electronics engineering

- **Foundations:** charge, fields, voltage/current, energy, circuit laws, network theorems, noise, tolerances and uncertainty.
- **Passive and electromechanical components:** resistors, capacitors, inductors, transformers, relays, switches, connectors, protection devices.
- **Semiconductors:** diodes, BJTs, MOSFETs, IGBTs, wide-bandgap devices, optoelectronics, sensors and integrated circuits.
- **Analog electronics:** biasing, amplifiers, filters, oscillators, references, comparators, precision and low-noise design.
- **Digital electronics:** logic families, timing, state machines, memory, processors, programmable logic and high-speed digital design.
- **Mixed-signal:** ADC/DAC, clocking, signal integrity, grounding, EMC/EMI and analog-digital partitioning.
- **Power electronics:** rectification, DC-DC, AC-DC, DC-AC, inverters, motor drives, battery charging and power factor correction. Link to the existing PESA/POWER_SUPPLY atlas.
- **RF and communications:** transmission lines, antennas, impedance matching, modulation, RF front ends and wireless protocols.
- **PCB engineering:** schematic capture, libraries, footprints, stack-up, placement, routing, DFM, DFA, DFT, EMC and manufacturing data.
- **Test and repair:** measurement, calibration, probing, fault isolation, rework, thermal analysis and failure analysis.

## 2. Electrical engineering and electrotechnology

- Electrical circuit analysis and network modeling.
- Electrical machines: transformers, induction, synchronous, DC and brushless machines.
- Power systems: generation, transmission, distribution, substations and grid integration.
- Protection, grounding/earthing, insulation coordination and electrical safety.
- Industrial electrical systems, switchgear, drives, control panels and wiring.
- Renewable energy, storage, microgrids, power quality and energy management.
- Instrumentation, metrology, sensors, actuators and industrial measurement.
- Building services, lighting, electrical installations and building automation.
- High voltage, insulation, dielectric behavior and condition monitoring.
- Standards, conformity, risk assessment and maintenance engineering.

## 3. Robotics engineering

- Robot morphology, mechanisms, links, joints, degrees of freedom and transmissions.
- Kinematics, dynamics, calibration and system identification.
- Actuation: DC/BLDC/stepper/servo motors, hydraulic and pneumatic actuation.
- Sensors: encoders, IMUs, force/torque, proximity, range, cameras, lidar and tactile sensing.
- Embedded control, motor control, real-time scheduling and safety interlocks.
- State estimation, localization, mapping, SLAM and sensor fusion.
- Motion planning, trajectory generation, manipulation and navigation.
- Robot operating systems, middleware, device drivers and hardware abstraction.
- Simulation, digital twins, synthetic data and hardware-in-the-loop.
- Industrial, mobile, aerial, underwater, agricultural, medical, service and humanoid robotics.
- Functional safety, operational risk, emergency stop and human-robot interaction.

## 4. Mechatronics engineering

Mechatronics is the coordinated design of mechanical, electrical/electronic, control and software subsystems. Its key unit is the **integrated engineered system**, not a simple collection of disciplines.

- Requirements and system decomposition.
- Mechanical plant, structure, mechanisms and thermal constraints.
- Sensors, signal conditioning, embedded compute and power distribution.
- Control architecture, estimation, actuation and feedback.
- Firmware, real-time software, communications and diagnostics.
- Co-design, co-simulation, interface control and integration testing.
- Reliability, maintainability, safety and lifecycle management.

## 5. Cross-domain engineering capabilities

| Capability | Shared concepts | Evidence/artifacts |
|---|---|---|
| Requirements engineering | measurable requirements, constraints, traceability | requirement set, verification matrix |
| System architecture | boundaries, interfaces, allocation, failure modes | block diagrams, ICD, architecture decision |
| Component intelligence | identity, ratings, lifecycle, availability | manufacturer datasheet, EID record, BOM |
| Modeling and simulation | assumptions, model fidelity, boundary conditions | model, input manifest, result, limitations |
| Build and manufacturing | tolerances, DFM, assembly, configuration | CAD, schematic, PCB, Gerber, BOM |
| Embedded integration | buses, drivers, firmware, timing | board manifest, firmware build, logs |
| Verification | test method, calibration, uncertainty, acceptance | test procedure, raw data, report |
| Safety and assurance | hazards, isolation, protection, safe state | risk assessment, safety case, inspection |
| Lifecycle | revision, maintenance, obsolescence, repair | change record, service log, lifecycle status |

## 6. Canonical relationships

- A component **implements** a function within a circuit or subsystem.
- A circuit **realizes** an electrical function under defined operating conditions.
- A PCB **physically interconnects** components and constrains electrical, thermal and mechanical behavior.
- Firmware **configures or controls** an embedded device; it does not prove electrical compatibility.
- A sensor **measures** a physical variable and introduces range, bandwidth, noise, calibration and uncertainty constraints.
- An actuator **converts** a command and supplied energy into physical action.
- A controller **computes** commands from references and measured states.
- A robot **integrates** mechanical, electrical, computational and control subsystems.
- A mechatronic system **co-designs** these subsystems against shared requirements and interfaces.

## 7. Engineering evidence states

Use EKTA's existing maturity vocabulary: PROPOSED, RESEARCHED, IMPLEMENTED, VERIFIED, VALIDATED, NOT_RUN and BLOCKED. Distinguish:
- documented design;
- analytically calculated design;
- simulated design;
- compiled firmware;
- assembled prototype;
- bench-tested prototype;
- environmentally/operationally qualified system.

No state automatically implies the next state.
