# Research & Implementation Backlog

**Research package reference:** EKTA-HES-RESEARCH-2026-12-15  
**Execution mode:** incremental, evidence-driven, independent of chat history  
**Status vocabulary:** OPEN / IN_PROGRESS / BLOCKED / DONE / NOT_RUN

## P0 — Preserve and complete the current package

- [ ] Inspect PR #227 current head, changed files, review threads, mergeability and CI checks.
- [ ] Check internal Markdown links and verify all referenced parent paths still exist.
- [ ] Verify WLE and ECA page-level source details; document access failures rather than guessing.
- [ ] Audit existing HES source register and reuse its source ID convention.
- [ ] Review license of each new document and all third-party assets.
- [ ] Record final PR outcome and merge commit only after required checks and review.

## P1 — WLE source-level extraction

- [ ] Enumerate top-level categories and subcategories from live navigation.
- [ ] Collect exact URLs for courses, microcontroller tutorials, electronics, robotics, sensors/modules, IoT, RF, power, motor drivers and practical projects.
- [ ] Extract a source index with page title, author/date, exact topic, linked datasheet, code repository and downloadable artifact.
- [ ] Separate tutorial claims from manufacturer ratings and standards.
- [ ] Build an instructional map from prerequisite concepts to project exercises.
- [ ] Inspect Telegram channel as a discovery feed; link posts without copying media or content absent permission.

## P1 — ECA source-level extraction

- [ ] Review eca.ir navigation and identify official subdomains.
- [ ] Enumerate forum categories and thread search routes without bulk copying user-generated content.
- [ ] Enumerate blog article categories and capture exact article metadata.
- [ ] Map PCB service workflow: file requirements, supported layer stack, design-rule constraints, quotation, fabrication and quality checks.
- [ ] Map component sourcing fields: manufacturer, exact MPN, package, datasheet, stock date, supplier and provenance.
- [ ] Verify terms, privacy constraints and redistribution rights before any deeper collection.

## P1 — Authoritative technical coverage

- [ ] Circuit theory and analog design.
- [ ] Digital logic, processors, FPGA and high-speed design.
- [ ] Semiconductor devices and component physics.
- [ ] Power electronics, electric machines and drives.
- [ ] Power systems, protection, grounding and installations.
- [ ] RF, antennas, communications and EMC.
- [ ] Sensors, instrumentation and metrology.
- [ ] PCB layout, fabrication, assembly, DFM/DFT and reliability.
- [ ] Embedded Linux, RTOS, MCU, FPGA firmware and secure boot.
- [ ] Robotics kinematics/dynamics, estimation, SLAM, planning and manipulation.
- [ ] Industrial automation, PLC, fieldbus and motion control.
- [ ] Mechatronic co-design, digital twins and HIL/SIL.

## P2 — Structured project corpus

- [ ] Add reviewed examples for measurement, power, motor control, sensing, communications, robot platforms and scientific instruments.
- [ ] Every example must use PROJECT_RECORD_TEMPLATE.md.
- [ ] Link EID component records and manufacturer datasheets.
- [ ] Preserve source revisions and license notices.
- [ ] Add only EKTA-authored validation scripts, test fixtures and measurement logs when actually executed.

## P2 — Tool adapters

- [ ] KiCad: project inventory, ERC/DRC report parsing and artifact manifest.
- [ ] ngspice: isolated netlist execution and result ingestion.
- [ ] Arduino CLI: deterministic build adapter; flashing disabled by default.
- [ ] PlatformIO: environment and dependency manifest adapter.
- [ ] Zephyr: board/SoC manifest, west workspace and build adapter.
- [ ] ROS 2: package/interface inventory.
- [ ] ros2_control: declared hardware interfaces with read-only/disarmed default.
- [ ] Gazebo/Webots: simulation manifest and result provenance.
- [ ] OpenCV: reproducible perception dataset and calibration metadata.

## P2 — Automated repository quality

- [ ] Markdown link checker for this package.
- [ ] Schema validation for source and project records.
- [ ] Duplicate source URL and duplicate concept detection.
- [ ] License field completeness check.
- [ ] Evidence-state consistency check (e.g. VERIFIED requires attached test evidence).
- [ ] CI job that validates docs without installing hardware toolchains.

## P3 — Commercialization research

- [ ] Electronics and robotics learning pathways (FA/EN).
- [ ] Component and substitution intelligence with live supplier pricing as a separate volatile data layer.
- [ ] PCB quotation and manufacturing handoff assistant.
- [ ] Guided electronics/robotics lab with simulation-first exercises.
- [ ] Hardware project reproducibility and BOM-cost optimizer.
- [ ] Offline-capable engineering knowledge workstation.

## Completion rule

An item is DONE only with a repository artifact and inspectable evidence. A link list, search result, generated text or unexecuted plan is not implementation proof.
