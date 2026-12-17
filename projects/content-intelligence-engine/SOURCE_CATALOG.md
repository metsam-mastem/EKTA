# CIE — Source and Repository Link Catalog

**Snapshot date:** 2026-12-16  
**Purpose:** Curated links referenced during the CIE architecture and open-source landscape discussion, including historical supporting candidates.  
**Link behavior:** Primary links use Chrome's Android URI scheme (`googlechrome://navigate?... `) to request opening in Chrome. HTTPS fallback links are supplied for environments that do not handle the Chrome URI scheme. Android app-link settings may still affect fallback behavior.  
**Size semantics:** The size beside each GitHub repository is the GitHub REST repository `size` field, in KiB, as observed on the snapshot date. It is an approximate repository-storage figure, **not a source-code-only measurement**, not a download archive size, and not a promise of the exact checkout size. Documentation pages have no repository size.

## Core CIE candidates

| Category | Repository (size) | Purpose | Chrome | HTTPS fallback |
|---|---|---|---|---|
| Document extraction | **Docling — 530,486 KiB** | High-fidelity document conversion and structured extraction; primary parser candidate. | [Open in Chrome](https://github.com/docling-project/docling) | [HTTPS fallback](https://github.com/docling-project/docling) |
| Lightweight conversion | **MarkItDown — 6,134 KiB** | Fast conversion of common office, PDF, HTML and other files to Markdown; lightweight fallback. | [Open in Chrome](https://github.com/microsoft/markitdown) | [HTTPS fallback](https://github.com/microsoft/markitdown) |
| Web extraction | **Crawl4AI — 152,162 KiB** | Self-hosted crawling and web extraction with Markdown/structured output; optional URL adapter. | [Open in Chrome](https://github.com/unclecode/crawl4ai) | [HTTPS fallback](https://github.com/unclecode/crawl4ai) |
| RAG framework adapter | **LlamaIndex — 572,584 KiB** | Data connectors, indexing and retrieval abstractions; optional adapter, not CIE core. | [Open in Chrome](https://github.com/run-llama/llama_index) | [HTTPS fallback](https://github.com/run-llama/llama_index) |
| Graph RAG | **LightRAG — 119,578 KiB** | Knowledge-graph-oriented retrieval candidate for a later benchmarked phase. | [Open in Chrome](https://github.com/HKUDS/LightRAG) | [HTTPS fallback](https://github.com/HKUDS/LightRAG) |
| Relational database | **PostgreSQL — 841,190 KiB** | Optional server-grade relational backend; not required for the initial local MVP. | [Open in Chrome](https://github.com/postgres/postgres) | [HTTPS fallback](https://github.com/postgres/postgres) |
| Vector extension | **pgvector — 2,552 KiB** | Vector similarity search inside PostgreSQL; optional Knowledge Intelligence projection. | [Open in Chrome](https://github.com/pgvector/pgvector) | [HTTPS fallback](https://github.com/pgvector/pgvector) |
| API framework | **FastAPI — 60,603 KiB** | Python API framework for a future CIE service facade. | [Open in Chrome](https://github.com/fastapi/fastapi) | [HTTPS fallback](https://github.com/fastapi/fastapi) |
| Knowledge publishing | **Quartz — 42,018 KiB** | Static knowledge-site publishing/export option; not the canonical data store. | [Open in Chrome](https://github.com/jackyzha0/quartz) | [HTTPS fallback](https://github.com/jackyzha0/quartz) |
| Advanced document parsing | **MinerU — 205,183 KiB** | Alternative parser for difficult PDFs and layout-heavy documents; invoke only after parser-quality comparison. | [Open in Chrome](https://github.com/opendatalab/MinerU) | [HTTPS fallback](https://github.com/opendatalab/MinerU) |
| Graph database | **Neo4j — 724,886 KiB** | Dedicated graph database; deferred while EKTA's canonical typed graph and projections are sufficient. | [Open in Chrome](https://github.com/neo4j/neo4j) | [HTTPS fallback](https://github.com/neo4j/neo4j) |
| Vector database | **Qdrant — 81,345 KiB** | Dedicated vector store; deferred until measured scale or isolation needs justify it. | [Open in Chrome](https://github.com/qdrant/qdrant) | [HTTPS fallback](https://github.com/qdrant/qdrant) |
| Graph RAG research | **Microsoft GraphRAG — 209,280 KiB** | Graph-based corpus synthesis and retrieval candidate for later large-corpus research. | [Open in Chrome](https://github.com/microsoft/graphrag) | [HTTPS fallback](https://github.com/microsoft/graphrag) |
| Knowledge memory | **Cognee — 315,748 KiB** | Knowledge/memory orchestration candidate; deferred to avoid duplicating EKTA knowledge authorities. | [Open in Chrome](https://github.com/topoteretes/cognee) | [HTTPS fallback](https://github.com/topoteretes/cognee) |
| Workflow orchestration | **Prefect — 260,970 KiB** | Python workflow orchestration with retries and observability; defer until in-process worker is insufficient. | [Open in Chrome](https://github.com/PrefectHQ/prefect) | [HTTPS fallback](https://github.com/PrefectHQ/prefect) |
| Workflow orchestration | **Apache Airflow — 863,555 KiB** | Batch/data workflow platform; heavyweight for the MVP. | [Open in Chrome](https://github.com/apache/airflow) | [HTTPS fallback](https://github.com/apache/airflow) |
| Data cleaning | **OpenRefine — 408,135 KiB** | Human-guided structured data cleaning and reconciliation. | [Open in Chrome](https://github.com/OpenRefine/OpenRefine) | [HTTPS fallback](https://github.com/OpenRefine/OpenRefine) |
| Content detection | **Apache Tika — 394,660 KiB** | Content type detection and metadata/text extraction; alternate parser service. | [Open in Chrome](https://github.com/apache/tika) | [HTTPS fallback](https://github.com/apache/tika) |
| Academic document parsing | **GROBID — 2,272,282 KiB** | Scientific PDF parsing and bibliographic metadata extraction; specialized, resource-heavy service. | [Open in Chrome](https://github.com/kermitt2/grobid) | [HTTPS fallback](https://github.com/kermitt2/grobid) |
| PDF parsing | **Marker — 24,161 KiB** | PDF-to-Markdown extraction alternative; benchmark against Docling/MinerU. | [Open in Chrome](https://github.com/datalab-to/marker) | [HTTPS fallback](https://github.com/datalab-to/marker) |
| Speech transcription | **Whisper — 12,797 KiB** | Speech-to-text model and transcription toolkit. | [Open in Chrome](https://github.com/openai/whisper) | [HTTPS fallback](https://github.com/openai/whisper) |
| Speech transcription | **faster-whisper — 40,569 KiB** | Optimized Whisper inference implementation; optional audio pipeline. | [Open in Chrome](https://github.com/SYSTRAN/faster-whisper) | [HTTPS fallback](https://github.com/SYSTRAN/faster-whisper) |
| Media processing | **FFmpeg — 525,022 KiB** | Audio/video probing, transcoding, frame extraction and preprocessing. | [Open in Chrome](https://github.com/FFmpeg/FFmpeg) | [HTTPS fallback](https://github.com/FFmpeg/FFmpeg) |
| Syntax parsing | **Tree-sitter — 25,096 KiB** | Incremental concrete syntax trees for code ingestion and structural analysis. | [Open in Chrome](https://github.com/tree-sitter/tree-sitter) | [HTTPS fallback](https://github.com/tree-sitter/tree-sitter) |
| Knowledge workspace | **Logseq — 497,141 KiB** | Local-first outliner/knowledge workspace; integration reference, not CIE storage. | [Open in Chrome](https://github.com/logseq/logseq) | [HTTPS fallback](https://github.com/logseq/logseq) |
| Knowledge workspace | **SilverBullet — 81,491 KiB** | Markdown-centric programmable knowledge workspace; optional export/integration target. | [Open in Chrome](https://github.com/silverbulletmd/silverbullet) | [HTTPS fallback](https://github.com/silverbulletmd/silverbullet) |
| Documentation platform | **Wiki.js — 56,764 KiB** | Self-hosted wiki platform; possible publication target. | [Open in Chrome](https://github.com/requarks/wiki) | [HTTPS fallback](https://github.com/requarks/wiki) |
| Documentation platform | **Docusaurus — 1,768,503 KiB** | Documentation-site generator; possible static publishing target. | [Open in Chrome](https://github.com/facebook/docusaurus) | [HTTPS fallback](https://github.com/facebook/docusaurus) |
| Local model runtime | **Ollama — 103,317 KiB** | Local model serving runtime; provider adapter candidate. | [Open in Chrome](https://github.com/ollama/ollama) | [HTTPS fallback](https://github.com/ollama/ollama) |
| AI coding environment | **Continue — 872,786 KiB** | Open-source AI coding assistant and model integration reference. | [Open in Chrome](https://github.com/continuedev/continue) | [HTTPS fallback](https://github.com/continuedev/continue) |
| Agentic development | **OpenHands — 763,919 KiB** | Agentic software-development environment; reference only, not a CIE runtime dependency. | [Open in Chrome](https://github.com/All-Hands-AI/OpenHands) | [HTTPS fallback](https://github.com/All-Hands-AI/OpenHands) |
| Git hosting | **Gitea — 376,381 KiB** | Self-hosted Git forge; historical Local Git Workbench ecosystem reference. | [Open in Chrome](https://github.com/go-gitea/gitea) | [HTTPS fallback](https://github.com/go-gitea/gitea) |
| Build orchestration | **Dagger — 314,563 KiB** | Portable programmable CI/build workflows; historical development-workbench reference. | [Open in Chrome](https://github.com/dagger/dagger) | [HTTPS fallback](https://github.com/dagger/dagger) |
| Git library | **libgit2 — 76,674 KiB** | Embeddable cross-platform Git implementation; historical local Git engine candidate. | [Open in Chrome](https://github.com/libgit2/libgit2) | [HTTPS fallback](https://github.com/libgit2/libgit2) |
| Git library | **Eclipse JGit — 163,318 KiB** | Java implementation of Git; historical Android/local Git engine candidate. | [Open in Chrome](https://github.com/eclipse-jgit/jgit) | [HTTPS fallback](https://github.com/eclipse-jgit/jgit) |
| Target repository | **EKTA — 5,313 KiB** | Target knowledge repository; current repository size snapshot from GitHub API. | [Open in Chrome](https://github.com/metsam-mastem/EKTA) | [HTTPS fallback](https://github.com/metsam-mastem/EKTA) |

## Official documentation page

| Resource | Description | Chrome | HTTPS fallback |
|---|---|---|---|
| Docling supported formats | Official format-coverage reference used to assess parser routing. Not a Git repository; size: N/A. | [Open in Chrome](https://docling-project.github.io/docling/usage/supported_formats/) | [HTTPS fallback](https://docling-project.github.io/docling/usage/supported_formats/) |

## Selection notes

- **Primary MVP candidates:** Docling, MarkItDown, Crawl4AI and FastAPI. Reuse EKTA's existing SOURCE, ICI, Knowledge Intelligence and Content Operations authorities.
- **Conditional integration candidates:** LlamaIndex, LightRAG, PostgreSQL, pgvector and Quartz. Adopt only behind adapters and after benchmark, security and license review.
- **Deferred alternatives:** MinerU, Neo4j, Qdrant, Microsoft GraphRAG, Cognee, Prefect, Airflow, Tika, GROBID, Marker, Whisper/faster-whisper, FFmpeg, Tree-sitter, OpenRefine, Logseq, SilverBullet, Wiki.js and Docusaurus. Their presence here is a research reference, not an adoption decision.
- **Historical supporting references:** Ollama, Continue, OpenHands, Gitea, Dagger, libgit2 and JGit were mentioned in earlier local Git/AI workbench research. They are not mandatory CIE dependencies.
- **License status:** This catalog does not constitute a complete legal review. Review source-code, model, dataset, documentation, binary and hosted-service terms independently through EKTA SOURCE before acquisition or redistribution.
- **Canonical registry:** This curated snapshot is not a second source registry. Approved source records belong in EKTA `SOURCE/registry/` under the existing source-governance process.
