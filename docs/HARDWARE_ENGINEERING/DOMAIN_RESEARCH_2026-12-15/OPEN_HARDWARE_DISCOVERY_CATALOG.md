# Open Hardware Discovery Catalog

**Status:** Discovery index, not a set of EKTA-validated designs.  
**Rule:** Each candidate must pass project-specific license, completeness, revision, safety and reproducibility review before adoption.

## 1. Discovery directories

| Source | Coverage | Use |
|---|---|---|
| OSHWA Certified Projects Directory — https://certification.oshwa.org/directory.html | Certified electronics, science, education, robotics, 3D printing, space, environmental and arts projects | Find projects with declared licensing and public documentation |
| CERN Open Hardware Repository — https://ohwr.org/ | Scientific and accelerator-control hardware, instrumentation, timing, FPGA and distributed I/O | High-quality industrial/scientific hardware architecture discovery |
| OSHWA Best Practices — https://oshwa.org/resources/sharing-best-practices/ | Project release completeness, design files, BOM, firmware, instructions and collaboration | EKTA project publication checklist |
| Open Hardware Community — https://openhardware.science/ | Open science hardware community and resources | Laboratory and research instrumentation discovery |
| HardwareX — https://www.sciencedirect.com/journal/hardwarex | Open-source scientific hardware papers | Peer-reviewed design candidates; inspect article and artifact license individually |
| Open Source Ecology directory — https://wiki.opensourceecology.org/wiki/Open_Source_Hardware_Directory | Aggregated open hardware directories | Broad discovery only; follow upstream sources |
| ROS Index — https://index.ros.org/ | ROS packages and robotics software ecosystem | Find robot drivers, controllers, simulation and application packages |
| GitHub topic: robotics — https://github.com/topics/robotics | Repositories tagged robotics | Candidate code and design discovery; topic tags are not quality signals |
| GitHub topic: kicad — https://github.com/topics/kicad | KiCad projects and libraries | Candidate PCB source discovery |
| GitHub topic: zephyr — https://github.com/topics/zephyr | Zephyr applications and boards | Embedded firmware discovery |

## 2. CERN Open Hardware Repository candidate themes

The repository landing page surfaces projects and hardware themes including:
- White Rabbit — precise synchronization and timing for distributed systems.
- Distributed I/O Tier — modular custom electronics for CERN control systems.
- FMC PCIe carrier and VME FMC carrier boards.
- White Rabbit Switch — open hardware Ethernet switching.
- ADC and function-generator controller hardware.
- CernFIP — deterministic fieldbus technology.

These are discovery leads only. Before indexing a specific design, fetch its project page, repository, exact revision, license, editable source files, BOM, build instructions, test evidence and maintenance status.

## 3. OSHWA project candidate themes

The directory supports project-type filtering for Electronics, Science, Education, Robotics, 3D Printing, Space, Environmental and Arts. Candidate discovery should query by function rather than merely popularity:
- measurement and data acquisition;
- motor control and motion systems;
- educational robotics;
- environmental sensing;
- scientific instruments;
- open lab equipment;
- power conversion and energy monitoring;
- embedded development boards.

OSHWA certification is a useful licensing/documentation signal, not proof of electrical safety, performance, regulatory compliance or reproducibility.

## 4. Candidate acceptance scorecard

Score each candidate 0–2; do not collapse missing evidence into a positive score.

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| License clarity | missing/incompatible | partial | explicit, compatible |
| Editable source | absent | partial/export-only | complete native files |
| BOM | absent | partial | exact MPNs and quantities |
| Build instructions | absent | incomplete | reproducible |
| Firmware/software | absent | partial | source + pinned dependencies |
| Verification | none | claims only | methods + results/evidence |
| Safety | unaddressed | generic | target-specific risk controls |
| Maintenance | abandoned/unknown | sporadic | active or stable release |
| Provenance | unclear | partial | upstream and revision traceable |

**Interpretation:** 14–18 strong candidate for deeper review; 9–13 conditional; 0–8 discovery-only or reject. Any missing license or critical safety evidence blocks reuse regardless of score.

## 5. Required next step

Populate individual project records from verified upstream pages. Do not bulk-clone or mirror entire repositories, binaries, CAD assets or documentation into EKTA without license and size review. Prefer external source links plus concise original technical abstracts and local test artifacts authored by EKTA.
