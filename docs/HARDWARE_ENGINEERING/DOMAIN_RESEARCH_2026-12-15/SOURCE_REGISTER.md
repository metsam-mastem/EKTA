# Source Register — Electronics, Electrotechnology, Robotics & Mechatronics

**Captured:** 2026-12-15  
**Status:** Initial source inventory; not an endorsement of all content  
**Method:** Public-page review and targeted official-documentation discovery

## A. Persian-language learning, projects and engineering community

| ID | Source | Source class | Scope observed | Use in EKTA | Limitations |
|---|---|---|---|---|---|
| HES-RS-001 | https://wle.ir/ | Educational/project website | Courses, practical microcontroller projects, electronics, robotics, IoT, software, component datasheets, sensors/modules, measurement, RF, power/UPS, motor drivers, 3D printer and laser equipment | Project discovery, Persian learning pathways, candidate lab exercises and tool discovery | Direct page crawl unavailable in this pass; individual circuits, code, ratings and downloadable packages need case-by-case review; commercial course material is not presumed redistributable |
| HES-RS-002 | https://eca.ir/ | Engineering supplier/community/service ecosystem | Components/tools, PCB order and production service, import sourcing, technical forum, educational blog and locally developed products | Component sourcing workflows, field troubleshooting topics, PCB lifecycle and Persian technical vocabulary | Direct page crawl unavailable in this pass; vendor claims and user posts are not independent validation; pricing/stock changes |
| HES-RS-003 | https://forum.eca.ir/ | User-generated technical forum | Parent-site listing reports a large forum corpus; categories include microcontrollers, analog circuits, robotics, communications, IoT and PCB | Mine recurring failure modes and repair patterns after technical review | Exact current counts not revalidated; posts vary in quality, recency and reproducibility |
| HES-RS-004 | https://blog.eca.ir/ | Educational blog | Tutorials, applied articles, technical updates and project content | Topic discovery and Persian-language concept mapping | Article-level audit and license review not yet performed |
| HES-RS-005 | https://pcb.eca.ir/ | PCB service portal | PCB design file intake, technical review, quotation, production and quality-control workflow | Map manufacturing handoff stages and required deliverables | Service descriptions are provider claims; no independent factory audit |
| HES-RS-006 | https://t.me/s/WLEiR | Public WLE channel/search surface | Public snippets expose tags for microcontroller projects, electronics/robotics education, sensors/modules and practical projects; one example describes DC motor speed/direction control using AVR, PWM and L298 | Discover exact WLE project pages and topic clusters | Social feed is discovery-only; snippets are not sufficient to validate a circuit or reproduce a project |

## B. Official engineering and tool documentation

| ID | Source | Domain | Supported use | Notes |
|---|---|---|---|---|
| HES-RS-010 | https://docs.arduino.cc/ | Arduino | Hardware, programming, libraries, IDE and CLI documentation | Primary documentation; board/core versions must be pinned |
| HES-RS-011 | https://docs.arduino.cc/arduino-cli/ | Arduino CLI | Board/library management, sketch build, board detection, uploader and gRPC interface | Compile and upload are distinct operations; flashing requires explicit device permission |
| HES-RS-012 | https://docs.zephyrproject.org/latest/ | Zephyr RTOS | Kernel, drivers, Devicetree, board/SoC porting, services, security and LTS | Latest/main documentation can describe unreleased development state; pin release |
| HES-RS-013 | https://docs.platformio.org/en/latest/ | PlatformIO | Multi-platform embedded builds, debugger, library/platform management, unit testing, static analysis and CI | Check current stable version, supported platform and license before adopting |
| HES-RS-014 | https://docs.kicad.org/ | KiCad | Schematic, PCB editor, Gerber, calculators and CLI documentation | Versioned docs; check each asset's license |
| HES-RS-015 | https://ngspice.sourceforge.io/docs/ngspice-manual.pdf | ngspice | SPICE simulation, DC/AC/transient/noise/sensitivity analyses, device models and mixed-signal topics | Verify manual release status and simulator version before use |
| HES-RS-016 | https://control.ros.org/lyrical/doc/ros2_control/doc/index.html | ROS 2 Control | Controller manager, hardware interfaces, actuator/sensor/system components, lifecycle and control-loop integration | Use released distribution docs rather than Rolling/master for production contracts |
| HES-RS-017 | https://control.ros.org/lyrical/doc/getting_started/getting_started.html | ROS 2 Control | Resource Manager abstraction and read/update/write controller loop | Hardware write path is physical actuation; any EKTA adapter must enforce explicit permission and safe-state checks |
| HES-RS-018 | https://www.ros.org/ | ROS | Robot software ecosystem discovery | Use official distribution docs and REP specifications for normative interfaces |
| HES-RS-019 | https://www.raspberrypi.com/documentation/ | Raspberry Pi | Board, OS, configuration, kernel and hardware documentation | GPIO voltage/current and pin mapping are model-specific; use exact board docs |
| HES-RS-020 | https://www.espressif.com/en/support/documents/technical-documents | Espressif | ESP32/ESP32-S series datasheets, technical reference manuals and application notes | Exact chip and module variant matters; use manufacturer documents |
| HES-RS-021 | https://www.ti.com/design-resources.html | Texas Instruments | Reference designs, application notes, IC documentation and design tools | Manufacturer evidence; verify exact part revision and operating conditions |
| HES-RS-022 | https://www.microchip.com/en-us/tools-resources | Microchip | MCU, analog, interface, power and development-tool documentation | Part- and tool-version-specific |
| HES-RS-023 | https://www.st.com/content/st_com/en/support/learning/stm32-education.html | STMicroelectronics | STM32 learning, reference manuals, datasheets and application notes | Confirm exact MCU family and silicon revision |
| HES-RS-024 | https://www.nist.gov/pml | NIST | Measurement science, metrology and traceability references | General metrology authority; map to applicable electrical measurement standards |
| HES-RS-025 | https://www.iec.ch/ | IEC | Electrotechnical standards discovery | Standards may be paywalled/copyrighted; record identifiers and summaries, do not mirror standards text |
| HES-RS-026 | https://standards.ieee.org/ | IEEE Standards | Electrical, electronics, communications and robotics-related standards discovery | Check standard edition, scope and access/license conditions |

## C. Open hardware and research repositories

| ID | Source | Scope | Use | Limitations |
|---|---|---|---|---|
| HES-RS-040 | https://certification.oshwa.org/directory.html | OSHWA certified project directory: electronics, science, education, robotics, 3D printing, space, environment and arts | Structured discovery of projects with declared licensing and public documentation | Certification is not proof of safety, performance or regulatory compliance |
| HES-RS-041 | https://certification.oshwa.org/process/hardware.html | OSHWA hardware certification process | Hardware license, original design-file availability, open/closed boundary and physical revision labeling | Legal interpretation depends on jurisdiction and project facts |
| HES-RS-042 | https://oshwa.org/resources/sharing-best-practices/ | OSHWA open-hardware project practices | Checklist for native design files, BOM, firmware, assembly instructions and versioned releases | Guidance, not product certification |
| HES-RS-043 | https://ohwr.org/ | CERN Open Hardware Repository | Scientific instrumentation, timing, FPGA/control, distributed I/O and carrier-board discovery | Each project needs individual revision/license/test review |
| HES-RS-044 | https://www.sciencedirect.com/journal/hardwarex | HardwareX journal | Open-source scientific hardware design papers and artifacts | Check article and artifact-specific reuse terms |
| HES-RS-045 | https://openhardware.science/ | Global Open Science Hardware community | Research-lab hardware discovery and community resources | Discovery source; validate each linked project |
| HES-RS-046 | https://wiki.opensourceecology.org/wiki/Open_Source_Hardware_Directory | Aggregated open hardware directory | Discover additional project directories | Secondary index; follow upstream sources |
| HES-RS-047 | https://index.ros.org/ | ROS package index | Robotics drivers, controllers, simulation and application packages | Package quality, maintenance, license and ROS distribution compatibility vary |

## D. Research and educational sources

| ID | Source | Scope | Use |
|---|---|---|---|
| HES-RS-030 | https://ocw.mit.edu/ | Open course materials across circuits, electronics, control, robotics and engineering | Theory, exercises and course maps; check each course's license |
| HES-RS-031 | https://learn.mit.edu/c/topic/electrical-engineering | MIT Learn electrical-engineering collection | Course discovery; includes circuits/electronics, power electronics, robotics, mechatronics and electric machines |
| HES-RS-032 | https://www.allaboutcircuits.com/ | Electronics learning reference | Explanatory material and tutorials; cross-check against textbooks, datasheets and primary references |
| HES-RS-033 | https://www.electronics-tutorials.ws/ | Electronics tutorials | Concept discovery and introductory explanations; not a substitute for component specifications |
| HES-RS-034 | https://www.robotics.org/ | Robotics industry ecosystem | Industry, applications and supplier discovery; distinguish promotional material from technical evidence |
| HES-RS-035 | https://spectrum.ieee.org/robotics | Robotics engineering journalism | Technology trend discovery; not normative design authority |

## E. Standards discovery

| Reference | Scope | Use limitation |
|---|---|---|
| ISO 10218-1:2025 | Industrial robot safety requirements — robots | Verify exact application scope; published 2025-02 |
| ISO 10218-2:2025 | Industrial robot applications and robot cells | Integration/application requirements; assess with Part 1 |
| ISO 12100 | Machinery risk assessment and risk reduction | Check current edition and national adoption |
| IEC 60204-1 | Electrical equipment of machines | Verify edition, jurisdiction and product scope |
| IEC 61010-1 | Measurement, control and laboratory equipment safety | Apply only to equipment within scope |
| IEC 62368-1 | Audio/video, ICT and communication equipment safety | Not a universal electronics standard |
| IEC 60601 series | Medical electrical equipment | Medical scope only |
| IEC 61508 series | Functional safety of E/E/PE safety-related systems | Sector-specific derivations may apply |
| IEC 61800 series | Adjustable speed electrical power drive systems | Drive-specific scope |
| IEC 61000 / CISPR series | EMC emissions and immunity | Product and environment-specific test plan |

## F. Source hierarchy

1. Applicable law, adopted safety code and current standards (exact jurisdiction and edition).
2. Manufacturer datasheet, errata, reference manual, application note and official SDK/API documentation.
3. Official project documentation and versioned specifications.
4. Peer-reviewed research and university course material.
5. Reproducible engineering publications and recognized technical references.
6. Community forums, blogs, tutorials and videos as leads requiring independent verification.
7. Product marketing and vendor claims as claims, not validated evidence.

## G. Curation policy

- Record exact URL, page title, publisher/maintainer, access date, version/revision, source type, supported claim, limitations and license.
- Forum answers must be linked to the exact thread/post and marked user-generated.
- Datasheets must be associated with manufacturer part number, revision/date and package variant.
- Standards are indexed by identifier, edition and scope; do not copy copyrighted normative text.
- WLE/ECA project instructions are discovery sources. Before an EKTA lab adopts a circuit, independently review schematic, BOM, ratings, protection, thermal design, firmware and test procedure.
- A link is not evidence that a source was fully reviewed. Use per-source review status: DISCOVERED, PAGE_REVIEWED, TECHNICALLY_REVIEWED, REPRODUCED, or REJECTED.
