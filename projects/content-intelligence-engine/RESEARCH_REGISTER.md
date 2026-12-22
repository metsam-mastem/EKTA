# CIE — Research Register and Technology Selection

**Document ID:** EKTA-CIE-RESEARCH-0001  
**Snapshot:** 2026-12-16  
**Status:** RESEARCHED CANDIDATE SET; compatibility/license gates remain open

## 1. Selected MVP candidates

| Layer | Candidate | Decision | Rationale / boundary |
|---|---|---|---|
| Document extraction | Docling | PRIMARY CANDIDATE | Broad structured document extraction; validate formats and resource profile with fixtures |
| Lightweight conversion | MarkItDown | FALLBACK CANDIDATE | Fast conversion for straightforward inputs; not assumed to preserve complex layout fidelity |
| Web extraction | Crawl4AI | OPTIONAL ADAPTER | Self-hosted web crawling and extraction; reuse SOURCE policies and SSRF controls |
| API | FastAPI | CANDIDATE | Python API facade if no existing EKTA API contract is reusable |
| Web UI | React + TypeScript + Vite | PROPOSED | Responsive, RTL-aware web interface; inspect existing EKTA runtime UI before choosing implementation stack |

## 2. Conditional candidates

| Candidate | Intended role | Adoption condition |
|---|---|---|
| LlamaIndex | Connector/index/retrieval adapter | Only where it adds measurable connector value; Knowledge Intelligence remains retrieval authority |
| LightRAG | Graph-RAG experiment | Frozen-corpus comparison against EKTA KI baseline |
| PostgreSQL | Durable multi-worker database | Demonstrated concurrency/deployment need; no mandatory database duplication |
| pgvector | Vector projection backend | Retrieval benchmark and operational evidence justify it |
| Quartz | Static knowledge publishing | Export target only; Git remains canonical |

## 3. Deferred candidates

MinerU, Neo4j, Qdrant, Microsoft GraphRAG, Cognee, Prefect, Airflow, OpenRefine, Apache Tika, GROBID, Marker, Whisper, faster-whisper, FFmpeg, Tree-sitter, Logseq, SilverBullet, Wiki.js and Docusaurus remain alternatives or later-phase adapters. They are not approved dependencies.

## 4. Historical ecosystem references

Ollama, Continue, OpenHands, Gitea, Dagger, libgit2 and Eclipse JGit were identified in earlier local Git/AI workbench research. They provide model-runtime, agent, Git and build-workflow context, but do not belong in the required CIE runtime dependency set.

## 5. Upstream landscape evidence

The November 2026 RAG ecosystem survey lists Docling, MarkItDown, MinerU, Crawl4AI, LlamaIndex, LightRAG, Microsoft GraphRAG, Qdrant and pgvector with license/release snapshots. Treat the survey as a discovery index; confirm each fact at the upstream repository and license files before adoption.

## 6. Repository and license review

For every candidate, SOURCE must eventually record:
- immutable repository URL, release/tag/commit and retrieval date;
- repository size snapshot (not source-only);
- code license, model license, dataset license and documentation/media terms separately;
- dependencies, supported OS/architecture, resource profile and security posture;
- data egress, credential needs, maintenance activity and known vulnerabilities;
- technical evaluation, benchmark fixtures and adoption decision.

See [Source Catalog](SOURCE_CATALOG.md). The catalog is a research snapshot, not an approval to download, vendor, execute or redistribute.
