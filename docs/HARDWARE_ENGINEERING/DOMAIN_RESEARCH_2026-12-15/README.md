# Electronics, Electrical, Robotics & Mechatronics Research Atlas

**Record ID:** EKTA-HES-RESEARCH-2026-12-15  
**Status:** PAGE_REVIEWED — 19 representative WLE/ECA page records; technical validation, rights clearance and exhaustive source ingestion remain open  
**Parent:** `docs/HARDWARE_ENGINEERING/`  
**Work branch:** `research/electronics-robotics-mechatronics-handoff-2026-12-15`  
**Captured:** 2026-12-15

## Purpose

Extend the existing Hardware & Embedded Systems Engineering (HES) knowledge structure with a source-grounded map of electronics, electrotechnology, robotics and mechatronics. This package complements, and does not replace, the existing Electronics Digital Processor Atlas, EID, Power Supply atlas, Robotics Manufacturing Factory and HES source register.

## Research findings

1. **WLE (Wonderful Land Electronic)** is a Persian-language practical learning and project source. Its navigation and public channel expose courses, microcontroller projects, electronics education, robotics, IoT, component datasheets, sensors/modules, measurement, RF, motor drivers, power/UPS, and maker equipment. Public channel snippets include practical DC motor speed/direction control using AVR, PWM and L298, and Proteus/software tutorials. These are discovery leads; exact project pages, schematics, code, part variants and safety claims require independent review.
2. **ECA** is a multi-function engineering ecosystem: component/tool supply, PCB manufacturing intake, import sourcing, technical forum and educational blog. Its forum is a potentially valuable corpus of field problems and troubleshooting knowledge; posts remain user-generated evidence and must be curated, attributed and technically checked.
3. **Open hardware repositories and certification directories** provide a scalable discovery path. OSHWA's directory includes electronics, science, education, robotics, 3D printing, space, environmental and arts projects. CERN's Open Hardware Repository includes scientific instrumentation, timing, FPGA/control and distributed I/O project themes.
4. **Open-hardware completeness is more than a schematic.** A reusable release should include editable native design files, component libraries, BOM with exact part numbers, firmware/software, build instructions, manufacturing exports and evidence. License each hardware, firmware, documentation and media component appropriately.
5. **Official documentation should anchor normative technical facts.** Vendor and project documentation is preferred for pin limits, electrical ratings, API behavior, board compatibility and toolchain procedures. Community sources are discovery aids, not substitutes for primary specifications.
6. **Robotics architecture benefits from explicit hardware abstraction.** ROS 2 Control separates hardware components, state/command interfaces, resource management and controllers. This provides a useful integration pattern for EKTA's hardware/software boundary.
7. **Simulation, firmware build, and physical validation are separate evidence states.** A passing simulation or compile is not proof of safe physical behavior.
8. **WLE page-level review is now grounded in live navigation.** The inspected index exposes AVR projects/learning, motor-driver modules, microcontroller datasheets, robot chassis, IoT/SCADA projects, Arduino training and individual hot-air-station/HX711 projects. Paid learning and project packages are linked only; their contents and licenses were not copied.
9. **ECA page-level review now includes six dated blog articles, a forum thread and the PCB service portal.** Topics include I2C bus integrity, MicroPython GPIO, buck-converter PCB layout, L298 motor control, DHT11 sensing, NRF24L01 troubleshooting and LGT8F328 board setup. These are discovery/tutorial sources; exact electrical claims still require primary datasheets and independent tests.
10. **Public visibility is not redistribution permission.** No WLE/ECA article, course, forum post, code, media or project asset was mirrored; page-level license status remains UNKNOWN unless the publisher states otherwise.

## Existing EKTA integration points

- `docs/HARDWARE_ENGINEERING/` — HES architecture, lifecycle, tool dossiers, skills and source register.
- `docs/ELECTRONICS_DIGITAL_PROCESSOR_ATLAS/` — circuits, digital logic, processor engineering and bus/interconnect architecture.
- `docs/HARDWARE_ENGINEERING/POWER_SUPPLY/` — power conversion, magnetics, simulation, safety and repair.
- `docs/ROBOTICS_MANUFACTURING_FACTORY/` — robotics architecture, component catalog, workflows and verification.
- `encyclopedia/electronics/eid/` — evidence-led component identification and datasheet verification.
- `schemas/hardware-digital-twin.schema.json`, `schemas/robotics-engine-manifest.schema.json` — existing machine-readable contracts.

## Navigation

- [Research handoff — resume without chat history](RESEARCH_HANDOFF.md)
- [Domain taxonomy](DOMAIN_TAXONOMY.md)
- [Source register](SOURCE_REGISTER.md)
- [Toolchain and integration landscape](TOOLCHAIN_LANDSCAPE.md)
- [Source ingestion protocol](SOURCE_INGESTION_PROTOCOL.md)
- [Reusable project record template](PROJECT_RECORD_TEMPLATE.md)
- [Safety and verification framework](SAFETY_VERIFICATION_FRAMEWORK.md)
- [Open hardware discovery catalog](OPEN_HARDWARE_DISCOVERY_CATALOG.md)
- [Research and implementation backlog](RESEARCH_BACKLOG.md)

## Curation and evidence rules

- Store source metadata, scope, access date, source class, supported claims, limitations and license notes.
- Do not mirror whole articles, books, datasheets, forum threads, paid courses or proprietary files into EKTA without explicit redistribution rights.
- Prefer concise original summaries, citations, technical abstractions and user-authored implementation notes.
- Separate manufacturer claims, community reports, independently reproduced results and EKTA tests.
- Preserve exact board, chip, tool, firmware and documentation versions where behavior is version-sensitive.
- Never mark an implementation or physical test as verified merely because a source describes it.
- Follow [SOURCE_INGESTION_PROTOCOL.md](SOURCE_INGESTION_PROTOCOL.md) and [SAFETY_VERIFICATION_FRAMEWORK.md](SAFETY_VERIFICATION_FRAMEWORK.md) for all future additions.

## Initial limitations

This is not a crawl of every page on WLE/ECA or every global electronics/robotics website. On 2026-12-15, the WLE homepage, selected category pages, one Arduino course page and two project pages were fetched; one attempted STM32 course route returned 404. The ECA homepage, six individual blog articles, one forum thread, forum homepage and PCB service portal were fetched. Nineteen page-level records are registered in SOURCE_REGISTER.md. Individual source claims, linked datasheets, forum fixes, downloadable project packages, complete category inventories, exact licensing terms and technical correctness remain to be audited. The backlog tracks the remaining work.
