# CIE — System Architecture

**Document ID:** EKTA-CIE-ARCH-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED

## 1. Processing topology

```mermaid
flowchart TD
  SRC[SOURCE Registry and Artifact Manifests]
  ICI[ICI Media Intake]
  API[ CIE Web/API Control Plane ]
  POLICY[Scope, Rights and Safety Gate]
  JOB[Durable Job Dispatcher]
  PARSE[Parser Adapter Layer]
  NORM[Normalization and Structure Recovery]
  SEG[Structure-aware Segmentation]
  ENRICH[Summaries and Candidate Extraction]
  QA[Validation and Provenance]
  PKG[Knowledge Package]
  REVIEW[Human Review / Canonical Promotion]
  KI[EKTA Knowledge Intelligence]
  CODE[EKTA-CODE]
  SRC --> API
  ICI --> API
  API --> POLICY --> JOB --> PARSE --> NORM --> SEG --> ENRICH --> QA --> PKG
  PKG --> REVIEW --> KI
  PKG --> CODE
```

The diagram is a target architecture, not evidence that these services are implemented.

## 2. Component boundaries

| Component | Responsibility | Must not own |
|---|---|---|
| Web/API | Project/source/job configuration, review and export requests | Parser internals, direct DB access from browser |
| Policy gate | Scope, rights, privacy, file/network limits and provider consent | Trust decisions delegated to untrusted source content |
| Dispatcher/worker | Asynchronous execution, checkpoints, retries, cancellation and resource quotas | Independent agent authorization |
| Parser adapters | Format-specific extraction into a normalized intermediate representation | Canonical taxonomy or source registry |
| Normalizer | Metadata cleanup, language detection, structural normalization and deduplication candidates | Destructive rewriting of original source |
| Segmenter | Stable sections/chunks with source locators | Retrieval index ownership |
| Enrichment | Summaries, claims, entities, relations, topics and classification candidates | Automatic canonical promotion |
| Validator | Schema, provenance, coverage, citation and consistency checks | Fabricated confidence or unsupported PASS |
| Package exporter | Portable JSON/Markdown/HTML and evidence manifests | Replacement of EKTA canonical Git records |

## 3. Pipeline and job states

Normal path:

`RECEIVED → VALIDATING → EXTRACTING → NORMALIZING → SEGMENTING → ENRICHING → VALIDATING_OUTPUT → PACKAGING → COMPLETED`

Exceptional states: `PARTIAL`, `FAILED`, `CANCELLED`, `BLOCKED`, `REJECTED`.

Every job records a stable job ID, source revision/digest, pipeline version, parser/model versions, configuration digest, timestamps, resource usage, warnings, output artifact digests and validation result. Retries must be bounded and idempotent.

## 4. Parser routing

| Input | Default route | Escalation |
|---|---|---|
| Text/Markdown/HTML | Native text adapter | Tika only when detection/extraction gaps justify it |
| DOCX/PPTX/XLSX | Docling | Format-specific adapter only for measured failures |
| PDF with text/layout | Docling | Marker or MinerU after fixture-based comparison |
| Scanned PDF/image | Docling OCR path | MinerU/other OCR adapter after quality and resource tests |
| URL/web page | Crawl4AI or existing SOURCE web adapter | Browser rendering only when static extraction fails and policy permits |
| Audio | Whisper/faster-whisper adapter (later phase) | Provider adapter only with consent |
| Video | FFmpeg probe/frame extraction + ASR adapter (later phase) | Multimodal model adapter with explicit data-egress consent |
| Source code | Tree-sitter (later phase) | Language-specific parser |
| Social media assets | ICI acquisition output | CIE does not bypass ICI rights/acquisition controls |

Parser selection must be observable and reproducible. Do not silently substitute parsers or discard failed extraction diagnostics.

## 5. Storage and authority

- Canonical knowledge remains Git-native EKTA records under existing governance.
- SOURCE remains authoritative for external source/artifact metadata and acquisition lifecycle.
- Original and derived bytes are stored separately; large media/model files stay outside ordinary Git.
- CIE job state may use a local SQLite implementation initially, or an approved durable backend for hybrid workers.
- Retrieval indexes remain projections owned by Knowledge Intelligence. SQLite FTS5 is the existing local MVP baseline; pgvector/PostgreSQL and Qdrant are optional candidates, not mandatory CIE dependencies.
- CIE does not create its own canonical graph, taxonomy, embedding store or MCP gateway.

## 6. Hybrid execution

`Web UI → API → policy gate → job queue → local worker (default)`

Optional remote workers and hosted model APIs require explicit per-project data-egress policy, bounded payloads, secrets isolation, timeouts, audit records and user consent. Local-first operation must remain useful without a cloud provider.

## 7. Adaptive scale profiles

| Profile | Workload | Execution policy |
|---|---|---|
| XS | Single small text/office file | Synchronous validation, short local job |
| S | Small document set | Local asynchronous worker |
| M | Multi-document project | Queue, checkpoints and bounded concurrency |
| L | Large corpus or mixed formats | Batch workers, incremental processing, resource scheduling |
| XL | Large-scale corpus/media | Distributed workers and object storage only after measured demand and operational funding |

Scale profile selection uses byte count, page count, media duration, estimated token count, parser type, memory budget and user-selected depth. Hard quotas always override profile defaults.

## 8. Security controls

- Validate extension, MIME, magic bytes, archive paths, decompression ratios and file sizes.
- Isolate parsers; enforce CPU, RAM, wall-time and concurrency quotas.
- Prevent SSRF: deny loopback/private/link-local/metadata IPs and unsafe redirects for URL intake.
- Treat extracted text, embedded instructions, metadata and model output as untrusted data.
- Enforce source access labels before enrichment and before any remote transmission.
- Keep secrets out of Git, logs, artifacts and model context.
- Preserve deletion/retention propagation across source, derived artifacts and indexes.
- Require explicit approval for canonical promotion, publication, remote disclosure and external side effects.

## 9. Observability

Record per-stage duration, bytes/pages, parser selected, extraction warnings, output counts, resource usage, retries, model/provider usage and cost estimates. Do not store full private payloads in operational logs by default.
