# EKTA Delivery Control Plane

**Status:** IMPLEMENTATION CANDIDATE — v1 control-plane foundation  
**Authority:** additive delivery metadata; existing subsystem registries remain authoritative for domain-specific facts.

## Purpose

Turn any EKTA capability or project output into a traceable, verifiable and reproducible delivery. Delivery is not synonymous with a download link. A delivery has an identity, source revision, target profile, artifact inventory, integrity evidence, validation state, handoff instructions and lifecycle.

## Lifecycle

`DISCOVERED → PLANNED → BUILT → PACKAGED → VERIFIED → PUBLISHED → INSTALLED → ACCEPTED → MAINTAINED → RETIRED`

A state is earned by evidence, not by documentation wording. `PUBLISHED` requires a durable location and immutable version. `INSTALLED` requires a target-specific install result. `ACCEPTED` requires named acceptance checks and their results. `MAINTAINED` requires an owner and support/update policy.

## Architecture

```text
Domain registries / project records / capability catalogues
                         |
                  Delivery Resolver
                         |
             Delivery Plan + Target Profile
                         |
        Build / Package / Export Adapters
                         |
              Artifact Manifest
                         |
           Hash + Schema + Policy Verify
                         |
             Publication Adapters
      GitHub Release | OCI/ORAS | local | USB
                         |
             Install / Import Adapters
                         |
           Acceptance + Rollback Evidence
                         |
           Delivery Registry / Ledger
```

This control plane coordinates; it does not replace Git, package managers, OCI registries, model hubs, DVC, Git LFS or domain-specific build systems.

## Delivery classes

| Class | Typical output | Primary delivery modes |
|---|---|---|
| SOURCE | repository snapshot, source archive, patch | Git, source archive, mirror |
| BINARY | executable, library, firmware image | platform archive, package manager, release asset |
| APPLICATION | desktop, web, PWA, Android app | installer, static bundle, APK, hosted/local runtime |
| RUNTIME | service, container, environment | wheelhouse, OCI image, runtime bundle |
| MODEL | weights, tokenizer, config, quantization | model registry, content-addressed store, offline pack |
| DATA | database, dataset, graph, index | snapshot, SQLite/Parquet, DVC/OCI |
| KNOWLEDGE | atlas, docs, schemas, ontology | docs site, PDF/EPUB, offline knowledge pack |
| MEDIA | image, audio, video, animation, project file | original files, codec-aware bundle, editable project |
| HARDWARE | BOM, CAD, PCB, firmware, test report | engineering dossier, fabrication package, controlled flash bundle |
| SERVICE | deployment, integration, support, training | handover package, runbook, acceptance record |

## Delivery profiles

- `source-portable`: source and metadata, no implicit dependency download.
- `developer`: source, dev dependencies/lock, test commands, contribution guide.
- `runtime-online`: runtime plus pinned dependencies, online services explicitly declared.
- `offline-cold-install`: all legally redistributable dependencies, exact platform profile, hashes, install and rollback scripts, network-disabled test evidence.
- `portable-usb`: relocatable layout, no machine-specific absolute paths, integrity check, recovery guide.
- `container`: OCI image reference by digest, SBOM, provenance and runtime constraints.
- `mobile-android`: Android ABI/API constraints, APK/AAB or Termux profile, permissions and device test evidence.
- `model-local`: runtime compatibility, model revision, quantization, tokenizer/config, license gate, hardware envelope.
- `documentation`: source docs plus optional rendered PDF/HTML/EPUB, version and link check.
- `customer-handover`: deliverables, access, operator guide, backup/export, known limitations, acceptance and support terms.

A profile is a contract, not proof that its output exists.

## Required delivery record

Each record must identify: stable delivery ID; title; class; version; source repository and immutable commit; target profile/platform/architecture; artifacts with relative path, byte size and SHA-256; license/redistribution state; build and validation evidence; publication location; installation/rollback instructions; owner; lifecycle status; known limitations.

The JSON Schema in `schemas/delivery-manifest.schema.json` defines the v1 manifest. The registry in `config/delivery/delivery-registry.json` defines classes, profiles and adapter boundaries.

## Initial executable tool

`python tools/delivery/ekta_delivery.py manifest --root DIST --output delivery.json --delivery-id EXAMPLE-DELIVERY-001 --name "Example" --kind SOURCE --version 0.1.0 --source-revision <commit>`

`python tools/delivery/ekta_delivery.py verify --root DIST --manifest delivery.json`

The tool inventories regular files and checks their byte size and SHA-256. It rejects symlinks and unsafe paths. It does not claim to build, sign, publish, install or certify an artifact.

## Acceptance gates

1. **Identity:** stable ID, version, source commit and target profile are present.
2. **Completeness:** every declared file exists; no undeclared file is silently treated as delivered.
3. **Integrity:** SHA-256 and size match.
4. **Policy:** license and redistribution decision are explicit; secrets and private data are excluded.
5. **Reproducibility:** build recipe, toolchain and dependency locks are recorded.
6. **Compatibility:** platform/architecture/runtime requirements are stated and tested.
7. **Security:** archive extraction, installer, SBOM and vulnerability checks are appropriate to the class.
8. **Operation:** install, update, uninstall, backup and rollback paths are documented where applicable.
9. **Acceptance:** named checks pass on the target environment.
10. **Publication:** immutable version and durable artifact location are recorded.

## Boundaries and honest status

- A Git commit is source delivery, not a binary release.
- A GitHub Actions artifact is temporary CI output, not durable publication.
- A checksum proves integrity against the recorded digest, not publisher authenticity.
- A successful build does not prove installation or offline operation.
- Model weights, customer data, secrets and large datasets must not be copied into public Git by default.
- Hardware actuation, firmware flashing and destructive data migration remain explicitly authorized operations.
- v1 currently provides manifest creation and verification only. Publication, signing, installers, multi-platform packaging and acceptance automation are adapters to implement in later increments.
