# Toolchain Landscape — Electronics and Robotics

**Status:** RESEARCHED at documentation-discovery level; no tools installed or executed in this task.

## 1. Electronics design and simulation

| Tool | Primary role | EKTA integration candidate | Boundary |
|---|---|---|---|
| KiCad | Open-source schematic capture, PCB layout, Gerber and manufacturing outputs | Project inspection, library metadata, ERC/DRC result ingestion, manufacturing artifact manifest | Preserve native project files; pin version and library provenance |
| ngspice | Open-source SPICE circuit simulator | Netlist runner, model/library manifest, simulation-result ingestion | Model convergence and fidelity must be reported; simulation is not physical validation |
| Qucs-S | Circuit schematic and simulation front end | Interchangeable simulator adapter | Verify simulator backend and supported analyses |
| LibrePCB | Open-source EDA | Alternate schematic/PCB project adapter | Evaluate ecosystem maturity and interchange limitations |
| OpenROAD / OpenLane | Digital ASIC implementation flows | Digital hardware implementation research | Not a replacement for board-level PCB EDA |

## 2. Embedded firmware and device platforms

| Tool/platform | Primary role | EKTA integration candidate | Boundary |
|---|---|---|---|
| Arduino CLI | Board/core/library management, compile and upload | Deterministic CLI adapter with separate build and flash capabilities | Pin core/compiler/dependencies; upload requires explicit device approval |
| PlatformIO | Embedded build, debug, unit testing and static analysis | Build/test adapter and dependency manifest | Platform/package availability and reproducibility require validation |
| Zephyr RTOS | Embedded RTOS, drivers, Devicetree, board support and services | Read-only board/driver inventory and firmware build adapter | Versioned release contracts; hardware porting is target-specific |
| ESP-IDF | Espressif native SDK and build system | ESP32-specific build, flash and monitor adapter | Exact SoC, module, board and IDF version must be explicit |
| STM32Cube ecosystem | MCU configuration, HAL/LL, code generation and debug | STM32 profile and build adapter | Vendor tool/license/version boundaries |
| FreeRTOS | Real-time kernel for MCUs | RTOS knowledge and integration profile | Kernel alone does not provide complete board support or safety certification |
| Raspberry Pi OS/Linux | SBC operating system and edge compute | Device inventory, package and service management, GPIO/bus adapter | GPIO and peripheral electrical limits are model-specific |

## 3. Robotics and mechatronics

| Tool | Primary role | EKTA integration candidate | Boundary |
|---|---|---|---|
| ROS 2 | Robot middleware, communication, lifecycle, tooling | Package/interface registry and deployment manifests | Distribution, RMW and DDS configuration are versioned |
| ros2_control | Hardware abstraction, controllers and command/state interfaces | Hardware component adapter contract | Read/write interfaces can actuate hardware; enforce explicit authorization |
| Gazebo | Robot and environment simulation | Simulation scenario adapter and model metadata | Simulated sensors/physics do not prove physical performance |
| Webots | Robot simulation | Cross-simulator model and scenario references | Model and controller compatibility need per-version testing |
| MoveIt 2 | Motion planning/manipulation | Planning pipeline and robot-description integration | Safety and collision models require calibration and physical validation |
| OpenCV | Computer vision and image processing | Perception pipeline adapter | Dataset, calibration, latency and model accuracy must be measured |
| micro-ROS | ROS 2 concepts on constrained embedded systems | MCU-to-ROS communication adapter | Transport, memory and real-time constraints are deployment-specific |
| Open Robotic / ros-industrial | Community robotics packages and industrial integrations | Repository discovery and reusable package index | Project governance, license and maintenance status must be checked |

## 4. Integration architecture proposal

Use replaceable, capability-declared adapters rather than embedding tool-specific assumptions in EKTA core.

Minimum adapter metadata:
- adapter ID, version, maintainer and license;
- tool name, version range, host OS/architecture;
- input/output artifact formats;
- required executables, SDKs and dependencies;
- capability flags: DISCOVER, INSPECT, BUILD, SIMULATE, FLASH, ACTUATE, MEASURE;
- permissions and risk class for each capability;
- timeout, cancellation, logs and exit-code semantics;
- deterministic input manifest and content hashes;
- result schema, provenance and evidence state;
- hardware target allowlist and safe-state prerequisites.

Default policy:
- DISCOVER and INSPECT are read-only.
- BUILD and SIMULATE operate on isolated workspaces.
- FLASH, ACTUATE, CALIBRATE and destructive device operations are disabled by default and require explicit per-target authorization.
- No physical output is enabled by merely loading a project, opening a serial port or starting a simulation.
- All tool invocations record command, version, environment, inputs, outputs, exit status and log references.

## 5. High-value cross-domain insight

A practical engineering workbench should unify the lifecycle and evidence graph, not force all disciplines into one giant editor:

`Requirement → System Architecture → Component/BOM → Schematic/Mechanical CAD → Simulation → PCB/Fabrication → Firmware → Integration → Test/Measurement → Verification → Maintenance`

Each stage should produce typed artifacts linked by stable identifiers. The same component identity can appear in a schematic, BOM, PCB footprint, firmware driver, robot URDF and digital twin while remaining one canonical component record.

## 6. Candidate implementation sequence

1. Read-only source and project inventory for KiCad, Arduino CLI, PlatformIO, Zephyr and ROS 2.
2. Typed project manifests and provenance records.
3. Offline validation of BOM, pin maps, bus compatibility and electrical constraints.
4. Reproducible build and simulation adapters in isolated workspaces.
5. Result ingestion and traceability to requirements.
6. Human-approved flashing and physical test adapters only after safety design and target-specific validation.

## 7. Verification status

- Documentation/source discovery: RESEARCHED.
- Installation, compatibility matrix, build, simulation and hardware tests: NOT_RUN.
- Electrical safety certification, robot functional-safety validation and physical performance: NOT_RUN.
