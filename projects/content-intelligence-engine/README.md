# Content Intelligence Engine (CIE)

**Subsystem ID:** EKTA-CIE  
**Version:** 0.1.0  
**Status:** DESIGN BASELINE — implementation NOT RUN  
**Deployment:** Hybrid  
**Interface:** Web application  
**Scope:** Modular MVP with XS–XL adaptive processing profiles  
**Languages:** Persian and English  
**Data policy:** Local-first; cloud processing is optional and consent-gated  
**Autonomy:** Controlled; canonical promotion and external side effects require approval

## 1. Purpose

CIE transforms heterogeneous source material into structured, traceable and reviewable knowledge artifacts. It covers extraction, normalization, segmentation, enrichment, summarization, claim/entity/relation/topic candidates, validation and export.

CIE is a transformation and processing layer. It is not a second source registry, media acquisition system, canonical knowledge graph, RAG platform, vector database, agent runtime, editorial system or publishing service.

## 2. Existing EKTA authorities reused

| Existing authority | Owns | CIE interaction |
|---|---|---|
| `SOURCE/` | External source identity, licensing, artifact acquisition, hashes, cache and provenance policy | CIE accepts approved source references and artifact manifests |
| EKTA-ICI | Social/multiplatform media intake and acquisition | Supplies acquired media and intake evidence |
| EKTA Knowledge Intelligence | Retrieval, RAG, MCP, graph/vector/lexical projections and evidence assembly | Receives validated knowledge artifacts for indexing and retrieval |
| EKTA-CODE | Editorial lifecycle, content variants, brand/channel governance, distribution and commercialization | Consumes approved content outputs; CIE does not publish |
| EKTA taxonomy, graph and canonical records | Stable identifiers, typed concepts and authoritative knowledge | CIE emits candidates; canonical promotion follows EKTA governance |
| Plugin Orchestration / Agent Ecosystem | Tool authorization, workflow policy and agent governance | CIE workers/adapters use existing execution authority |

## 3. Product configuration

- Hybrid control plane and worker execution.
- Web UI for projects, sources, jobs, diagnostics, review and exports.
- Local worker is the default processing target; remote worker/model adapters are optional.
- XS–XL are resource profiles, not promises of unlimited throughput.
- Original sources remain immutable; derived artifacts are versioned separately.
- Source citations, exact locators and transformation provenance are mandatory.

## 4. Initial deliverables

1. Source intake adapter over SOURCE/ICI manifests.
2. Parser adapters: Docling primary, MarkItDown lightweight fallback, Crawl4AI for permitted web extraction.
3. Normalization and structure-aware segmentation.
4. Summaries and candidate extraction for claims, entities, relations and topics.
5. Validation and provenance report.
6. Portable Knowledge Package export.
7. Web control surface and asynchronous job monitor.

## 5. Status

Architecture and initial research baseline are recorded. No CIE runtime, UI, database, parser integration, deployment or CIE test suite is claimed as implemented. See [Status](STATUS.md), [Architecture](ARCHITECTURE.md), [Roadmap](ROADMAP_AND_ACCEPTANCE.md), [Research Register](RESEARCH_REGISTER.md) and [Source Catalog](SOURCE_CATALOG.md).
