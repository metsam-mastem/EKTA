# SHEED-FORGE — Geometry Build & Delivery Workbench

**ID:** EKTA-PRJ-SF-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTATION SCAFFOLD / VALIDATION NOT RUN  
**Owner domain:** Mechanical, computational and manufacturing engineering  
**Integration:** UWIA, AI Systems Engineering Atlas, Plugin Orchestration, Execution Lab

## Purpose
SHEED-FORGE is a manifest-driven, multi-engine workbench for generating, inspecting, validating, packaging and delivering 3D geometry. It separates deterministic geometry execution from AI-assisted interpretation and orchestration.

## Scope of this initial increment
- Canonical job manifest and JSON Schema.
- Deterministic validation of job inputs.
- Architecture and engine-adapter contracts.
- Cloud/local runner separation.
- QA, provenance, security and delivery requirements.
- Optional inference shell integration design.

The initial repository contribution is a documented and machine-checkable foundation. It does **not** claim a production CAD runtime, a completed mesh repair engine, image-to-3D inference, a mobile dashboard, or successful CAD exports.

## Navigation
- [Architecture](ARCHITECTURE.md)
- [Job contract](JOB_CONTRACT.md)
- [Engine adapter contract](ENGINE_ADAPTER_CONTRACT.md)
- [QA and security](QA_AND_SECURITY.md)
- [Inference shell integration](INFERENCE_SHELL_INTEGRATION.md)
- [Implementation plan and acceptance](IMPLEMENTATION_PLAN.md)
- [Source register](SOURCE_REGISTER.md)
- [Sample manifest](manifests/sample-parametric-box.json)
- [JSON Schema](../../schemas/sheed-forge-job.schema.json)

## Operating principle
The repository is the canonical source for specifications, manifests, scripts and tests. Runners are replaceable execution targets. Artifacts are immutable outputs associated with a unique job and source revision.

## Status semantics
- **DOCUMENTED:** requirements or architecture are recorded.
- **SCAFFOLDED:** files and interfaces exist, but behavior may be incomplete.
- **IMPLEMENTED:** code exists for the stated scope.
- **VALIDATED:** named checks passed on an exact revision.
- **NOT RUN / BLOCKED / FAIL:** execution state is explicit.

No PASS claim is made without test evidence.
