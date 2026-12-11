# Invention Factory Roadmap

**Status:** Proposed · **Baseline:** 0.1.0

## Slice 0 — Portfolio foundation (this contribution)
- subsystem charter and architecture;
- product portfolio and cross-links;
- discovery register and mission report;
- experiment and validation governance;
- open-source/provenance policy;
- machine-readable catalog and JSON Schema.

Acceptance: documentation and JSON parse/schema validation; preservation review; CI result recorded without assuming it passed.

## Slice 1 — Evidence-first discovery
- [x] source registry with pinned revisions and asset-level license metadata (six source records);
- [x] claim-to-source support records using EKTA's existing claim schema (six claims);
- [x] read-only source and claim APIs with schema and cross-reference validation;
- [ ] duplicate and stale-source detection;
- [ ] research intake template and source review workflow.

## Slice 2 — Portfolio and requirements
- [x] read-only portfolio view in existing EKTA runtime;
- [ ] requirement and product maturity views;
- [ ] links to canonical concepts, ADRs, HES board records and experiments.

Slice 1 source metadata was reviewed against pinned upstream revisions on 2026-12-11. No upstream code or design assets were copied; no EKTA hardware reproduction or independent benchmark is claimed. This slice is pending its own CI result until merged.

## Slice 3 — Experiment registry
- protocol and run records;
- raw-data artifact references and digests;
- instrument/calibration metadata;
- controlled analysis notebooks and repeatability checks.

## Slice 4 — Engineering workbenches
- PHYSICS-CORE audio/signal workbench;
- ZERO-BATTERY energy budget workbench;
- FIELDWEAVE sensor topology and inspection workbench;
- hardware IR and BOM review.

## Slice 5 — Tool adapters
- local-only adapters for EDA, CAD, simulation, compilers and instruments;
- capability declaration, sandboxing, logs and version pinning;
- no agent-controlled physical actuation.

## Slice 6 — Product validation and release
- requirement traceability;
- test and validation dashboards;
- safety/security and license gates;
- release packaging, support and maintenance records.

## Deferred until evidence justifies them

- distributed microservices;
- autonomous hardware design release;
- direct robot/actuator control by AI agents;
- fabrication-ready PCB/CAD generation without human review;
- automatic patentability or novelty claims;
- cloud-only canonical data storage.

## Release criteria

Each slice requires scoped tests, updated architecture/decision records, evidence-backed status, compatibility with existing EKTA contracts and a non-destructive diff.
