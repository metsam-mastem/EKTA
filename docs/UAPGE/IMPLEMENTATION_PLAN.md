# UAPGE — Implementation Plan

**Document ID:** EKTA-PLAN-UAPGE-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## Phase 0 — Repository foundation

- [x] Define subsystem boundary and relationship to JAF.
- [x] Define project charter, architecture, pack specification, security model and target build matrix.
- [x] Add versioned project and pack schemas.
- [x] Link subsystem from repository navigation and integration map.
- [x] Add schema contract tests in `tests/test_uapge_schemas.py`.
- [ ] Observe exact-head CI and confirm the schema tests execute successfully.

## Phase 1 — Safe intake and deterministic inspection

- Implement safe archive preflight and extraction.
- Detect known project markers without executing source.
- Record source revision, file inventory and content hashes.
- Enforce path containment, limits and non-destructive behavior.
- Add tests for traversal, symlinks, duplicate paths and oversized archives.

## Phase 2 — Web/PWA vertical slice

- Implement HTML project validation and safe output staging.
- Generate PWA manifest and service worker through deterministic templates.
- Validate links/assets and service-worker scope.
- Run browser/runtime validation where available.
- Export ZIP without mutating source files.

## Phase 3 — Android adapter through JAF

- Define UAPGE-to-JAF adapter API and manifest mapping.
- Add contract tests using JAF's existing schema/CLI.
- Run environment doctor and report missing toolchain as BLOCKED.
- Build a debug APK only after explicit approval and on a compatible host.
- Capture exact build logs, artifact hash and test results.

## Phase 4 — Windows and portable adapters

- Select one Windows framework route (e.g. Tauri or Electron) through a recorded ADR.
- Implement Windows build adapter and host/toolchain checks.
- Add portable bundle and installer adapters separately.
- Test on a real compatible Windows host; Linux cross-compilation is not assumed.

## Phase 5 — Pack composition and registry

- Implement registry validation, dependency resolution and conflict planning.
- Add license/provenance and content-hash checks.
- Keep pack execution hooks disabled until sandbox and authorization controls exist.

## Phase 6 — Release engineering

- Add SBOM, checksums, reproducible build metadata and artifact retention.
- Add signing as a separately authorized operation with external secret storage.
- Add installer repair/uninstall/update verification.
- Keep publishing disabled until a separate release policy is approved.

## Exit criteria

A phase is complete only when its focused tests, repository validators and exact-revision CI pass. A scaffold or template does not count as a successful native build. No paid service, external worker, dependency installation, system installation or publication is authorized by this plan.
