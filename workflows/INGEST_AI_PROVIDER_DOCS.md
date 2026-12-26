# AI Provider Documentation — Acquisition and Knowledge-Ingestion Workflow

**Workflow ID:** EKTA-WF-AIPDA-0001  
**Status:** PROPOSED — METADATA BASELINE AVAILABLE  
**Owner:** AI Platform Runtime + SOURCE authorities

## Objective

Maintain a reproducible, low-footprint, rights-aware index of official documentation for Anthropic Claude, OpenAI, DeepSeek, Google Gemini and Google Cloud. Convert selected documentation into evidence-linked engineering knowledge, reusable skills and implementation work without creating duplicate EKTA authorities.

## Source discovery

1. Start from official documentation roots and provider-published navigation, API references, OpenAPI specifications, llms.txt or machine-readable page indexes where available.
2. Record discovery method, timestamp, locale, product surface and version.
3. Prefer official structured references and Markdown endpoints over HTML scraping when available.
4. Preserve failed, blocked, redirected and unsupported URLs in a failure ledger.
5. Treat search snippets as discovery evidence only, not a substitute for inspecting the source page.

## Retrieval and storage tiers

| Tier | Stored content | Default |
|---|---|---|
| T0 | URL, title, provider, surface, locale, version, timestamps, HTTP status, ETag/Last-Modified | ALLOWED |
| T1 | EKTA-authored summary, key concepts, constraints, examples in own words, exact citations | ALLOWED |
| T2 | Short source excerpts needed for evidence and allowed by applicable terms | REVIEW_REQUIRED |
| T3 | Full page body, images, videos, downloadable books or bulk corpus | NOT_AUTHORIZED_BY_DEFAULT |

Do not place API keys, OAuth tokens, private account details or user data in manifests, logs, examples or commits. Do not copy full documentation corpora into Git without an item-level rights decision.

## Normalization

Each page record should include stable source ID, provider ID, canonical and observed URL, title, breadcrumbs, product/API surface, document type, locale, API version, model/version applicability, cloud region, retrieval timestamp, HTTP status, ETag/Last-Modified, content digest where lawfully obtained, source status, review status, rights status, acquisition mode and exact section anchors.

Deduplicate by canonical URL + locale + product surface + version. A content hash detects change; it does not establish semantic equivalence.

## Knowledge extraction

Route candidate knowledge to existing EKTA domains:
- API contracts, SDK behavior and model capabilities → AI Platform Runtime.
- System architecture, model lifecycle and cross-provider concepts → AI Systems Engineering Atlas.
- Agent Skills → Agent Skills Standard and owning domain skill packages.
- MCP → existing Knowledge Intelligence / MCP architecture.
- Tools and authorization → Plugin Orchestration.
- Source and artifact acquisition → SOURCE / RAKE.
- Claims and verification → existing Evidence authorities.

Every extracted claim must distinguish normative API behavior, examples, recommendations, limitations, availability notes and EKTA interpretation. Add exact source section references and applicability conditions. Search canonical IDs before creating new concepts.

## Skill generation

A derived skill must have one narrow task, explicit triggers, source/version scope, progressive disclosure, concise operational steps, inputs, outputs, preconditions, failure handling, explicit permission boundary, validation checklist and evidence requirements. A skill does not grant runtime access.

## Change monitoring

Recheck high-change API references before implementation and periodically. Compare content digest and metadata. Classify changes as PATCH, MINOR, BREAKING, DEPRECATED, REMOVED, AVAILABILITY or UNKNOWN. Open review work for changed claims; never auto-promote a canonical record or silently rewrite an adapter.

## Required run report

Record discovered, fetched, unchanged, changed, failed, blocked, skipped, reviewed and promoted counts. Report page-level coverage by provider and surface. Successful discovery is not proof of complete coverage or integration.

## Acceptance criteria

- Catalog JSON parses and source IDs are unique.
- Every indexed page has an HTTPS canonical URL and provider/surface identity.
- Every failed retrieval has a failure record.
- Rights state is separate from public accessibility.
- Every derived claim links to exact source evidence.
- Every skill is scoped, version-aware and permission-neutral.
- No duplicate provider adapter, source registry, skills registry, retrieval store or tool authorization system is introduced.
- Focused validation and read-back are recorded before a PR is considered ready.
