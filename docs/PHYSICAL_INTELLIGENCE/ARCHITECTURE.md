# Physical Intelligence Architecture

**Status:** IMPLEMENTED — architecture baseline; integrations remain staged.

## System topology

```mermaid
flowchart TD
  A[Physical sample + photos] --> B[Evidence vault / immutable originals]
  B --> C[Image normalization and quality]
  C --> D[Visual observations]
  C --> E[OCR candidates]
  D --> F[Feature and geometry descriptors]
  E --> G[Marking normalization]
  F --> H[Discovery orchestrator]
  G --> H
  H --> I1[Exact code / text search]
  H --> I2[Image similarity search]
  H --> I3[Manufacturer / logo search]
  H --> I4[Domain and repository search]
  H --> I5[Context / topology reasoning]
  I1 --> J[Candidate evidence matrix]
  I2 --> J
  I3 --> J
  I4 --> J
  I5 --> J
  J --> K[Contradiction and applicability checks]
  K --> L[Human review / abstention]
  L --> M[EID / HES / canonical knowledge]
  M --> N[Versioned case + graph + reproducible artifacts]
```

## Planes

1. **Acquisition plane:** original photographs, video frames, scans, labels, dimensions, provenance and consent.
2. **Perception plane:** blur/glare/pose assessment, board/object segmentation, OCR with per-character alternatives, logo and geometry observations, image embeddings.
3. **Discovery plane:** independent query generation, reverse-image providers, visual nearest-neighbor indexes, exact-code search, manufacturer catalog search, standards and academic search.
4. **Adjudication plane:** candidate normalization, exact variant/suffix matching, source independence, positive/negative evidence, contradiction gates and abstention.
5. **Engineering plane:** EID component intelligence, PCB reconstruction, schematics, firmware/toolchain, simulation, measurement and repair workflows.
6. **Knowledge plane:** canonical EKTA records, evidence/provenance, typed relations, source register, indexes and case history.
7. **Experience plane:** mobile capture, web workbench, CLI/API, comparison board, annotated image viewer and report/poster export.

## Candidate identity is not one score

Each candidate carries independent dimensions:
- literal marking compatibility;
- logo/manufacturer compatibility;
- geometry/package/dimensions;
- interface and terminal layout;
- function and product family;
- board/circuit context;
- exact document/variant applicability;
- source authority and independence;
- contradictory observations.

A ranking may sort candidates for review, but cannot override a critical contradiction. Search snippets and AI descriptions are leads only. A primary datasheet is authoritative for published specifications, not proof that the photographed sample is genuine or functional.

## Adapter contract

Every adapter must declare:
- stable adapter ID, version, maintainer and license;
- supported query types and input/output schema;
- online/offline behavior and data egress;
- rate limits, authentication and terms;
- provenance fields, timestamps and content hashes;
- cancellation, timeout, retry and error semantics;
- cache policy and reproducibility limits;
- security boundary and required permissions.

Adapters return source records and candidate evidence; they do not write canonical identity decisions.

## Reliability and trust

- Preserve raw image bytes and SHA-256; derived crops/transforms reference parent asset and transform parameters.
- Store OCR text plus alternatives, confidence from the OCR engine, engine/model version and crop coordinates.
- Deduplicate sources by canonical URL, document hash, publisher and upstream feed lineage.
- Treat copied distributor data as dependent corroboration, not independent evidence.
- Record negative evidence and rejected candidates.
- Explicitly abstain when no candidate meets minimum evidence or contradictions remain.
- Re-run decisions when source revision, model version, adapter or case evidence changes.

## Deployment

- **Offline:** manual intake, local image processing, local OCR/embeddings if installed, local source snapshots, query planner, candidate matrix, case export.
- **Hybrid:** offline core plus optional provider adapters and controlled sync.
- **Hosted/commercial:** multi-tenant identity, authorization, retention, audit, rate limits, legal review and isolated worker execution are separate release gates; not implied by this repository prototype.
