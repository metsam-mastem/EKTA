# AEDS Architecture and Interfaces

## 1. Processing model

```text
User intent / project output / CI build result
                  |
          Artifact Request
                  |
       Artifact Type Resolver
                  |
    Atlas + Capability Registry
                  |
        Delivery Plan Compiler
                  |
      Trusted Build Adapter (optional)
                  |
       Normalization / Conversion
                  |
       Package Adapter Selection
                  |
     Manifest + Policy + Provenance
                  |
       Verification and Test Gates
                  |
      Publication / Transfer Adapter
                  |
      Install / Import / Handover
                  |
       Acceptance + Maintenance
```

The request resolver identifies the requested output class, source workspace, target platform, runtime constraints, packaging form, license restrictions and required evidence. It must not infer that an adapter exists merely because the requested format appears in the atlas.

## 2. Core records

### Artifact request

Required fields:
- `request_id`: stable request identifier.
- `artifact_class`: SOURCE, BINARY, APPLICATION, RUNTIME, MODEL, DATA, KNOWLEDGE, MEDIA, HARDWARE or SERVICE.
- `source_ref`: repository/workspace and immutable revision where available.
- `target_profile`: delivery profile identifier.
- `output_formats`: requested formats and variants.
- `constraints`: OS, architecture, runtime, network, size, license and resource limits.
- `acceptance_checks`: explicit checks required before delivery.

### Artifact descriptor

- Stable artifact ID and semantic version.
- Format, media type, encoding and container format.
- Source revision and transformation history.
- Byte size, SHA-256 and optional stronger signature evidence.
- Runtime / platform compatibility.
- License and redistribution decision.
- Build adapter and toolchain versions.
- Validation results and evidence references.

### Delivery record

The existing `schemas/delivery-manifest.schema.json` is the canonical v1 delivery manifest. AEDS must extend it additively through a versioned schema migration; it must not create a competing manifest format.

## 3. Adapter contracts

Adapters are trusted, explicit implementations. Each adapter declares:
- `adapter_id`, semantic version and implementation revision.
- Accepted artifact classes and source formats.
- Produced formats and target profiles.
- Required tools, runtime and dependencies.
- Network and filesystem permissions.
- Determinism / reproducibility properties.
- License and redistribution constraints.
- Validation command and evidence output.
- Failure modes and rollback behavior.

Adapter lifecycle: `PROPOSED → REGISTERED → VALIDATED → AVAILABLE → DEPRECATED → RETIRED`. Promotion to AVAILABLE requires a passing test suite and supported target evidence.

## 4. Control-plane separation

- Git is authoritative for source revisions and source changes.
- SOURCE / RAKE remains authoritative for acquisition provenance and safe extraction.
- Domain engines remain authoritative for native source projects (for example CAD, media, Android or model projects).
- AEDS owns delivery contracts, target profiles, package recipes and delivery evidence.
- UAPGE owns installer and portable deployment workflows.
- EKTA Runtime remains the trusted adapter invocation boundary. UCEF PR #376 is closed unmerged; its capability/run-ledger functions are a future integration option, not an available dependency for this AEDS slice.
- HyperCompress owns compression-engine implementation and archive integrity behavior.
- GitHub Releases, OCI registries and local stores own published bytes at their respective destinations.

## 5. Security and policy requirements

1. Never execute an acquired or imported payload automatically.
2. Reject path traversal, symlinks where unsafe, archive bombs, duplicate archive paths and decompression-limit violations.
3. Keep secrets, private data, model weights and large datasets out of public Git unless explicitly licensed and approved.
4. Require license and redistribution state; UNKNOWN blocks redistribution.
5. Hash every packaged file; signatures establish publisher authenticity only when signing keys and verification policy are configured.
6. Treat setup scripts as executable code: review, pin dependencies, expose requested permissions and provide uninstall / rollback.
7. Do not claim offline operation without network-disabled cold-start tests.
8. Keep target-specific installers separate from portable archives and source bundles.
9. Record SBOM and vulnerability results for binary/runtime deliveries where supported.
10. Require explicit authorization for firmware flashing, hardware actuation and destructive migrations.

## 6. Failure semantics

Use only `PASS`, `FAIL`, `NOT RUN`, `BLOCKED` for test state. Missing adapters, unavailable toolchains, unknown licenses, unsupported architectures and absent target devices are BLOCKED or NOT RUN, never PASS.

A package is not PUBLISHED until durable immutable storage is confirmed. A package is not INSTALLED until a target-specific installation test succeeds. A package is not ACCEPTED until the named acceptance criteria are met.
