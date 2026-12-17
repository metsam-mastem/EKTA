# CIE — Architecture Decision Records

## ADR-CIE-0001 — CIE is a transformation layer, not a parallel knowledge platform

**Status:** ACCEPTED FOR DESIGN BASELINE  
**Decision:** CIE owns extraction, normalization, segmentation, enrichment, validation and package export. It does not own SOURCE registry, media acquisition, canonical taxonomy/graph, RAG/MCP, agent execution authority or publishing.  
**Reason:** EKTA already has SOURCE, ICI, Knowledge Intelligence, CODE, graph and orchestration authorities.  
**Consequences:** CIE uses explicit adapters and crosswalks. Duplicate stores and registries are prohibited unless a later ADR proves a bounded requirement.

## ADR-CIE-0002 — Parser adapters with observable routing

**Status:** ACCEPTED FOR DESIGN BASELINE  
**Decision:** Docling is the primary parser candidate; MarkItDown is a lightweight fallback; Crawl4AI is an optional web adapter. MinerU/Marker/Tika/GROBID are conditional alternatives.  
**Reason:** Separate high-fidelity structured extraction from lightweight conversion and web acquisition.  
**Consequences:** Parser quality, supported formats, licenses and resource use must be benchmarked before production adoption.

## ADR-CIE-0003 — Git canonical, derived artifacts rebuildable

**Status:** ACCEPTED FOR DESIGN BASELINE  
**Decision:** Preserve original bytes and source references; store reviewed canonical knowledge in existing EKTA Git structures. CIE packages and indexes are derived artifacts with hashes and pipeline manifests.  
**Reason:** Reproducibility, traceability and avoidance of another canonical database/graph.  
**Consequences:** SQLite may support local job state; PostgreSQL/pgvector remain optional scale/retrieval choices owned by relevant EKTA services.

## ADR-CIE-0004 — Hybrid web control plane with local-first workers

**Status:** ACCEPTED FOR DESIGN BASELINE  
**Decision:** Web interface, asynchronous jobs, local worker by default and optional remote worker/model adapters.  
**Reason:** Preserve offline/local processing while allowing controlled expansion.  
**Consequences:** Remote disclosure is opt-in per project; quotas and audit are mandatory.

## ADR-CIE-0005 — XS–XL adaptive processing profiles

**Status:** ACCEPTED FOR DESIGN BASELINE  
**Decision:** XS–XL denote processing profiles selected from measured input and resource characteristics, not fixed throughput guarantees.  
**Reason:** Support small inputs and future large corpora without overbuilding the MVP.  
**Consequences:** Every profile requires explicit byte/page/duration/token, CPU/RAM/time and concurrency limits.
