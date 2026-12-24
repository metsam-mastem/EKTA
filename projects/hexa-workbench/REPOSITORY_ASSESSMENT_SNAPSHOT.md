# Repository Intelligence Assessment Snapshot — 2026-12-24

**Workflow:** EKTA Repository Intelligence Assessment  
**Run:** [51491378159](https://github.com/metsam-mastem/EKTA/actions/runs/51491378159)  
**Run manifest ID:** `20261224T022616Z`  
**Evidence artifact:** `ekta-repository-assessment-51491378159`  
**Branch revision assessed:** `8778e29aa0e69f443ab18ee5ade839bea396b64d`

## 1. Execution result

| Metric | Result |
|---|---:|
| Register rows | 100 |
| Metadata records captured | 100 |
| Fetch failures | 0 |
| Source clones | 0 |
| Installs/builds/executions | 0 |
| License approvals | 0 |
| Artifact retention | 90 days |

This workflow is a metadata-only assessment. It does not download source code, model weights, LFS objects, submodules, release assets or dependencies. The uploaded artifact contains timestamped JSON/CSV metadata and a run manifest; it is not an offline source bundle.

## 2. Category coverage

| Category | Records |
|---|---:|
| Document parsing | 9 |
| Vector databases | 8 |
| Workflow orchestration | 6 |
| Search engines | 5 |
| Observability | 4 |
| OCR | 4 |
| Web crawling | 4 |
| RAG frameworks | 3 |
| Graph databases | 3 |
| Semantic web | 3 |
| Agent memory | 3 |
| Other categories | 48 |

The 100-row assessment spans RAG, multimodal ingestion, document parsing, OCR, crawling, lexical/vector/graph retrieval, memory systems, MCP, orchestration, evaluation and observability.

## 3. License metadata snapshot

| GitHub SPDX metadata | Count |
|---|---:|
| Apache-2.0 | 49 |
| MIT | 25 |
| NOASSERTION | 14 |
| BSD-3-Clause | 3 |
| AGPL-3.0 | 3 |
| NO_LICENSE_DETECTED | 2 |
| GPL-3.0 | 2 |
| MPL-2.0 | 1 |
| LGPL-3.0 | 1 |

A GitHub SPDX field is not a legal review. Model weights, datasets, documentation, fonts, media, dependencies and third-party assets may have separate terms. The 14 `NOASSERTION` and 2 `NO_LICENSE_DETECTED` entries require manual investigation. Copyleft entries require compatibility review for the intended distribution model.

## 4. High-priority technical candidates

These are candidates for isolated compatibility spikes, not approved dependencies.

| Capability | Candidate projects | Proposed evaluation |
|---|---|---|
| Multimodal/document RAG | RAG-Anything, RAGFlow, LightRAG | Compare with EKTA's existing parser, evidence and graph contracts |
| Parsing | Docling, MarkItDown, Unstructured, Marker, Apache Tika | Persian/English PDFs, Office files, layout/table preservation, memory and throughput |
| Vector/local retrieval | Qdrant, LanceDB, Chroma, FAISS | Local storage, RAM/CPU footprint, filtering, rebuild and offline behavior |
| OCR | Surya, Tesseract, RapidOCR, PaddleOCR | Persian/English OCR accuracy, CPU/ARM64 support and document layout |
| Web extraction | Crawl4AI, Scrapy, Playwright, Trafilatura, Crawlee | Static-first routing, browser escalation, robots/terms and rate limits |
| Workflow orchestration | LangGraph, LlamaIndex Workflows, Temporal, Prefect, Dagster, Kestra | Reuse existing deterministic planner; compare durable job execution only where a scheduler gap is proven |
| Knowledge/memory | Cognee, Graphiti, Mem0, Zep, Letta | Adapter-only evaluation against canonical EKTA IDs, provenance and access controls |
| Evaluation/observability | Ragas, DeepEval, promptfoo, Giskard, OpenTelemetry, Phoenix | Frozen benchmark sets, traceability, security regression and latency/resource measurement |

## 5. Triage score interpretation

The assessment score is a transparent weighted heuristic using EKTA fit, maintenance recency, ecosystem signal, license clarity and repository footprint. It is not a quality, security, correctness, adoption or commercial-compatibility verdict. Stars/forks are discovery signals only.

## 6. HEXA acquisition pipeline

1. Filter candidates by required capability and platform profile.
2. Inspect exact upstream repository, release and commit.
3. Review code, model, data and documentation licenses separately.
4. Record dependency closure, size, CPU architecture and runtime compatibility.
5. Create a pinned SOURCE/RAKE acquisition record.
6. Download in bounded batches to staging; do not install or execute during acquisition.
7. Verify SHA-256/signatures and preserve LICENSE/NOTICE/copyright records.
8. Import approved artifacts into Offline Vault or a durable external store.
9. Run isolated smoke tests and benchmark against EKTA acceptance criteria.
10. Promote only verified adapter references into the workbench catalog.

## 7. Canonical reuse

- Discovery and metadata assessment: `tools/repository_harvester/`
- Candidate register: `docs/RAG/SOURCE_REGISTER.csv`
- Assessment workflow: `.github/workflows/ekta-repository-assessment.yml`
- Governed acquisition: `SOURCE/scripts/resource_engine.py` (RAKE) and existing source/model adapters
- Verified local artifact storage: `tools/offline_vault.py`
- Resource projection: `SOURCE/scripts/resource_registry.py`

HEXA must invoke these authorities rather than introduce a second repository crawler, source registry or downloader.
