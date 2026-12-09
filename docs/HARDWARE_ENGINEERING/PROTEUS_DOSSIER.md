# Proteus Design Suite — Initial Ecosystem Dossier

**Status:** RESEARCHED (public documentation review, limited scope)  
**Date:** 2026-12-09  
**Target:** Labcenter Proteus Design Suite, Proteus VSM, VSM Studio, ISIS and ARES

## 1. Evidence-backed overview

Labcenter's official documentation describes Proteus VSM as a mixed-mode circuit simulator based on SPICE3F5 with animated component models. It supports interactive simulation and graph-based simulation. The documented workflow includes virtual instruments, generators, probes, measurement, analysis modes and a simulation log.

Proteus also provides microcontroller simulation. Official documentation describes firmware running on an MCU model while interacting with analog/digital circuitry and peripheral models in the schematic. VSM Studio is an IDE supplied with Proteus; it detects/configures supported compilers, applies successful firmware builds to the schematic MCU and synchronizes debugging operations such as breakpoints and single stepping with the circuit simulation.

The official documentation also describes:
- ISIS schematic capture and design verification.
- ARES PCB layout.
- VSM Studio firmware development and debugging.
- EasyHDL script blocks and scriptable generators.
- SPICE model attachment and use of manufacturer models.
- Virtual instruments such as oscilloscope, logic analyzer, signal generator, meters and protocol debuggers.
- Model types, mixed-mode interfaces, partitioning, temperature modeling, convergence and simulation diagnostics.

## 2. Architectural decomposition (documented product concepts)

- **Design-entry layer:** schematic capture, library parts, multi-sheet/hierarchical design and verification.
- **Simulation layer:** analog, digital and mixed-mode engine; interactive and graph-based analysis; SPICE models and animated models.
- **Embedded co-simulation:** processor models, peripheral models, firmware loading, breakpoints and synchronized debug.
- **PCB layer:** ARES layout, 3D visualization and manufacturing-oriented design workflows.
- **IDE/toolchain layer:** VSM Studio, compiler detection/configuration, firmware build and debug integration.
- **Instrumentation layer:** virtual instruments, signal generators, probes, protocol analyzers and simulation logs.

## 3. Candidate EKTA integration

Proteus has a potentially valuable role as a simulation and firmware co-simulation engine. HES should treat it as a separate execution engine, not as the canonical repository for all circuit data.

Suggested stages:
1. Detect product installation/version and identify licensed modules.
2. Inspect project metadata through documented or verified mechanisms.
3. Prefer official exports and documented netlist/model interfaces.
4. Run a simulation only through a supported, reproducible workflow.
5. Ingest logs, measurements, model provenance and exported result artifacts.
6. Keep simulation outcomes distinct from physical test outcomes.

## 4. API and automation status

Official documentation found in this pass documents EasyHDL scripts, scriptable generators, SPICE model integration and VSM Studio's firmware/debug interaction. This review did **not** establish a supported general-purpose public automation API or official headless command-line contract for arbitrary project creation, simulation execution and result extraction.

Therefore:
- Do not claim “no API exists”; the current finding is **no general public automation API verified in the sources reviewed**.
- GUI automation, keyboard shortcuts or third-party MCP projects are not equivalent to a stable vendor-supported API.
- Any community parser or automation tool must be separately audited for license, format stability, security and compatibility.
- If no supported automation surface exists, an explicit manual handoff/native UI workflow is preferable to fragile hidden automation.

## 5. Reproducibility requirements

Every simulation record should capture:
- Proteus product/version/edition and licensed module availability.
- Native project revision and file hashes.
- Device model and peripheral model identities/versions.
- SPICE model source and license.
- Firmware source revision and compiler/toolchain version.
- Analysis type, solver settings, timestep, tolerances and initial conditions.
- Environmental assumptions, warnings and convergence status.
- Result files, log, screenshots where useful, and reviewer.

## 6. Licensing and safety

- Do not redistribute Proteus binaries, proprietary libraries, models or documentation beyond allowed terms.
- Confirm the product license and module entitlements before automation.
- A simulator's model fidelity is bounded by its models and assumptions.
- A simulation pass is not physical verification; high-energy, mains, battery and power electronics require separate safety engineering and qualified review.

## 7. Open questions / NOT RUN

- Exact Proteus version, edition and licensed module baseline not selected.
- No local installation or project fixture available.
- No VSM simulation executed.
- No firmware toolchain integration tested.
- No official general automation API verified in this research pass.
- No native project format compatibility study performed.
- No license review completed.

## 8. Primary sources

- Official Proteus documentation contents: https://www.labcenter.com/documentation-contents/
- Proteus VSM overview: https://www.labcenter.com/documentation/mergedProjects/VSM%20Simulation%20Manual/INTRODUCTION/About_VSM.htm
- VSM documentation overview: https://www.labcenter.com/documentation/mergedProjects/VSM%20Simulation%20Manual/INTRODUCTION/About_the_Documentation.htm
- VSM Studio overview: https://www.labcenter.com/documentation/mergedProjects/VSM%20Studio/Content/Introduction.htm
- Official scripting documentation: https://www.labcenter.com/documentation/mergedProjects/Schematic%20Capture%20Manual/OBJECT_SPECIFICS/Scripts.htm
- Product overview PDF: https://www.labcenter.com/downloads/proteusVsm.pdf

The source register records the reviewed claims and their scope.


## 8. Additional official-source findings — 2026-12-09

Labcenter's current documentation gives a stronger integration picture than the initial pass:
- Proteus VSM is described as mixed-mode simulation based on Berkeley SPICE3F5, with animated component models and microprocessor models; it supports interactive and graph-based simulation.
- VSM Studio is included with Proteus 8 and integrates firmware compilation/debugging with the schematic simulation. A successful build can automatically apply firmware to the MCU component; breakpoints and single-step debugging synchronize the source IDE and simulation.
- Official VSM Studio compiler documentation lists Arduino CLI (Proteus) as an included toolchain for Arduino projects, and documents MicroPython/Python toolchains for selected embedded targets.
- Cortex-M models can expose a GDB Remote Serial Protocol server on localhost (documented port 3333) for external GDB-compatible IDE workflows. This is a documented debug bridge, not evidence of a general Proteus automation API.
- Proteus project documentation describes firmware files embedded in the project or stored externally, which matters for portable project packaging and source-control strategy.

**Integration consequence:** model Proteus as a coupled schematic + simulation + firmware/debug environment. The first adapter should inspect project metadata and ingest exported logs/results; do not assume headless batch simulation or a general public automation API until independently verified for the target version/license.

Primary-source additions:
- Proteus VSM architecture and SPICE3F5: https://www.labcenter.com/documentation/mergedProjects/VSM%20Simulation%20Manual/INTRODUCTION/About_VSM.htm
- VSM Studio integration and compiler workflows: https://www.labcenter.com/documentation/mergedProjects/VSM%20Studio/Content/Introduction.htm
- Supported compilers, Arduino CLI (Proteus) and Python toolchains: https://www.labcenter.com/documentation/mergedProjects/VSM%20Studio/Content/Compilers.htm
- GDB remote debugging and test/debug facilities: https://www.labcenter.com/documentation/mergedProjects/VSM%20Studio/Content/Testing_and_Debugging.htm
- Product overview: https://www.labcenter.com/simulation/
