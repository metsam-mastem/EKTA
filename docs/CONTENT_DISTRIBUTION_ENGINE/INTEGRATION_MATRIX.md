# CDX Integration Matrix

| EKTA subsystem | CDX consumes | CDX provides | Must not duplicate |
|---|---|---|---|
| HyperCompress | Archive/codec operations | Package requests and profiles | Compression engine |
| Delivery Control Plane | Canonical delivery identity/manifest | Transfer evidence references | Delivery lifecycle/manifest authority |
| AEDS / Artifact Atlas | Artifact classes and target profiles | Transfer adapter capability | Artifact taxonomy/package registry |
| UAPGE | Portable/installer deployment | Verified input package | Installer authority |
| JARYAN Android Forge | Android project/build contracts | APK transfer and receipt | APK build/sign authority |
| QR_FAST_RESPONSE | QR decode/security adapters | Session bootstrap descriptor | QR decoding registry |
| Knowledge Intelligence | RAG retrieval and provenance | Verified artifact metadata and ingestion events | General RAG runtime |
| Plugin Orchestration | Capability policy and audit | Bounded tool descriptors | Permission authority |
| EKTA Runtime | API and trusted invocation boundary | CDX service adapter | General runtime |
| Git / SOURCE / RAKE | Source revision and acquisition evidence | Content digest and package receipt | Git history/source acquisition |
| Database tools | Snapshot/export APIs | Portable/distributed transfer adapter | Database transaction engine |
| Boot/image toolchains | Target-specific image build | Opaque image delivery and verification | Kernel/bootloader builder |

## 1. External product patterns

Zapya and SHAREit are benchmark references for nearby sharing UX, not dependencies. Extract interaction patterns only: pairing, discovery, group transfer, bulk selection, progress, receiver confirmation and cross-platform handoff.

## 2. Protocol and format references

- Zstandard format: RFC 8878.
- Zstandard seekable frames: Meta/Facebook Zstandard seekable-format documentation.
- QR Code: ISO/IEC 18004.
- Git: Git object and tree model.
- Linux boot: firmware → bootloader → kernel/initramfs → root filesystem; target-specific.
- Android boot images and APK: separate artifact types and validation workflows.

## 3. Implementation ownership sequence

1. Reconcile current AEDS PR #433 and HyperCompress / Delivery Control Plane integration before adding executable code.
2. Add CDX transfer-session schema only after reviewing the canonical schema and repository schema conventions.
3. Build a Python reference vertical slice that reuses current packaging and manifest tools.
4. Introduce Rust behind a conformance-tested adapter.
5. Add transport providers independently.
6. Add QR pairing by reusing QR_FAST_RESPONSE.
7. Add optional CAS and RAG/MCP projections under existing policy.
8. Keep fractal, optical bulk transfer, blockchain anchoring and bootable-image generation experimental or delegated until validated.

This integration matrix is a proposal; capability status must be reconciled with current code and exact-head CI before promotion.
