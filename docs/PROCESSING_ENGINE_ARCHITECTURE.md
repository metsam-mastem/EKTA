# EKTA Processing Engine Architecture

**Architecture ID:** EKTA-ARCH-PROCESSING-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTED FOUNDATION / ENGINE CATALOG PROPOSED  
**Canonical source:** Git-native EKTA repository

## 1. Purpose

Define a common processing-engine contract for EKTA so that ingestion, normalization, classification, extraction, indexing, graph projection, retrieval, reasoning, computation, vision, validation, provenance, analytics, simulation, hardware integration and delivery can interoperate without duplicating subsystem ownership.

This is an additive runtime capability inside the existing EKTA modular monolith. It does not create a second canonical store, a separate service, a new knowledge taxonomy or an independent authorization system.

## 2. Processing topology

`Source → Intake → Normalize → Classify → Extract → Validate → Canonical Review → Index/Graph → Retrieve → Analyze/Compute → Verify → Deliver`

Every transformation must preserve source identity and emit a traceable result envelope. Canonical promotion remains a governed human-reviewed operation.

## 3. Engine contract

Each engine declares:
- stable `engine_id`, semantic version and purpose;
- domains, input types and output types;
- execution mode and risk class;
- maturity and concrete implementation module references;
- dependencies and required permissions;
- validation and evidence obligations.

The machine-readable contract is `schemas/processing-engine.schema.json`; the initial catalog is `orchestration/processing-engines.yml`.

## 4. Initial engine families

The catalog declares `EKTA-ENG-UAPGE-WEB` for deterministic static Web/PWA scaffold generation in `runtime/ekta_runtime/uapge.py`, and `EKTA-ENG-WEB-CONTEXT` for read-only website atlas selection in `runtime/ekta_runtime/website_context.py`. Its maturity is PARTIAL: this is a starter generator, not a multi-page website engine, CMS, backend, payment integration or production deployment capability. The canonical declaration is in `orchestration/processing-engines.yml` and is projected by the existing Capability Genome builder.

| Family | Engines |
|---|---|
| Knowledge intake | INGEST, NORMALIZE, CLASSIFY, EXTRACT, DOCUMENT |
| Knowledge processing | INDEX, GRAPH, RETRIEVE, SEMANTIC, REASON |
| Computation | MATH, GEOMETRY, SIMULATION |
| Perception and measurement | VISION, SIGNAL, HARDWARE |
| Assurance and lineage | VALIDATE, PROVENANCE |
| Orchestration and delivery | WORKFLOW, ANALYTICS, EXPORT |

The catalog intentionally distinguishes `PARTIAL` implementations from `PROPOSED` capabilities. A catalog entry is not evidence that the full engine is implemented.

## 5. Runtime implementation in v0.1

`runtime/ekta_runtime/processing.py` provides:
1. JSON Schema validation for engine declarations;
2. duplicate-ID and dependency-reference checks;
3. stable read-only catalog lookup and filtering;
4. pipeline DAG validation;
5. deterministic topological planning and plan digest;
6. explicit `plan_only`, `execution_authorized=false`, and `side_effects=false` output.

It does not load or execute engine code, start subprocesses, schedule workers, call AI providers, mutate canonical records, access instruments or actuate hardware.

## 6. Execution boundary

Planning, authorization, execution and verification are separate state transitions. The current implementation stops at planning. Any future executor requires a separately approved design for principal identity, scoped capabilities, policy evaluation, explicit approvals, durable job ledger, worker isolation, time/resource limits, cancellation, audit, compensation and evidence verification.

Hardware, firmware flashing, external publication, cloud dispatch, destructive file operations and paid services remain blocked absent explicit approval and independent safety controls.

## 7. Quality and acceptance

- Catalog validates against Draft 2020-12 JSON Schema.
- Engine IDs are unique and all declared dependencies resolve.
- Pipeline step IDs are unique; dependencies resolve; cycles are rejected.
- Planning is deterministic for the same input and catalog.
- Unknown engines and malformed workflows fail closed.
- Planning has no execution side effects.
- Existing runtime and subsystem tests remain regression gates.

## 8. Next implementation increments

1. Result envelope and provenance event contract.
2. Adapter protocol and capability negotiation.
3. Source ingestion and document extraction adapters.
4. Hybrid retrieval adapter with measured lexical baseline.
5. Validation/evidence aggregation.
6. Isolated worker execution only after security architecture and approvals.
7. Vision, simulation, signal and instrument adapters with domain-specific validation.


## External Engine Source Portfolio

The full-domain external engine portfolio, source acquisition controls, model candidates and capability-gap analysis are maintained by the existing SOURCE subsystem: [Compute Engine Atlas](../SOURCE/compute-atlas/README.md). SOURCE records upstream provenance and acquisition state; `orchestration/processing-engines.yml` remains the canonical EKTA processing capability declaration. External engine registration does not authorize execution or establish implementation maturity.
