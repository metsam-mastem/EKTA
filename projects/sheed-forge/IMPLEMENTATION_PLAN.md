# SHEED-FORGE Implementation Plan

**Document ID:** EKTA-SF-PLAN-0001  
**Version:** 0.1.0

## Increment 0 — Contract foundation
- [x] Define system boundary and engine adapter contract.
- [x] Define versioned job manifest schema.
- [x] Add sample manifest.
- [x] Document QA, security and optional AI orchestration.
- [ ] Execute schema tests in CI and record exact run evidence.

## Increment 1 — Parametric CAD vertical slice
- Implement one build123d parametric enclosure/bracket operation.
- Export STEP and STL.
- Re-import or inspect exported files.
- Validate dimensions and solid validity.
- Add a small deterministic test fixture.

Acceptance: identical manifest + pinned environment produces geometrically equivalent outputs within documented tolerances. Binary byte identity is not assumed unless the toolchain guarantees it.

## Increment 2 — Mesh QA and 2.5D relief
- Add mesh inspection and report.
- Implement watertight relief construction with closed side walls and base.
- Add topology tests for open, closed, degenerate and non-manifold examples.
- Add bounded decimation and before/after metrics.

## Increment 3 — Multi-engine routing
- Add OpenSCAD adapter.
- Add Blender headless preview adapter.
- Add engine capability registry and routing tests.
- Keep CAD and mesh data models distinct.

## Increment 4 — Delivery and mobile interface
- Job-specific artifacts and immutable artifact identity.
- Static catalog and mobile viewer.
- Browser preview and downloads.
- Authentication and authorization for private jobs.

## Increment 5 — Local runtime and AI orchestration
- Local runner compatible with the same manifest.
- Termux feasibility test and platform-specific packaging.
- Optional inference shell App/Flow/Agent/Skill adapters.
- Provider-neutral orchestration contract and offline fallback.

## Release gates
No public release until schema validation, unit tests, engine smoke tests, security review, license review, artifact integrity checks and exact-revision CI evidence pass.
