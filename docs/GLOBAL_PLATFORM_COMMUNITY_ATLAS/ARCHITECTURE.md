# GPCA Architecture

## Context

GPCA is a discovery and intelligence domain inside EKTA. It consumes approved discovery inputs and emits normalized platform, community and opportunity records with links to existing EKTA source/evidence records.

## Logical components

1. Discovery adapters: official APIs, documented feeds, repository metadata, public catalogs and controlled manual intake.
2. Acquisition policy: per-source terms, authentication scope, rate limits, retention and geographic constraints.
3. Normalization: canonical URL handling, organization identity resolution, controlled vocabulary mapping and duplicate detection.
4. Record services: platform, community, connector and opportunity profile validation.
5. Evidence binding: source revision, accessed timestamp, claim scope, limitations and evidence status.
6. Relationship mapping: hosted-on, operated-by, provides-api, participates-in, competes-with, funds, requires, publishes and references.
7. Query/export: local search, JSON/CSV/Markdown export and graph traversal.
8. Commercial evaluation: eligibility, expected value, cost, risk, deadline and customer fit.

## Integration ownership

| Concern | Canonical EKTA owner |
|---|---|
| Atlas identity and lifecycle | Atlas of Atlases / `registry/atlases.json` |
| Taxonomy | Existing `taxonomy/` |
| Source provenance | Existing source registry and `schemas/source-record.schema.json` |
| Test and review evidence | Existing evidence registry and `schemas/evidence.schema.json` |
| Graph relationships | Existing graph/relations conventions |
| Connector execution and credentials | Existing plugin/connector orchestration |
| Agent execution | Existing agent and workflow orchestration |
| UI and search workbench | EKTA Studio / existing workbench layers |

GPCA must not create parallel canonical registries for these shared concerns.

## Data flow

`DISCOVER → ACQUIRE (policy-gated) → NORMALIZE → VALIDATE → DEDUPLICATE → ATTACH SOURCE/EVIDENCE → RELATE → INDEX/EXPORT`

Every transition records input identifiers, adapter version, execution time, outcome and limitations. Failed or incomplete acquisition remains visible as FAILED, BLOCKED or NOT_RUN; it is not silently discarded.

## Deployment profiles

- Local-only: imported catalogs and cached permitted metadata; no outbound network.
- Local-first hybrid: local storage and search with explicitly enabled source adapters.
- Hosted service: optional future profile requiring tenant isolation, consent, data processing review, monitoring and cost controls.

## Non-functional requirements

- Deterministic normalization and stable IDs.
- Idempotent imports and provenance-preserving deduplication.
- Explicit freshness and staleness indicators.
- Bounded retries, timeouts and rate limits.
- Secret isolation and least privilege.
- Exportability without vendor lock-in.
- Persian RTL and English LTR presentation compatibility.
- Accessibility and low-bandwidth operation.
