# Hardware, Electronics & Circuit Engineering Atlas

**Document ID:** EKTA-HES-ATLAS-0002  
**Version:** 0.1.0  
**Status:** DOCUMENTED — taxonomy and workflow index  
**Parent:** EKTA / HES  
**Scope:** Hardware systems, electronic components, circuits, PCB, embedded platforms, laboratory practice, manufacturing and lifecycle workflows.

## 1. Purpose and boundaries

This document is the navigational atlas for hardware and electronics engineering topics in EKTA. It provides domain headings, subdomain lists and concise scope descriptions. It is an index, not a claim that every topic has been researched, implemented, simulated, fabricated or physically validated.

Existing specialist authorities remain canonical:
- HES: integrated hardware and embedded engineering lifecycle, workbench and tool-adapter boundaries.
- EDPA: scientific foundations, circuit theory, digital logic and processor engineering.
- EID: evidence-led identification of components, modules and electronic assemblies.
- Semiconductor Atlas: semiconductor devices, integrated circuits, packages, markings and fabrication knowledge.
- PESA: power conversion, power supplies, magnetics, control and power verification.
- UEIL: laboratory environment, equipment and controlled execution.
- Robotics Manufacturing Factory: robotics, mechatronics and manufacturing workflows.
- BAIE: bus and interconnect architecture.

This index does not create a second component registry, master taxonomy, source namespace or parallel engineering runtime.

## 2. Hardware system classes

- **Electronic systems:** circuits and electronic assemblies that process, condition, store or transmit electrical signals.
- **Electrical systems:** power generation, conversion, distribution, protection, wiring and electrical installations.
- **Embedded systems:** dedicated computing systems integrated into products, machines and infrastructure.
- **Electromechanical systems:** systems combining electrical control with mechanical motion or force.
- **Instrumentation systems:** systems that sense, measure, acquire, condition and report physical quantities.
- **Power systems:** systems that generate, convert, store, distribute and manage electrical energy.
- **Communication systems:** wired and wireless systems for data, voice, timing and control exchange.
- **Computing hardware:** processors, memory, accelerators, buses, storage and computer platforms.
- **Industrial control systems:** controllers, drives, sensors, actuators, networks and operator interfaces.
- **Robotic systems:** mechanisms, actuators, sensing, control, computation and safety subsystems.

## 3. Scientific and engineering foundations

- **Electrical quantities and units:** charge, current, voltage, resistance, conductance, power and energy.
- **Circuit laws and network analysis:** Ohm's law, Kirchhoff laws, nodal analysis, mesh analysis and network theorems.
- **Electromagnetism:** electric and magnetic fields, induction, coupling, transmission and radiation.
- **Materials and components physics:** conductivity, dielectric behavior, magnetic properties, thermal properties and semiconductor behavior.
- **Signals and systems:** continuous/discrete signals, linear systems, convolution, frequency response and sampling.
- **Control theory:** feedback, stability, transient response, state-space models and controller design.
- **Thermal fundamentals:** conduction, convection, radiation, thermal resistance and transient heating.
- **Reliability and uncertainty:** tolerance, drift, noise, statistical variation, failure rates and measurement uncertainty.
- **Engineering mathematics:** complex numbers, differential equations, transforms, numerical methods and optimization.
- **Information and coding theory:** representation, quantization, error detection, error correction and data integrity.

## 4. Electronic component taxonomy

### 4.1 Passive components
- **Resistors:** fixed, variable, precision, shunt, current-sense and network resistors.
- **Capacitors:** ceramic, film, electrolytic, tantalum, polymer, safety and variable capacitors.
- **Inductors:** power inductors, RF inductors, chokes and coupled inductors.
- **Transformers:** power, pulse, isolation, audio and RF transformers.
- **Resonators:** crystals, ceramic resonators and SAW/BAW devices.

### 4.2 Semiconductor components
- **Diodes:** rectifier, switching, Schottky, Zener, TVS, PIN, photodiode and LED.
- **Transistors:** BJT, JFET, MOSFET, IGBT and wide-bandgap devices.
- **Thyristor family:** SCR, TRIAC, DIAC and related controlled switching devices.
- **Integrated circuits:** analog, digital, mixed-signal, power-management, interface and application-specific ICs.
- **Optoelectronics:** LED, laser diode, phototransistor, optocoupler and optical receiver.

### 4.3 Processing and programmable devices
- **Microcontrollers:** MCU cores, peripherals, timers, ADCs, communication interfaces and low-power variants.
- **Microprocessors and SoCs:** CPU subsystems, memory controllers, accelerators and peripheral fabrics.
- **DSPs and accelerators:** signal-processing, AI, graphics and application-specific acceleration devices.
- **Programmable logic:** CPLD, FPGA, configurable logic and programmable system-on-chip devices.
- **Memory devices:** SRAM, DRAM, ROM, EEPROM, NOR/NAND Flash, FRAM and MRAM.

### 4.4 Sensors and transducers
- **Environmental sensors:** temperature, humidity, pressure, gas, particulate and chemical sensors.
- **Motion sensors:** accelerometer, gyroscope, magnetometer, IMU and vibration sensor.
- **Position and proximity:** encoder, Hall sensor, inductive, capacitive, optical and ultrasonic sensors.
- **Optical sensors:** photodiode, ambient-light, color, time-of-flight and image sensors.
- **Force and process sensors:** load cell, strain gauge, flow, level, torque and pressure transducers.
- **Acoustic sensors:** microphones, ultrasonic transducers and contact pickups.

### 4.5 Electromechanical and interface components
- **Switching devices:** switches, buttons, relays, contactors and circuit breakers.
- **Actuators:** DC/AC motors, BLDC motors, stepper motors, servos, solenoids and piezo actuators.
- **Connection systems:** connectors, sockets, headers, terminal blocks, cable assemblies and harnesses.
- **Protection devices:** fuses, resettable fuses, MOV, TVS, ESD protectors and thermal cutoffs.
- **Human-machine interface:** displays, indicators, keypads, touch panels, speakers and haptic devices.

Component identity, manufacturer part numbers, ratings, package data and evidence must link to EID and the Semiconductor Atlas rather than be duplicated here.

## 5. Circuit engineering taxonomy

### 5.1 Foundational circuits
- Voltage and current dividers — establish reference or scaled electrical levels.
- Bias networks — establish operating points for active devices.
- Pull-up and pull-down networks — define default logic states.
- RC/RL networks — implement timing, filtering and transient shaping.
- Bridge and measurement networks — convert resistance or physical changes into measurable signals.

### 5.2 Analog circuits
- Amplifiers — increase signal voltage, current or power.
- Operational-amplifier circuits — implement gain, buffering, summing, integration and comparison.
- Active and passive filters — shape frequency response and reject unwanted components.
- Oscillators and waveform generators — generate periodic or defined waveforms.
- References and regulators — establish stable voltage or current references.
- Comparators and threshold detectors — convert analog levels into switching decisions.
- Low-noise and precision circuits — control offset, noise, drift and error budgets.

### 5.3 Digital logic circuits
- Combinational logic — implement Boolean functions without stored state.
- Sequential logic — implement state, memory and clocked behavior.
- Counters and timers — represent events, intervals and timing sequences.
- State machines — implement defined control and protocol sequences.
- Memory interfaces — connect processors and external storage.
- Clock and reset networks — distribute timing and establish deterministic startup.
- Level shifting and isolation — bridge voltage domains and electrical boundaries.

### 5.4 Mixed-signal circuits
- ADC front ends — condition and sample analog signals.
- DAC output stages — reconstruct analog levels from digital data.
- Clock generation and synchronization — provide low-jitter timing references.
- Sensor signal conditioning — amplify, filter, linearize and protect sensor outputs.
- Data acquisition chains — combine sensors, analog front ends, converters and processors.

### 5.5 Power and conversion circuits
- Rectifiers and input protection — convert or protect incoming power.
- Linear regulators — provide regulated output with dissipative conversion.
- DC-DC converters — perform switched voltage conversion.
- AC-DC and DC-AC converters — interface AC and DC power domains.
- Battery chargers and BMS circuits — manage charging, protection and battery state.
- Motor drives — control torque, speed, direction and braking.
- Power factor correction — shape input current and improve power quality.

Detailed topology design and safety procedures are owned by PESA.

### 5.6 RF, communication and high-speed circuits
- RF front ends — amplify, filter, mix and condition radio-frequency signals.
- Impedance matching networks — transfer power and control reflections.
- Oscillators, PLLs and synthesizers — generate and control frequency.
- Antenna feed and matching circuits — interface RF electronics with antennas.
- Differential signaling — transmit signals using balanced pairs.
- High-speed interfaces — manage timing, loss, crosstalk and signal integrity.

### 5.7 Protection and safety circuits
- Overcurrent and short-circuit protection — limit fault current.
- Overvoltage and transient protection — contain voltage excursions.
- Reverse-polarity protection — prevent damage from incorrect supply orientation.
- Thermal protection — respond to unsafe temperature.
- Galvanic isolation — separate electrical domains.
- ESD and surge protection — reduce damage from electrostatic and transient events.
- Interlock and emergency-stop circuits — establish controlled safety states.

## 6. PCB and electronic assembly engineering

- **Schematic capture:** represent components, nets, hierarchy and electrical intent.
- **Library engineering:** maintain symbols, footprints, 3D models and metadata.
- **Constraint definition:** specify electrical, mechanical, thermal and manufacturing rules.
- **Stack-up engineering:** define layer count, materials, thickness and impedance targets.
- **Placement engineering:** optimize signal paths, thermal behavior, access and assembly.
- **Routing engineering:** route nets, differential pairs, clocks and power distribution.
- **Signal integrity:** evaluate reflections, crosstalk, timing and transmission-line effects.
- **Power integrity:** evaluate impedance, decoupling, return paths and voltage drop.
- **Thermal design:** manage component dissipation, copper area, vias and cooling.
- **Design-rule checking:** detect electrical and geometric rule violations.
- **DFM/DFA/DFT:** prepare design for fabrication, assembly and test.
- **Manufacturing outputs:** generate Gerber/ODB++, drill, BOM, pick-and-place and assembly data.
- **Assembly processes:** SMT, through-hole, reflow, wave soldering and selective soldering.
- **Inspection:** visual inspection, AOI, X-ray, electrical test and functional test.
- **Revision management:** trace board revision, component substitutions, ECO and as-built records.

## 7. Embedded computing and firmware

- **MCU platforms:** peripheral-oriented microcontroller systems.
- **MPU/SBC platforms:** operating-system-capable embedded computers.
- **FPGA platforms:** configurable digital hardware and hardware acceleration.
- **Boot and startup:** reset, boot ROM, bootloader, memory initialization and secure boot.
- **Firmware architecture:** modules, drivers, services, state machines and configuration.
- **HAL and BSP:** hardware abstraction and board support.
- **RTOS:** tasks, scheduling, synchronization, timers and inter-task communication.
- **Embedded Linux:** kernel, device tree, drivers, root filesystem and system services.
- **Debug and trace:** JTAG, SWD, UART logs, trace and crash analysis.
- **Update and recovery:** firmware packaging, versioning, rollback and OTA procedures.
- **Resource management:** memory, CPU time, power, watchdog and fault containment.

## 8. Interfaces, buses and communication

- **Board-level serial interfaces:** UART, SPI, I²C, I²S and 1-Wire.
- **Differential and industrial links:** RS-232, RS-485, CAN and CAN FD.
- **Computer interfaces:** USB, PCI Express, SATA and storage interconnects.
- **Display and camera links:** HDMI, DisplayPort, MIPI DSI and CSI.
- **Network interfaces:** Ethernet and industrial Ethernet.
- **Wireless interfaces:** Wi-Fi, Bluetooth/BLE, Zigbee, Thread, NFC and RFID.
- **Long-range low-power links:** LoRa and LoRaWAN.
- **Industrial protocols:** Modbus, CANopen, EtherCAT and OPC UA at their appropriate layers.
- **On-chip interconnects:** memory buses, AXI, AHB, APB and NoC fabrics.

Use BAIE for bus architecture and keep electrical power distribution distinct from data signaling.

## 9. Power, energy and electrical infrastructure

- **Power sources:** mains, batteries, solar, generators and laboratory supplies.
- **Conversion:** AC/DC, DC/DC, DC/AC and AC/AC.
- **Storage:** battery chemistries, supercapacitors and hybrid storage.
- **Battery management:** cell monitoring, balancing, protection and state estimation.
- **Distribution:** DC buses, AC distribution, protection coordination and connectors.
- **Power quality:** ripple, harmonics, transients, grounding and power factor.
- **Thermal and efficiency analysis:** losses, derating, heat paths and efficiency maps.
- **Backup systems:** UPS, redundant supplies and power-fail handling.
- **Energy monitoring:** metering, logging, load profiles and optimization.

Detailed power-conversion design is linked to PESA; electrical installation and mains work require qualified review and applicable safety procedures.

## 10. Mechanical, thermal and electromechanical integration

- Enclosure and chassis design — mechanical protection and packaging.
- PCB mounting and tolerancing — mechanical fit and serviceability.
- Heat sinks and thermal interfaces — heat transfer from components to ambient.
- Fans, ducts and liquid cooling — active thermal management.
- Cable harnesses and strain relief — reliable electrical interconnection.
- Motors and transmission — motion generation and mechanical power transfer.
- Gears, bearings and linkages — mechanical transmission and support.
- Sealing and ingress protection — protection against dust, water and contaminants.
- Vibration and shock — mechanical durability and connector retention.
- Serviceability — access, modular replacement and repair.

## 11. Measurement, laboratory and test equipment

- **Electrical measurement:** digital multimeter, LCR meter, insulation tester and clamp meter.
- **Waveform measurement:** oscilloscope, differential probe and current probe.
- **Signal generation:** function generator, arbitrary waveform generator and RF generator.
- **Frequency analysis:** spectrum analyzer, network analyzer and frequency counter.
- **Power analysis:** electronic load, power analyzer and programmable supply.
- **Digital debugging:** logic analyzer, protocol analyzer and JTAG/SWD debugger.
- **Thermal inspection:** thermocouple, thermal camera and temperature logger.
- **Assembly and rework:** soldering station, hot-air station, preheater and microscope.
- **PCB test:** ICT fixture, flying probe, boundary scan and functional test fixture.
- **Calibration:** traceable references, calibration fixtures and uncertainty records.
- **Safety equipment:** ESD controls, isolation equipment, current limiting and protective equipment.

UEIL owns laboratory deployment and equipment execution boundaries.

## 12. Simulation, modeling and engineering analysis

- **SPICE simulation:** DC operating point, AC sweep, transient and noise analysis.
- **Digital simulation:** logic behavior, timing and HDL verification.
- **Mixed-signal simulation:** interaction between analog and digital blocks.
- **EM and RF simulation:** fields, antennas, transmission lines and coupling.
- **Thermal simulation:** steady-state and transient thermal behavior.
- **Mechanical simulation:** structural stress, vibration and motion.
- **Control simulation:** plant models, controllers and stability.
- **Power simulation:** switching behavior, losses and control loops.
- **Co-simulation:** coordinated electrical, mechanical, firmware and system models.
- **Digital twin:** revision-linked expected behavior, simulation and measured behavior.

Simulation results are models under declared assumptions; they are not physical measurement evidence.

## 13. Manufacturing, fabrication and repair

- PCB fabrication — bare-board manufacturing and inspection.
- Electronic assembly — component placement, soldering and rework.
- Cable and harness production — wiring, crimping, labeling and continuity.
- Mechanical fabrication — CNC, sheet metal, additive manufacturing and enclosure production.
- Test fixture manufacturing — jigs, adapters and functional test hardware.
- Failure analysis — symptom capture, fault isolation and root-cause analysis.
- Repair and refurbishment — component replacement, rework and post-repair verification.
- Obsolescence management — lifecycle monitoring, alternate parts and redesign.
- Production engineering — process definition, work instructions and yield monitoring.
- Quality management — inspection plans, nonconformance and corrective action.

## 14. Hardware engineering lifecycle workflows

| Workflow ID | Workflow | Description |
|---|---|---|
| HW-WF-001 | Requirements Definition | Convert product needs into measurable electrical, mechanical, thermal, interface and safety requirements. |
| HW-WF-002 | System Architecture | Partition the product into hardware blocks, interfaces, power domains and operating modes. |
| HW-WF-003 | Component Research | Identify candidate parts, datasheets, lifecycle, ratings, availability and provenance. |
| HW-WF-004 | Component Selection | Compare candidates against electrical, thermal, mechanical, supply and cost constraints. |
| HW-WF-005 | Circuit Design | Derive circuit topology, calculations, operating points, margins and protection. |
| HW-WF-006 | Circuit Simulation | Model nominal, boundary, transient and fault conditions before fabrication. |
| HW-WF-007 | Schematic Review | Check connectivity, ratings, pin mapping, interfaces and design assumptions. |
| HW-WF-008 | PCB Design | Define libraries, stack-up, placement, routing, constraints and manufacturing outputs. |
| HW-WF-009 | PCB Design Review | Evaluate ERC/DRC, SI/PI, thermal, EMC, DFM, DFA and DFT risks. |
| HW-WF-010 | Prototype Planning | Define revision, BOM, fabrication data, assembly method, tools and acceptance tests. |
| HW-WF-011 | Prototype Assembly | Fabricate and assemble the controlled prototype revision. |
| HW-WF-012 | Hardware Bring-up | Perform staged, current-limited power-up and verify rails, clocks, reset and interfaces. |
| HW-WF-013 | Firmware Build | Resolve toolchain, dependencies, target profile, configuration and reproducible build artifacts. |
| HW-WF-014 | Firmware Debug | Inspect startup, peripheral behavior, timing, memory and fault conditions. |
| HW-WF-015 | Interface Verification | Test electrical and protocol compatibility across connected devices. |
| HW-WF-016 | Measurement and Calibration | Capture measurements with instrument, calibration, conditions and uncertainty metadata. |
| HW-WF-017 | Fault Diagnosis | Reproduce symptoms, isolate fault domains, test hypotheses and record root cause. |
| HW-WF-018 | Repair and Rework | Execute controlled repair, inspect workmanship and repeat affected verification tests. |
| HW-WF-019 | Environmental and Reliability Test | Evaluate temperature, vibration, humidity, endurance and lifecycle risks as applicable. |
| HW-WF-020 | EMC/EMI Assessment | Evaluate emissions, immunity, grounding, shielding and coupling risks. |
| HW-WF-021 | Safety Assessment | Review shock, fire, energy, thermal, mechanical and operational hazards. |
| HW-WF-022 | Design Transfer | Release controlled BOM, drawings, firmware, test instructions and manufacturing package. |
| HW-WF-023 | Production Verification | Check incoming parts, process capability, assembly quality and functional yield. |
| HW-WF-024 | Change and Revision Control | Trace ECOs, substitutions, firmware compatibility and requalification impact. |
| HW-WF-025 | Lifecycle and Obsolescence | Monitor supply status, alternate parts, repairability and end-of-life transition. |
| HW-WF-026 | Decommissioning and Recycling | Safely discharge, separate, document and route materials for reuse or recycling. |

### 14.1 Standard workflow stages

1. Define requirements and acceptance criteria.
2. Establish system architecture and interfaces.
3. Research sources and select components.
4. Calculate and design circuits.
5. Simulate and review design constraints.
6. Produce schematic, PCB and manufacturing data.
7. Plan and assemble a controlled prototype.
8. Perform staged bring-up and firmware integration.
9. Measure, debug and verify against requirements.
10. Correct deviations and repeat affected tests.
11. Release controlled manufacturing and maintenance records.
12. Monitor field behavior, revisions and obsolescence.

## 15. Verification and evidence categories

- **Document review:** inspect requirements, datasheets, drawings and source provenance.
- **Analytical verification:** check calculations, tolerances, ratings and margins.
- **Simulation verification:** compare modeled behavior against defined expectations.
- **Static design checks:** ERC, DRC, lint, timing and structural checks.
- **Firmware verification:** compile, unit test, integration test and static analysis.
- **Bench verification:** measure electrical behavior using identified calibrated instruments.
- **Environmental verification:** evaluate declared environmental operating limits.
- **System validation:** demonstrate intended use under documented conditions.
- **Production acceptance:** verify the released manufacturing configuration.
- **Field validation:** assess reliability and behavior in the operational environment.

Every result records revision, method, environment, instruments, calibration, inputs, outputs, deviations and evidence references. Use PASS, FAIL, NOT_RUN or BLOCKED only when the corresponding evidence supports the state.

## 16. Software and toolchain categories

### 16.1 EDA and PCB
- KiCad — open-source schematic and PCB design.
- LibrePCB — open-source electronics design automation.
- Horizon EDA — open-source electronic design workflow.
- EasyEDA — hosted and desktop-oriented EDA environment.
- Altium Designer — commercial PCB design platform.

### 16.2 Circuit and system simulation
- ngspice — open-source SPICE simulator.
- Xyce — parallel circuit simulator.
- Qucs-S — circuit simulation environment with multiple backends.
- LTspice — circuit simulation application.
- Verilator — compiled Verilog/SystemVerilog simulation and lint.
- GHDL — VHDL analysis and simulation.
- Renode — embedded platform simulation.
- QEMU — machine and processor emulation.

### 16.3 Embedded development
- GCC and LLVM/Clang — compiler toolchains.
- PlatformIO — embedded project and toolchain orchestration.
- Arduino CLI — command-line board, library and build management.
- ESP-IDF — Espressif development framework.
- Zephyr RTOS — embedded operating system and device ecosystem.
- OpenOCD — on-chip debugging and programming infrastructure.
- Open On-Chip Debugger frontends and vendor IDEs — target-specific debug workflows.

### 16.4 Mechanical and manufacturing
- FreeCAD — open-source parametric CAD.
- OpenSCAD — script-based solid modeling.
- SolveSpace — parametric 2D/3D CAD.
- OpenCAMLib — CAM geometry and toolpath algorithms.
- PrusaSlicer and OrcaSlicer — additive manufacturing preparation.
- FreeCAD Path and external CAM tools — machining preparation, subject to machine-specific validation.

### 16.5 Analysis and documentation
- Python, NumPy and SciPy — numerical analysis and automation.
- Jupyter — reproducible computational notebooks.
- GNU Octave — numerical computing.
- Git — revision and change history.
- Markdown, CSV, JSON, YAML and XML — structured engineering records.
- Graphviz and Mermaid — architecture and workflow diagrams.

Tool names are discovery entries, not claims of installation, license approval, adapter support or compatibility. Each integration requires version, platform, license, interface and evidence review.

## 17. Standards and regulatory topic groups

- Electrical safety and protection.
- Measurement and calibration.
- PCB design and assembly.
- EMC and radio equipment.
- Functional safety and risk management.
- Environmental and ingress protection.
- Battery and energy-storage safety.
- Industrial control and communication.
- Semiconductor qualification and reliability.
- Quality management and manufacturing traceability.
- RoHS, REACH, WEEE and material compliance.
- Product conformity and market-specific regulatory obligations.

Standards must be referenced by exact designation, edition, publication date, scope and official source. This index does not reproduce paywalled standards or establish product conformity.

## 18. Hardware project record structure

A hardware project record should identify:
- Product purpose and use environment.
- Requirements and acceptance criteria.
- System block diagram and interface definitions.
- Electrical, mechanical and thermal constraints.
- Component list and canonical EID references.
- Schematics, PCB revision and source project files.
- BOM, approved alternatives and procurement state.
- Firmware source, toolchain and build manifest.
- Simulation models, assumptions and result records.
- Prototype and assembly revision.
- Test plan, instrument list and calibration status.
- Measurement data, uncertainty and deviations.
- Safety assessment and approval record.
- Manufacturing package and change history.
- Maintenance, repair and end-of-life plan.

## 19. Safety and execution boundaries

- Mains voltage, high voltage, high current, batteries, stored energy, RF power, lasers and thermal processes require hazard-specific controls.
- Simulation, documentation and visual inspection do not establish physical safety.
- Physical energization, programming, flashing, calibration, destructive writes and actuator movement require explicit authorization and a reviewed procedure.
- Unknown components, unidentified pinouts and unverified ratings remain quarantined from powered testing.
- Isolation, current limiting, discharge verification, ESD controls and appropriate protective equipment are selected by the specific hazard analysis.
- No workflow entry grants permission to execute a physical action.

## 20. Integration map

| Existing EKTA authority | Relationship |
|---|---|
| HES | Owns integrated hardware lifecycle, engineering workbench and replaceable tool adapters. |
| EDPA | Owns scientific foundations, circuit theory, digital logic and processor engineering. |
| EID | Owns evidence-led component and module identification. |
| Semiconductor Atlas | Owns semiconductor device and integrated-circuit knowledge. |
| PESA | Owns detailed power conversion and supply engineering. |
| BAIE | Owns bus and interconnect architecture. |
| UEIL | Owns laboratory environment, equipment and execution boundaries. |
| Robotics Manufacturing Factory | Owns robotics, mechatronics and manufacturing-specific knowledge. |
| EKTA Studio | Provides the shared workbench and adapter integration model. |
| Evidence and provenance registries | Own source lineage, claims, measurements and verification records. |

## 21. Suggested navigation structure

- Foundations and system classification
- Component taxonomy and identification
- Circuit theory and circuit families
- PCB and electronic assembly
- Embedded computing and firmware
- Interfaces, buses and communications
- Power and energy systems
- Mechanical and thermal integration
- Laboratory equipment and instrumentation
- Simulation and modeling
- Manufacturing, fabrication and repair
- Engineering lifecycle workflows
- Verification, safety and compliance
- Software and toolchain catalog
- Project records, evidence and provenance

## 22. Maturity and completion criteria

Current maturity: **DOCUMENTED — taxonomy and workflow index**.

This release provides a structured topic and workflow inventory. It does not claim:
- exhaustive coverage of every component, circuit family or standard;
- independent technical review of every listed tool;
- installation or compatibility testing of software;
- circuit simulation, PCB fabrication or firmware execution;
- physical laboratory measurements or product validation;
- regulatory certification or production readiness.

Expansion should proceed by adding source-backed topic records, verified tool profiles, reusable engineering templates and testable workflow contracts while preserving the existing EKTA authorities and identifiers.
