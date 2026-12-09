# HES — Decision Register (Initial)

**Status:** PROPOSED decisions for owner review  
**Date:** 2026-12-09

## HES-D01 — Integrate HES into EKTA; keep engines separate

**Decision proposal:** HES belongs inside EKTA as a specialist workstream, sharing canonical identity, taxonomy, graph, provenance, evidence, decisions and continuity. Altium, Proteus, Arduino and Raspberry Pi remain external tool ecosystems connected by adapters.

**Rationale:** This extends EKTA's hardware/software/systems scope without creating a parallel knowledge base or monolithic reimplementation.

**Alternatives considered:**
- Separate repository: rejected as default because it fragments canonical engineering knowledge and context.
- Copy all tools/source into EKTA: rejected because of licensing, maintenance, size and duplication.
- One monolithic in-house EDA/simulation IDE: rejected as premature and high-risk.

**Status:** PROPOSED; owner review required before treating as an approved architecture decision.

## HES-D02 — Use HES as a working name

**Decision proposal:** Use “Hardware & Embedded Systems Engineering (HES)” as the descriptive workstream name.

**Status:** PROPOSED. Stable ID prefix not allocated. Search existing namespace registry and deterministic scanner before allocating any identifier.

## HES-D03 — Adapter-first integration

**Decision proposal:** Start with read-only inspection and metadata exchange. Add import/export, build, simulation, flash and physical-device control as separate capabilities with explicit permission gates.

**Status:** PROPOSED.

## HES-D04 — Evidence-backed maturity

**Decision proposal:** Keep design, simulation, firmware build, physical test and verified release as separate maturity states. No status promotion without exact revision and reproducible evidence.

**Status:** PROPOSED.

## HES-D05 — Preserve all existing content

**Decision proposal:** This work is additive. No existing file, project, identifier, source, branch, PR, test, taxonomy value or history is to be deleted, overwritten or silently renamed. New material is linked to existing canonical records. If a future migration is necessary, preserve original content and provide a reversible mapping.

**Status:** User instruction confirmed in conversation; implementation policy consistent with EKTA's existing preservation contract.
