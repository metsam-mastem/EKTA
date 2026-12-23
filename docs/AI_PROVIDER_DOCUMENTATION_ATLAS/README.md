# AI Provider Documentation Atlas

**Document ID:** EKTA-AIPDA-0001  
**Version:** 0.1.0  
**Status:** INITIAL RESEARCH BASELINE — NOT A COMPLETE CORPUS  
**Review date:** 2026-12-23

## Scope

A provider-neutral index and engineering interpretation layer for official developer documentation covering Anthropic Claude, OpenAI, DeepSeek, Google Gemini API, and Google Cloud / Gemini platform.

In this atlas, Claude docs means Anthropic's developer documentation. Google docs means Google developer and cloud documentation, not the Google Docs office editor.

## Existing EKTA authorities reused

| Responsibility | Existing authority |
|---|---|
| Provider adapters and model gateway | AI Platform Runtime |
| Cross-provider system taxonomy | AI Systems Engineering Atlas |
| Skills packaging and compatibility | Agent Skills Standard |
| Source identity and acquisition state | SOURCE registry |
| Tool authorization and execution | Plugin Orchestration |
| Retrieval and knowledge graph | Knowledge Intelligence and existing RAG/graph authorities |
| Evidence and approval | Existing EKTA evidence contracts |

No second provider registry, skill registry, agent runtime, source registry, retrieval store or permission authority is introduced.

## Package contents

- provider-docs-catalog.json — official source index
- PROVIDER_CAPABILITY_CROSSWALK.md — initial engineering comparison
- ../../workflows/INGEST_AI_PROVIDER_DOCS.md — acquisition and maintenance workflow
- ../../skills/ai-provider-documentation-research/SKILL.md — reusable research skill

## Documentation layers

1. Product documentation — keep consumer product claims distinct from API guarantees.
2. Developer API — endpoints, schemas, authentication, streaming, errors and limits.
3. SDK and CLI — supported languages, package versions and client behavior.
4. Agent runtime — sessions, state, orchestration, handoffs, sandboxes and lifecycle.
5. Tool integration — function calling, MCP, search, files, code execution and connectors.
6. Multimodal — image, audio, video, document and real-time payloads.
7. Cloud platform — IAM, networking, deployment, observability, governance and billing.
8. Operations — evaluation, tracing, quotas, pricing, migration and deprecation.

## Evidence and status rules

- OFFICIAL_DOC_INDEXED: official URL identified; not proof every page was read.
- OFFICIAL_DOC_REVIEWED: page inspected for the stated scope.
- METADATA_ONLY: no page body archived.
- CONTENT_SUMMARY_AUTHORED: EKTA-authored summary cites source URLs.
- COMPATIBILITY_TESTED: reproducible test against the exact provider/API/model version.
- LICENSE_REVIEWED: separate rights decision; public accessibility is not republication permission.

Do not mark an entire provider or documentation site complete based on a handful of pages. Track page-level coverage and failures.

## Initial implementation boundary

This delivery is an additive atlas baseline: source catalog, capability crosswalk, acquisition workflow and reusable research skill. Automated full-site discovery, page retrieval, extraction, semantic indexing, provider adapters and production runtime integration remain separate gated work packages.

## Validation

Syntax-check the catalog with:

    python -m json.tool docs/AI_PROVIDER_DOCUMENTATION_ATLAS/provider-docs-catalog.json

This atlas does not claim adapter implementation or live provider compatibility.
