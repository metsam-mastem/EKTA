# SHEED-FORGE — Geometry Build & Delivery Workbench

**ID:** EKTA-PRJ-SF-0001  
**Version:** 0.1.0  
**Status:** PARAMETRIC BOX VERTICAL SLICE IMPLEMENTED / CI VALIDATION PENDING  
**Owner domain:** Mechanical, computational and manufacturing engineering  
**Integration:** UWIA, AI Systems Engineering Atlas, Plugin Orchestration, Execution Lab

## Purpose
SHEED-FORGE is a manifest-driven, multi-engine workbench for generating, inspecting, validating, packaging and delivering 3D geometry. It separates deterministic geometry execution from AI-assisted interpretation and orchestration.

## Scope of this initial increment
- Canonical job manifest and JSON Schema.
- Deterministic validation of job inputs.
- Initial build123d parametric-box engine with STEP/STL export and JSON QA report.
- Automated geometry, dimensional, solid-count and mesh-watertightness checks.
- Architecture and engine-adapter contracts.
- Cloud/local runner separation.
- QA, provenance, security and delivery requirements.
- Optional inference shell integration design.

The first executable vertical slice supports only `build123d` + `brep` + `parametric_box`, with `step` and `stl` outputs. It is not a general-purpose CAD runtime. Mesh repair, image-to-3D inference, multi-engine routing, preview rendering and mobile UI remain out of scope until separate increments pass their own tests. CI evidence is pending for this revision.

## Navigation
- [Architecture](ARCHITECTURE.md)
- [Job contract](JOB_CONTRACT.md)
- [Engine adapter contract](ENGINE_ADAPTER_CONTRACT.md)
- [QA and security](QA_AND_SECURITY.md)
- [Inference shell integration](INFERENCE_SHELL_INTEGRATION.md)
- [Implementation plan and acceptance](IMPLEMENTATION_PLAN.md)
- [Source register](SOURCE_REGISTER.md)
- [Sample manifest](manifests/sample-parametric-box.json)
- [CAD build runner](../../tools/build_sheed_forge.py)
- [CAD build tests](../../tests/sheed_forge/test_parametric_build.py)

## Local execution

Install Python 3.11+, `build123d==0.14.0`, `trimesh` and `jsonschema`, then run:

```bash
python tools/build_sheed_forge.py \\
  --manifest projects/sheed-forge/manifests/sample-parametric-box.json \\
  --output-dir build/artifacts
```

The job writes `model.step`, `model.stl` and `report.json` under `build/artifacts/<job_id>/`. The report records dimensions in millimetres, volume, solid count, mesh watertightness, triangle count, engine version and output filenames.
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
