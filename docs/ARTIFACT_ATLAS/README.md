# EKTA Artifact Engineering & Delivery System (AEDS)

**Identifier:** `EKTA-AEDS`  
**Atlas identifier:** `EKTA-ARTIFACT-ATLAS`  
**Version:** `0.1.0`  
**Maturity:** documented atlas plus a partial source-delivery implementation candidate; all adapter availability remains evidence-gated.  
**Language:** Persian-first documentation may be added alongside this canonical technical index.

## Purpose

AEDS defines how EKTA creates, transforms, validates, packages, installs, publishes, transfers and hands over digital and engineering artifacts. It covers outputs from a single HTML document to source projects, portable applications, installers, APKs, model/data packs, media projects and hardware fabrication dossiers.

AEDS is a specialized artifact-domain subsystem. It owns the versioned artifact taxonomy, format profiles and adapter descriptors. Delivery identity, manifest contracts, lifecycle, integrity verification and acceptance state remain owned by the EKTA Delivery Control Plane. AEDS consumes those interfaces and does not create a competing delivery lifecycle or manifest authority.

## Canonical components

| Component | Responsibility | Authority |
|---|---|---|
| Artifact Atlas | Formats, capabilities, constraints, compatibility and packaging knowledge | `docs/ARTIFACT_ATLAS/` |
| Delivery Control Plane | Delivery identity, lifecycle, manifest, integrity and acceptance state | `docs/DELIVERY/`, `config/delivery/`, `tools/delivery/` |
| Artifact Resolver | Resolve requested output and target profile into a delivery plan | Planned adapter |
| Build Adapter Registry | Bind trusted builders to artifact classes and target profiles | Existing engine registries plus AEDS adapter descriptors |
| Package Adapter Registry | Archive, compression, single-file, portable, installer and platform package adapters | AEDS |
| Verification Pipeline | Schema, inventory, hash, policy, compatibility and runtime checks | Delivery CLI plus future validators |
| Publication Adapters | GitHub Releases, OCI/ORAS, local store, USB and approved external targets | Delivery Control Plane |
| Install / Import Adapters | Install, import, launch, update, uninstall and rollback | UAPGE / platform-specific tools |
| Evidence Ledger | Bind source revision, build, tests, package and acceptance evidence | Existing EKTA evidence/change-ledger authorities |

## System boundary

AEDS coordinates and records delivery. It is not a universal compiler, runtime, package manager, binary repository or installer by itself. A capability is considered available only when its adapter is implemented, dependencies are declared, tests pass and target evidence exists.

## Existing EKTA systems to reuse

- **EKTA Delivery Control Plane** — manifest, SHA-256 inventory, lifecycle and policy.
- **HyperCompress** — merged local multi-engine lossless packaging engine (PR #375); AEDS source-bundle integration is under exact-head validation.
- **Artifact Workbench** — browser-based artifact intake, editing, preview and project export.
- **UAPGE** — installer and portable package generation target.
- **Universal Workbench / WBR** — workspace and build-task orchestration.
- **UCEF** — proposed capability/run integration; PR #376 is closed unmerged, so it is not assumed to be available at runtime.
- **EKTA Runtime** — trusted execution adapters and API boundary.
- **SOURCE / RAKE** — acquisition, source provenance and safe extraction.
- **Git / GitHub Actions** — source history, CI and temporary build staging; Actions artifacts are not durable releases.

No duplicate global registry, execution engine, source index, graph database or package manager is introduced.

## Documentation map

- [Architecture and system boundaries](01-ARCHITECTURE.md)
- [Artifact format and delivery profile atlas](02-FORMATS-AND-PROFILES.md)
- [Build, package, verify and delivery pipeline](03-PIPELINE-AND-INTEGRATION.md)
- [Implementation plan and acceptance matrix](04-IMPLEMENTATION-PLAN.md)
- [Runtime implementation: source delivery](05-RUNTIME-IMPLEMENTATION.md)
- [Delivery Control Plane](../DELIVERY/README.md)

## Current evidence state

- Delivery manifest creation and verification CLI: implemented on the parent delivery-control-plane workstream; exact-head CI currently requires re-evaluation.
- Artifact format taxonomy and target profile mapping: documented in this atlas.
- AEDS source-bundle pipeline: implementation candidate in `tools/ekta_aeds.py`; exact-head tests pending.
- Native installers, portable launchers, single-file HTML generation, APK/EXE compilation, signing, durable publication and offline cold-install: not established by this atlas; each remains NOT IMPLEMENTED until adapter code and target tests exist.
- No release or merge is implied by documentation or registry presence.
