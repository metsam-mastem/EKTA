# Software Reengineering & Reimplementation Atlas (SRRA)

**Atlas ID:** EKTA-ESIA-SRRA-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTED — curated research baseline; runtime migration engine NOT IMPLEMENTED  
**Owner:** EKTA Software Intelligence Atlas (ESIA)  
**Operating model:** additive, evidence-led, local-first

## Purpose

This extension tracks software rewrites, reimplementations, runtime substitutions, language migrations and modernization programs. It converts case studies into reusable engineering methods without assuming that a language change is automatically beneficial.

SRRA is part of ESIA. It reuses the software catalog, evidence conventions, repository intelligence, test infrastructure, execution controls and commercialization assessment. It does not create a second software registry, source archive, package manager or agent runtime.

## Terminology

| Term | Operational definition |
|---|---|
| Rewrite | Replacement implementation intended to preserve a defined product or system behavior. |
| Reimplementation | Independent implementation of an existing specification, protocol, interface or behavior. |
| Rebuild | Broader reconstruction that may change architecture, interfaces and capabilities. |
| Modernization | Incremental change to architecture, dependencies, runtime or deployment without necessarily replacing the system. |
| Rustification | Migration of all or selected components to Rust; not necessarily a full rewrite. |
| Compatibility layer | Adapter or boundary preserving legacy interfaces while implementations change. |
| Differential testing | Running equivalent inputs against two implementations and comparing observable behavior. |
| Strangler migration | Gradually routing bounded capabilities from a legacy system to a replacement. |

Do not label an effort a full rewrite unless its scope and replacement boundary are supported by primary evidence.

## Research baseline

The catalog at `data/software-reengineering-catalog.json` contains an intentionally curated starting set:

- Bun: reported Zig-to-Rust implementation migration; validate exact release boundary and completion state.
- Appwrite: reported progressive PHP-to-Rust migration; do not infer that every service has migrated.
- Dropbox Sync Engine: Python-to-Rust migration case.
- Fish Shell 4: C++-to-Rust migration.
- InfluxDB 3: Rust-based redesign of the database engine; distinguish this from a literal line-by-line rewrite of all InfluxDB generations.
- KCL: Python-to-Rust implementation migration.
- uutils: Rust reimplementation of GNU Coreutils, not a rewrite of GNU itself.
- SWC: independent Rust compiler/toolchain alternative to parts of the JavaScript toolchain, not a Babel rewrite.
- gitoxide: independent Rust implementation of Git functionality, not a rewrite of the Git project.
- Servo: independent Rust browser engine project, not a rewrite of a single incumbent browser.
- Laravel: PHP framework. A Rust-based replacement of Laravel itself is **not verified** in this baseline. PHP runtimes/application servers and Rust extensions must not be misclassified as a Laravel rewrite.

These records are research leads and source-linked assertions, not proof that EKTA has installed, benchmarked, security-reviewed or independently reproduced the upstream work. Consult each record's source URLs and evidence state.

## Engineering workflow

`SCOPE → BASELINE → CONTRACT → INVENTORY → TEST HARNESS → PORT PLAN → PARALLEL IMPLEMENTATION → DIFFERENTIAL TEST → BENCHMARK → SECURITY REVIEW → CANARY → ROLLBACK PLAN → ACCEPTANCE`

1. Define the exact replacement boundary and non-goals.
2. Inventory behavior, public APIs, data formats, side effects, dependencies and operational constraints.
3. Freeze representative fixtures and baseline tests before implementation.
4. Define compatibility contracts and acceptable intentional deviations.
5. Build the new implementation behind an adapter or feature boundary.
6. Run differential, property-based, fuzz, integration and failure-mode tests.
7. Benchmark equivalent workloads on equivalent hardware and configurations.
8. Compare memory, CPU, latency distributions, throughput, startup, binary size, build cost and operational complexity.
9. Review supply chain, licenses, threat model, secrets, parser boundaries and sandbox requirements.
10. Roll out incrementally with telemetry, rollback and data-recovery plans.
11. Promote status only with exact evidence tied to a commit and environment.

## Required artifacts per migration

- scope and architecture decision record;
- upstream source register and license review;
- behavior/API compatibility matrix;
- dependency and data-format inventory;
- golden fixtures and test corpus;
- migration plan with reversible stages;
- benchmark protocol and raw result manifest;
- security and supply-chain assessment;
- rollout, observability and rollback plan;
- acceptance report and unresolved-deviation register.

## Status model

Use repository status semantics. A case may be `RESEARCHED`, `VERIFIED`, `IMPLEMENTED`, `VALIDATED`, `NOT_RUN`, `BLOCKED` or `UNVERIFIED`. Do not use `PASS` without a recorded test result and exact tested revision.

## Acceptance gates

| Gate | Minimum evidence |
|---|---|
| Scope | Explicit source system, replacement boundary and non-goals |
| Contract | Versioned API/behavior contract and compatibility decisions |
| Correctness | Differential tests with documented fixtures and tolerances |
| Reliability | Failure, restart, concurrency and recovery tests |
| Performance | Reproducible baseline and target measurements |
| Security | Threat model, dependency/license review and relevant security tests |
| Operations | Observability, deployment, rollback and recovery procedure |
| Release | Exact revision, artifacts, SBOM/license records and CI evidence |

## Initial implementation boundary

Implemented in this slice: curated case catalog, JSON Schema, standard-library validator, unit tests and engineering documentation.

Not implemented: automatic source-to-source translation, AI code generation, runtime replacement, live upstream crawling, benchmark execution, sandboxed builds, deployment automation or production migration. Those require separate designs and security gates.

## Related ESIA components

- [ESIA overview](../README.md)
- [ESIA architecture](../ARCHITECTURE.md)
- [Discovery and evidence protocol](../DISCOVERY_PROTOCOL.md)
- [Commercialization assessment](../COMMERCIALIZATION.md)
- [Structured case catalog](../../../data/software-reengineering-catalog.json)
- [Record schema](../../../schemas/software-reengineering-record.schema.json)
- [Validator](../../../tools/validate_software_reengineering.py)
