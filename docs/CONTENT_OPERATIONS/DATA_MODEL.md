# CODE — Data Model

**Revision:** 0.1.0  
**Status:** PROPOSED

## 1. Entity inventory

| Entity | Primary key | Owner | Purpose |
|---|---|---|---|
| ContentItem | content_id | CODE | Canonical source content record |
| ContentVariant | variant_id | CODE | Channel/locale-specific derivative |
| ContentRevision | revision_id | CODE | Immutable content revision |
| BrandProfile | brand_id | CODE | Versioned brand governance profile |
| Channel | channel_id | CODE | Platform definition and capability family |
| ChannelAccountRef | account_ref_id | CODE reference; secret owned elsewhere | Non-secret account identity reference |
| CapabilitySnapshot | capability_snapshot_id | CODE | Time/version-bound capability evidence |
| Campaign | campaign_id | CODE | Objective, dates, audience and budget |
| Publication | publication_id | CODE | Publication intent and lifecycle |
| PublicationAttempt | attempt_id | CODE | Adapter invocation/reconciliation |
| Approval | approval_id | Approval authority | Scoped human decision reference |
| MetricObservation | observation_id | CODE | Source metric and reporting window |
| AssetRef | asset_ref_id | JARYAN or external asset owner | Reference to media asset, hash and rights evidence |

## 2. Relationship model

~~~text
Campaign 1---N ContentItem
ContentItem 1---N ContentRevision
ContentRevision 1---N ContentVariant
ContentVariant N---1 BrandProfileRevision
ContentVariant N---N AssetRef
ContentVariant 1---N Publication
Publication 1---N PublicationAttempt
Publication N---1 ChannelAccountRef
Publication 1---N MetricObservation
Publication N---1 Approval
~~~

A ContentVariant retains its source content and source revision. AssetRef preserves the owning subsystem namespace and stable asset ID; media bytes are not copied into CODE database by default.

## 3. Required provenance

For imported or generated content: origin type, source URI/reference, source owner, capture/creation timestamp, authoring tool/model and version where applicable, license/rights status, permitted purpose, locale, revision, checksum and reviewer decision.

For metrics: provider/source, API version or import method, account reference, collection timestamp, reporting window, metric definition, units, aggregation level, freshness and raw evidence reference.

## 4. Storage boundaries

- Git: specifications, schemas, small examples and non-sensitive text records.
- Local/object media storage: binary images, audio and video; referenced by URI and SHA-256.
- Database: mutable operational records, revisions, workflow state and metrics.
- Secret vault: credentials and refresh tokens; CODE stores only opaque references.
- Audit store: append-only approval and external side-effect events, with retention controls.

## 5. Schema policy

The accompanying JSON Schemas define a minimal content item and adapter manifest. They do not define the complete operational database, publication ledger, approval ledger or multi-tenant identity model. Schema evolution is additive where possible and versioned for breaking changes.
