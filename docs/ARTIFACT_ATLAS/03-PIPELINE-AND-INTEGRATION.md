# Artifact Build, Packaging and Delivery Pipeline

## 1. Pipeline stages

1. **Resolve** — identify source revision, requested output, target profile and constraints.
2. **Plan** — select trusted build / conversion / packaging adapters; enumerate required dependencies and evidence.
3. **Build** — produce native outputs in a bounded workspace.
4. **Normalize** — standardize filenames, metadata, directory layout and media types without changing payload semantics.
5. **Package** — create singleton, directory, portable, archive, installer, container or platform package as selected.
6. **Inventory** — create manifest with path, byte size and SHA-256 for each payload file.
7. **Verify** — validate schema, exact file inventory, integrity, licenses, dependencies and security policy.
8. **Test** — run target-specific smoke, installation, offline, rollback and compatibility checks.
9. **Publish** — transfer to durable immutable storage and record the destination.
10. **Handover** — provide files, setup instructions, operator guide, limitations and acceptance evidence.
11. **Maintain** — track updates, revocation, vulnerability response and end-of-life.

## 2. Packaging adapter matrix

| Adapter ID | Input | Output | State |
|---|---|---|---|
| `aeds.manifest.sha256` | Directory | Delivery manifest | Implemented in Delivery Control Plane; AEDS source-bundle integration is under exact-head CI validation |
| `aeds.archive.zip` | Directory | ZIP-compatible archive | HyperCompress is merged; ZIP adapter is not yet implemented or claimed |
| `aeds.archive.tar` | Directory | TAR-compatible `.ekpak` | HyperCompress is merged; AEDS source-bundle integration candidate exists; extraction hardening remains |
| `aeds.html.singleton` | Web project | Single HTML | NOT IMPLEMENTED as a verified general-purpose builder |
| `aeds.web.static` | Web project | Static directory | Existing project-specific builders; no universal adapter claim |
| `aeds.pwa.bundle` | Web project | PWA bundle | Existing Artifact Workbench / platform projects; universal export adapter pending |
| `aeds.portable.directory` | App + runtime | Relocatable directory | NOT IMPLEMENTED as a universal adapter |
| `aeds.windows.setup` | Windows build | EXE / MSI | NOT IMPLEMENTED |
| `aeds.linux.package` | Linux build | AppImage / DEB / RPM | NOT IMPLEMENTED |
| `aeds.android.apk` | Android project | APK / AAB | Project-specific CI exists; generalized AEDS adapter pending |
| `aeds.oci.image` | Runtime build | OCI image | NOT IMPLEMENTED in AEDS |
| `aeds.knowledge.offline` | Docs / data | Offline knowledge pack | Design only; index and DB adapters pending |

## 3. EKTA integration map

| Existing system | Integration contract | Prohibited duplication |
|---|---|---|
| Delivery Control Plane | Manifest, delivery identity, lifecycle and verification | Second delivery manifest / lifecycle registry |
| HyperCompress | Archive engine adapter, archive inspection and safe extraction | New competing compression subsystem |
| Artifact Workbench | Import / edit / preview / export source project | Duplicate browser editor |
| UAPGE | Setup and portable deployment adapter | New installer authority |
| UCEF (PR #376 closed unmerged) | Potential future capability registration and run linkage | Do not assume UCEF runtime availability or create a substitute execution ledger |
| WBR / Universal Workbench | Workspace and build task contract | New general-purpose task runtime |
| EKTA Runtime | Trusted adapter invocation and API | Arbitrary shell or dynamic plugin execution |
| SOURCE / RAKE | Source acquisition and provenance | Duplicate acquisition registry |
| GitHub Actions | CI build staging and validation | Treating expiring Actions artifacts as releases |

## 4. Delivery bundle composition

A delivery bundle may include the following files depending on profile:

```text
<delivery-id>/
  payload/                 # actual product files
  manifest/
    delivery.json          # canonical EKTA Delivery Control Plane manifest
    checksums.sha256       # optional conventional checksum list
    sbom.spdx.json         # where applicable
    provenance.json        # source/build/toolchain evidence
  setup/                   # installer scripts/packages, only when supported
  launch/                  # portable launchers, only when supported
  docs/
    README.md
    INSTALL.md
    UPDATE.md
    UNINSTALL.md
    ROLLBACK.md
    SECURITY.md
    LICENSES/
  evidence/
    tests.json
    compatibility.json
    install-results/
```

Do not create empty placeholder files to imply support. Omit inapplicable directories or mark the corresponding capability as NOT IMPLEMENTED.

## 5. Version and reproducibility

- Delivery ID is stable across revisions; delivery version changes when payload or contract changes.
- Source revision is immutable and recorded.
- Build toolchain and dependency locks are recorded.
- Manifest is generated after payload construction.
- The verifier compares declared and actual inventories, rejecting extra or missing files.
- Rebuilds should be compared by digest where deterministic output is expected.
- Release assets should be immutable or have recorded digest and revision history.

## 6. Handover output contract

The user-facing delivery response should report:
- Artifact names and exact formats.
- Target OS / architecture and runtime.
- File sizes and SHA-256.
- Setup / launch / uninstall instructions.
- Online / offline dependency requirements.
- Test status and evidence.
- Known limitations and blocked features.
- Durable download / publication links only after destination verification.

A file is not considered delivered merely because a build job started or an artifact was staged temporarily.
