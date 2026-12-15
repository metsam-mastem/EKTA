# Research Handoff — Electronics, Electrotechnology, Robotics & Mechatronics

**Research package:** [Domain Research Atlas](README.md)  
**Repository:** https://github.com/metsam-mastem/EKTA  
**Current PR:** https://github.com/metsam-mastem/EKTA/pull/227  
**Branch:** `research/electronics-robotics-mechatronics-handoff-2026-12-15`  
**Baseline main SHA:** `cfa06e68c5f7d77c41300f2c6cbcff3a324b5f94`  
**Current research head at handoff creation:** see PR #227 for the current branch head.  
**Last recorded activity:** 2026-12-15

## 1. Purpose

This file is the durable continuation entry point. A future contributor or agent must be able to resume this work using only the repository, without relying on chat history.

## 2. Start here

1. Read this file.
2. Read [README.md](README.md).
3. Read [DOMAIN_TAXONOMY.md](DOMAIN_TAXONOMY.md).
4. Read [SOURCE_REGISTER.md](SOURCE_REGISTER.md).
5. Read [TOOLCHAIN_LANDSCAPE.md](TOOLCHAIN_LANDSCAPE.md).
6. Read [SOURCE_INGESTION_PROTOCOL.md](SOURCE_INGESTION_PROTOCOL.md).
7. Read [RESEARCH_BACKLOG.md](RESEARCH_BACKLOG.md).
8. Inspect current PR #227, branch head, CI checks and open review threads before making changes.
9. Inspect existing EKTA parent structures before adding new records. Reuse existing identifiers and schemas; do not create duplicate atlases or parallel ID systems.

## 3. Current deliverables

The initial PR creates an additive research package under this directory. It includes a four-domain taxonomy, WLE/ECA source register, authoritative/open documentation landscape and adapter integration proposal. The follow-on package adds source-ingestion rules, reusable project-record schema, hardware safety/verification framework, open-hardware discovery catalog and prioritized backlog.

## 4. Evidence state

- WLE: PAGE_REVIEWED for homepage/navigation, representative AVR/motor-driver/datasheet/robotics/IoT category routes, Arduino course page and two project pages.
- ECA: PAGE_REVIEWED for homepage, six dated blog articles, one forum thread, forum homepage and PCB service portal.
- Source register: 19 additional page-level records, HES-RS-007..009 and HES-RS-036..051.
- `/courses/stm32`` on WLE returned 404 during this pass; it is recorded as an access failure, not a source.
- WLE/ECA exhaustive page, product, course and forum crawl: NOT RUN.
- Technical validation of tutorial claims, linked datasheets, firmware, circuits, BOMs and safety statements: NOT RUN.
- Third-party redistribution/license audit: NOT RUN; no upstream articles, course materials, forum posts, code, media or project files were copied.
- Build, simulation, firmware flash and physical testing: NOT RUN.
- CI: inspect exact-head checks after the latest source-register update; previous exact-head checks passed, but they do not cover these newest documentation edits.
- PR #227 remains open as Draft until technical review and source-level ingestion are complete.

## 5. Continuation rules

- Every new source record must have a stable source ID, exact URL, publisher, source type, date accessed, review state, license note, claims supported and limitations.
- Every project record must identify editable source files, exact revisions, BOM, firmware, build instructions, tests, safety scope and license status.
- Never store a whole third-party course, paid PDF, forum dump, datasheet or standard unless the rights clearly permit redistribution. Prefer original summaries, metadata, source links and independently produced artifacts.
- Do not infer safety from a project tutorial or a successful simulator run.
- No high-voltage, mains, battery pack, laser, RF power amplifier, high-energy capacitor or mobile robot actuation instructions should be promoted to a build-ready lab without a risk review and target-specific controls.
- Preserve all unrelated open PRs. Do not merge this PR if checks fail, conflicts exist, or required review is missing.
- Record deviations, corrective actions, retest evidence and final state.

## 6. Local checkout continuation

```bash
git clone https://github.com/metsam-mastem/EKTA.git
cd EKTA
git fetch origin
git switch research/electronics-robotics-mechatronics-handoff-2026-12-15
git status --short --branch
```

If the branch is already merged or removed, inspect PR #227 and use the merged commit or current main branch instead. Never force-push or reset shared work without a reviewed recovery plan.

## 7. Completion definition

This research package is complete only when:
- sources are reviewed at page or document level;
- technical claims have primary evidence;
- rights and license boundaries are recorded;
- existing EKTA structures are linked rather than duplicated;
- schema and link checks pass;
- project records are reproducible and include original editable files;
- safety review is appropriate to the energy, motion and environment;
- all PR checks and review threads are resolved;
- final merge status and commit SHA are recorded.

## 8. Independence guarantee

This handoff, the source register, taxonomy, project template, backlog and verification rules are committed in EKTA. Deleting or losing a chat does not delete this work or its continuation instructions.
