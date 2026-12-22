# 05 — System design and verification

## Requirements and architecture
Functional/non-functional requirements, operating environment and interface contracts; power, thermal, timing, mechanical, EMC, safety, cost, lifecycle and manufacturing constraints; architecture alternatives, trade studies, failure modes and decision records; traceability from requirement to design, implementation, test and evidence.

## Modeling and simulation
SPICE circuit simulation and compact device models; behavioral, mixed-signal and co-simulation; HDL simulation, formal verification and hardware emulation; system/control models and numerical solvers; thermal, electromagnetic, mechanical and multiphysics simulation. Record tool/version, model revision, configuration, input hash, environment, seed, solver options, outputs and limitations.

## EDA and physical implementation
Schematic capture, symbols/footprints, netlists and constraints; PCB stack-up, impedance, placement, routing, planes, vias and thermal relief; ERC, DRC, SI/PI, thermal, DFM, DFA and DFT; BOM, fabrication outputs, assembly drawings and revision control; IC RTL, synthesis, floorplanning, placement, clock tree, routing, extraction and signoff. Tool integrations belong to HES and require version-specific evidence.

## Firmware and embedded integration
Bootloaders, startup, HAL, drivers, interrupts, timers, DMA and peripherals; bare-metal, RTOS and embedded Linux; BSP, device trees, linker scripts, memory maps, secure boot, debug, trace, update and recovery; hardware/software co-design and interface verification.

## Instrumentation and measurement
DMM, oscilloscope, logic analyzer, function generator, power analyzer, electronic load, LCR meter, spectrum analyzer, VNA and protocol analyzer; probe loading, bandwidth, sample rate, aliasing, grounding, isolation and common-mode limits; calibration, traceability, uncertainty, repeatability and reproducibility; fixtures, test points and equipment configuration.

## Verification levels
Static analysis/lint; unit, module, integration and system tests; RTL simulation, assertions, coverage and formal checks; SIL, PIL, HIL and physical bench tests; environmental, EMC, thermal, vibration, endurance and reliability tests; production test, boundary scan, ICT, functional test and field diagnostics. Never conflate simulation, emulation, HIL and physical validation.

## Reliability and failure analysis
FMEA/FMECA, fault trees, derating and reliability prediction; thermal cycling, humidity, vibration, shock, corrosion and aging; ESD/EOS, latch-up, electromigration, package failure and solder fatigue; root-cause analysis, microscopy, X-ray, thermal imaging and curve tracing; repairability, substitution, obsolescence and reuse.

## Safety and controlled execution
Physical operations default to read-only inspection. Explicit authorization and reviewed procedures are required before energizing, flashing, programming, desoldering, high-voltage work, RF transmission or destructive testing. Record device identity, supply limits, isolation, protective equipment, stop conditions and post-action verification. Do not energize unknown devices based on visual guesses.

## Reproducible evidence package
Requirements and architecture revision; source/toolchain/dependency versions; schematic/netlist/PCB/RTL and constraints; simulation manifests/results; build logs and firmware hashes; test procedures, instrument IDs and calibration; raw measurements, calculations, uncertainty and deviations; decisions, unresolved risks and maturity state.
