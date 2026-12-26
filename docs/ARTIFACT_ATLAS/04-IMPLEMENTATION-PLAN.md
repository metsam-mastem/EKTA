# AEDS Implementation Plan and Acceptance Matrix

## 1. Work packages

| ID | Work package | Dependencies | Exit criteria |
|---|---|---|---|
| AEDS-01 | Artifact Atlas and taxonomy | None | Versioned format/profile registry, architecture and integration map |
| AEDS-02 | Delivery manifest and verifier | AEDS-01 | Schema-valid manifest; tamper, path, symlink and unlisted-file tests |
| AEDS-03 | Archive / compression adapter | Merged HyperCompress; AEDS integration and security hardening | Round-trip, quotas, cross-platform path rejection, atomic extraction, corruption and duplicate-member detection |
| AEDS-04 | Singleton HTML exporter | Artifact Workbench | Deterministic output, no unintended network, browser smoke tests |
| AEDS-05 | Web / PWA bundle exporter | Artifact Workbench | Valid manifest/service worker, install and offline reload tests |
| AEDS-06 | Portable directory packager | Runtime profile + UAPGE | Relocation test, relative paths, launch and cleanup |
| AEDS-07 | Setup / installer adapters | UAPGE + platform toolchains | Install/upgrade/uninstall/rollback and signing policy |
| AEDS-08 | Android package adapter | Android Forge / UAPGE | APK build, ABI/API and physical-device acceptance |
| AEDS-09 | Durable publication adapters | Delivery Control Plane | Immutable GitHub Release / OCI / local-store publication and digest verification |
| AEDS-10 | Offline cold-install validation | AEDS-03..08 | Network-disabled install, launch, update and rollback |
| AEDS-11 | Delivery dashboard / API | Delivery Control Plane / Artifact Workbench; UCEF only after separate integration | Searchable delivery inventory and evidence-linked state |
| AEDS-12 | Customer handover generation | AEDS-02..11 | Profile-specific handover pack and acceptance record |

## 2. Prioritized sequence

### Phase 0 — Baseline and integration
- Delivery Control Plane foundation is merged (PR #377); consume it as the canonical delivery authority.
- Keep the Artifact Atlas independent and versioned.
- HyperCompress MVP is merged (PR #375); consume it through adapters and keep compression ownership in HyperCompress.
- Reconcile Artifact Workbench, UAPGE, WBR and Runtime contracts. UCEF PR #376 is closed unmerged and is not an assumed dependency.

### Phase 1 — Reliable file delivery
- Validate manifest creation and exact inventory verification.
- Integrate archive generation and safe extraction.
- A source-bundle vertical slice is implemented as a candidate in `tools/ekta_aeds.py`; exact-head CI remains pending.
- Harden archive handling: duplicate paths, cross-platform traversal, resource quotas and atomic extraction.
- Produce reproducible source bundles with README, license state, manifest and checksums.
- Test corruption, tampering, traversal, symlink and extra-file cases.

### Phase 2 — Direct-use outputs
- Implement singleton HTML export from web projects.
- Implement static web and PWA exports.
- Add browser automation smoke tests and offline network-blocked tests.

### Phase 3 — Portable and installed applications
- Implement portable directory and launcher profiles.
- Implement platform setup packages through UAPGE.
- Add install, upgrade, uninstall and rollback tests on clean target environments.

### Phase 4 — Durable distribution and operations
- Add GitHub Release and OCI/ORAS publication adapters.
- Add local content-addressed store and USB export.
- Add signature / provenance verification, SBOM and vulnerability gates.
- Add searchable delivery inventory, expiry and maintenance workflows.

## 3. Acceptance matrix

| Test ID | Test | PASS evidence |
|---|---|---|
| AEDS-T01 | Manifest schema | JSON Schema validator output tied to manifest version |
| AEDS-T02 | Inventory completeness | Verifier reports exact match; no missing or unlisted files |
| AEDS-T03 | Integrity | Tampered byte causes verification failure |
| AEDS-T04 | Unsafe paths | Traversal and disallowed symlinks rejected |
| AEDS-T05 | Archive safety | Extraction limits, traversal, symlink and duplicate-path tests pass |
| AEDS-T06 | Singleton HTML | Supported browser matrix passes; network isolation verified for offline claim |
| AEDS-T07 | Portable relocation | Package launches after relocation to a different absolute path |
| AEDS-T08 | Installer lifecycle | Install, update, uninstall and rollback pass on clean VM/device |
| AEDS-T09 | Android compatibility | ABI/API, signing and physical-device tests pass |
| AEDS-T10 | Publication | Durable URL, immutable version and digest re-fetch verified |
| AEDS-T11 | License policy | Every redistributed component has explicit compatible license decision |
| AEDS-T12 | Reproducibility | Rebuild evidence and toolchain/dependency locks recorded |

## 4. Status vocabulary

- `PASS`: exact test executed and evidence recorded.
- `FAIL`: executed test failed.
- `NOT RUN`: test has not been executed.
- `BLOCKED`: prerequisite, permission, license, toolchain or target is unavailable.

Do not use percentages or maturity labels to imply implementation without test evidence.

## 5. Release criteria

AEDS v0.1 atlas release requires:
- Atlas files and registry schema consistency.
- Cross-links to existing Delivery Control Plane and related systems.
- No duplicate registry or conflicting lifecycle authority.
- Documentation link validation.
- Exact-head CI for the stacked branch.

AEDS v0.2 implementation release additionally requires executable archive and singleton-HTML adapters with unit and integration tests. Installer and portable support must remain separately versioned until their target tests pass.

## 6. Current implementation snapshot — 2026-12-23

| Component | Evidence state | Boundary |
|---|---|---|
| Delivery Control Plane | MERGED — PR #377 | Canonical manifest, inventory and lifecycle authority |
| HyperCompress | MERGED — PR #375 | Local multi-engine archive implementation; extraction hardening remains |
| AEDS Artifact Atlas | MERGED — PR #391 | Taxonomy, profiles, architecture and staged adapter plan |
| AEDS source-bundle CLI | IMPLEMENTED_UNVALIDATED — PR #433 | `.ekpak` source archive plus canonical delivery manifest |
| Delivery manifest evidence semantics | Corrected in PR #433; exact-head CI pending | Manifest generation starts NOT_RUN; CLI records PASS after verification |
| UCEF | CLOSED_UNMERGED — PR #376 | Not a required runtime dependency |
| Installers, portable launchers, publication | NOT_IMPLEMENTED | Separate target-specific adapters and acceptance gates required |

PR #433 is a draft and is not merged. The last evidenced full-repository CI run is bound to commit `46d7aa8e5cb3e3534aeb606c6c7145fb13af8d56`; later changes require exact-head revalidation.