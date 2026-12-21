# SOURCE — External Source and Artifact Registry

**Version:** 0.1.0  
**Status:** FOUNDATION  
**Scope:** Hybrid source discovery, metadata, licensing, artifact acquisition, integrity verification and controlled integration.

SOURCE is EKTA's governed intake layer for external software, models, model weights, datasets, runtimes, engines, agents, generators, hardware toolchains and documentation. It complements existing EKTA authorities; it does not create a second plugin runtime, agent registry, processing-engine registry, taxonomy, graph or execution broker.

## Existing authorities reused

- `docs/SOURCE_TOOLS.md` and the `ekta-sources` CLI for local archive inspection and source operations.
- `orchestration/plugins.yml` for plugin/tool adapters.
- `orchestration/agents.yml` and `docs/AGENT_ECOSYSTEM/` for agent profiles and governance.
- Processing-engine architecture and existing engine registries for execution capability.
- EKTA taxonomy, evidence/provenance, schemas, graph and repository integration map as canonical authorities.
- `docs/INVENTION_FACTORY/OPEN_SOURCE_AND_PROVENANCE.md` and current license policy for reuse decisions.

## Coverage model

| Domain | Included resource classes |
|---|---|
| AI models | LLM, vision, embedding, multimodal, speech, audio, video, image, 3D |
| Generative systems | image/video/audio/music/3D generators, node graphs, model serving |
| Agent systems | agent frameworks, tool routers, MCP servers, workflow engines |
| Engineering engines | CAD, CAE, EDA, simulation, numerical and scientific computing |
| Robotics | ROS, simulation, perception, planning, control, digital twins |
| Hardware intelligence | TinyML, edge inference, FPGA/RTL tools, EDA, firmware and board toolchains |
| Data | datasets, benchmarks, vector stores, search and ingestion systems |
| Operations | packaging, runtimes, local inference, observability and deployment |

## Acquisition modes

1. **METADATA_ONLY** — source identity, upstream URL, version and review state; no code or binary is copied.
2. **GIT_REFERENCE** — pinned upstream repository/commit or submodule; requires license and security review.
3. **SOURCE_VENDOR** — selected source copied with required license, copyright and NOTICE files.
4. **RELEASE_ARTIFACT** — versioned binary/model/data artifact stored outside ordinary Git when large.
5. **LOCAL_CACHE** — verified artifact cached in a user-controlled local store.
6. **ADAPTER** — a bounded integration to an existing EKTA runtime authority.

Large model weights, datasets and generated binaries do not belong in ordinary Git history. Use a user-controlled artifact store, Git LFS or an appropriate object store, with manifests and hashes committed to Git.

## Required lifecycle

`DISCOVERED → METADATA_RECORDED → LICENSE_REVIEWED → VERSION_PINNED → ACQUIRED → HASH_VERIFIED → SECURITY_REVIEWED → TESTED → ADAPTER_APPROVED → INTEGRATED`

A resource may stop at any stage. Missing evidence is represented explicitly; it must never be inferred as approval.

## License and safety rules

- A repository license does not automatically cover model weights, datasets, hosted services, fonts, media, trademarks or third-party assets.
- Record code, model, data and documentation terms separately when they differ.
- Preserve upstream LICENSE, COPYING, NOTICE, copyright and attribution requirements.
- Record commercial-use, redistribution, modification, attribution, copyleft, network-use and use-restriction terms.
- `UNVERIFIED`, `NOASSERTION`, missing license and custom terms are not equivalent to permissive open source.
- No artifact is executed merely because it is registered or downloaded.
- No agent, workflow, plugin, firmware flasher or physical-control adapter is enabled by registry presence.

## Offline readiness

A source is **offline-ready** only when all required runtime dependencies, pinned package artifacts, model/data assets, configuration and compatible hardware/runtime are present and validated. Metadata and source code alone do not satisfy this condition.

Offline readiness states:
- `METADATA_ONLY`
- `SOURCE_AVAILABLE`
- `RUNTIME_AVAILABLE`
- `MODEL_OR_DATA_AVAILABLE`
- `OFFLINE_TESTED`

## Validation

The catalog is an intake inventory, not an endorsement. Each candidate requires dated source verification, pinned release/commit, license review, checksum, platform matrix, security review and workload-specific tests before promotion.

## Related EKTA systems

- [Local Source Tools](../docs/SOURCE_TOOLS.md)
- [Agent Ecosystem](../docs/AGENT_ECOSYSTEM/README.md)
- [Processing Engine Architecture](../docs/PROCESSING_ENGINE_ARCHITECTURE.md)
- [Hardware Engineering](../docs/HARDWARE_ENGINEERING/README.md)
- [Robotics & Intelligent Manufacturing](../docs/ROBOTICS_MANUFACTURING_FACTORY/README.md)
- [Open-source provenance policy](../docs/INVENTION_FACTORY/OPEN_SOURCE_AND_PROVENANCE.md)

## Artifact pipeline architecture

See [Artifact Pipeline Architecture](architecture/ARTIFACT_PIPELINE.md) for the adapter strategy using Hugging Face Hub, DVC, OCI/ORAS, content-addressed caching and offline bundle verification. These are complementary protocols, not competing registries.


## Compute Engine Atlas and Controlled Acquisition

See [Compute Engine Atlas](compute-atlas/README.md), [Base Engine Selection](compute-atlas/ENGINE_SELECTION.md), [Capability Gap Matrix](compute-atlas/CAPABILITY_GAP_MATRIX.md), [Acquisition Policy](compute-atlas/ACQUISITION_POLICY.md), [Repository Acquisition Set](compute-atlas/repository-set.json) and [Model Candidates](compute-atlas/model-candidates.json). The downloader and manual GitHub Actions workflow acquire bounded public source archives into temporary artifacts; raw archives are not committed into EKTA history.


## RAKE — Resource Acquisition & Knowledge Engine

The manifest-driven RAKE CLI provides governed HTTP(S) acquisition, resumable transfer, SHA-256 content-addressed deduplication, verification and explicit safe archive extraction. It reuses the existing GitHub snapshot worker (`SOURCE/scripts/source_fetcher.py`) and AI Foundry model acquisition gate; it does not replace those adapters. See [`SOURCE/RAKE/README.md`](RAKE/README.md), [`SOURCE/scripts/resource_engine.py`](scripts/resource_engine.py) and [`SOURCE/schemas/resource-manifest.schema.json`](schemas/resource-manifest.schema.json). Large binary payloads remain outside ordinary Git history.


## Unified Resource Registry Projection

See [Resource Registry](registry/RESOURCE_REGISTRY.md). The projection combines the canonical SOURCE catalog, design and office manifests, and acquisition evidence into one searchable index. It is generated by `SOURCE/scripts/resource_registry.py`; it does not replace or mutate those source authorities. The current snapshot is `SOURCE/registry/resource-registry.snapshot.json`. Duplicate URLs are reported, not silently deleted. Temporary Actions artifacts remain explicitly temporary until a verified GitHub Release or external object-store copy exists.
