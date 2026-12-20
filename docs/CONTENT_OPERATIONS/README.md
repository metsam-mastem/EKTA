# EKTA Content Operations & Distribution Ecosystem

**Subsystem ID:** EKTA-CODE  
**Version:** 0.1.0  
**Status:** PROPOSED — integration architecture and contracts  
**Execution profile:** Hybrid, local-first, cloud-optional  
**Default autonomy:** PLAN_ONLY; external publication requires explicit human approval

## Purpose

CODE coordinates research, planning, production, brand governance, channel adaptation, publishing, distribution, measurement and commercialization. It is an integration and operations layer, not a replacement media editor, agent runtime, workflow engine, social API implementation or storage engine.

## Existing subsystem ownership

| Existing subsystem | Authoritative responsibility | CODE integration |
|---|---|---|
| JARYAN Creative Studio | Creative briefs, scripts, storyboards, media production, asset lineage and creative QA | Production workspaces and media-generation handoff |
| Social Platform Connectors (ESPC) | Official Telegram and Meta API clients, OAuth primitives, encrypted local vault and scoped approval ledger | Provider API adapter implementation where supported |
| Instagram Content Intelligence (ICI) | Instagram URL intake, guarded local acquisition, provenance and local multimodal handoff | Source research and user-authorized intake |
| EKTA Agent Ecosystem | Agent identity, capability boundaries and delegation | Specialist content-agent profiles |
| Plugin Orchestration | Tool registry, workflow planning and DAG contracts | Content workflow definitions and execution plans |
| EKTA Studio / UWIA | Shared workbench, adapters and workspace composition | User-facing content operations workspace |

CODE owns cross-subsystem product composition, content lifecycle, channel-neutral content records, publication state, campaign coordination, service catalog and commercial packaging. It does not duplicate the existing subsystem implementations.

## Product workspaces

1. Content Command Center — portfolio, briefs, projects, campaigns, tasks, approvals and status.
2. Editorial Planner — editorial calendar, content slots, dependencies and deadlines.
3. Content Library — canonical content records, variants, revisions and source links.
4. Brand Governance — brand profiles, voice, terminology, visual rules and claim constraints.
5. Channel Registry — platform definitions, account references, capabilities and constraints.
6. Distribution Console — per-channel adaptation, scheduling requests and publication state.
7. Performance Workspace — imported metrics, campaign attribution and evidence-backed optimization.
8. Service Operations — client workspaces, service packages, cost accounting and delivery reports.

## Product portfolio

See PRODUCT_SERVICE_CATALOG.md. Initial product families: ContentOS, ChannelOS, BrandSync, MediaVault, ContentFlow, Content Repurposer and Distribution Intelligence. Names are working identifiers, not registered trademarks.

## Canonical lifecycle

RESEARCH → BRIEF → DRAFT → PRODUCTION → QA → ADAPTATION → APPROVAL → SCHEDULED → PUBLISHED → MEASURED → OPTIMIZED

Every transition is revision-bound and auditable. A channel publication is a separate operation and record; creating a content item or variant never implies publication.

## Integration map

~~~text
Human / Team / Client
        |
Content Command Center (CODE)
        |
Content Lifecycle + Campaign Coordination
   |          |            |             |
JARYAN CS   BrandSync   ChannelOS   Performance
   |                       |
Media / Creative       Publishing Gateway
   |                       |
MediaVault          ESPC / Official APIs / Export
                           |
                   External Platforms
                           |
                    Metrics / Evidence
                           |
                  Distribution Intelligence
~~~

ICI is an upstream source-intake path, not a publishing adapter. ESPC is the provider-connector authority, not the content planner. JARYAN Creative Studio remains the creative production authority.

## Security and rights invariants

- Deny by default; metadata describing a capability does not grant permission to execute it.
- Publishing, account mutation, paid promotion and public distribution require fresh, scoped human approval.
- Approval binds to exact account, channel, content revision, payload hash, action and expiry.
- No credentials, cookies, OAuth tokens or API keys in Git, content records or logs.
- Do not bypass platform access controls, rate limits, privacy settings or API permissions.
- Public visibility is not a copyright or redistribution license.
- Keep media bytes outside Git by default; store hashes, rights metadata and storage references.
- Never silently send local or private assets to cloud model providers.
- No automatic fallback from a failed official API to scraping or unofficial extractors.
- Separate quality approval from rights approval and publication authorization.

## Deployment profiles

- Local-only: local metadata and permitted local processing; unsupported provider actions remain unavailable.
- Hybrid personal: local control plane and storage with optional explicitly configured remote model/provider adapters.
- Agency workspace: multi-client operation only after identity, tenant isolation, server-side secret management and audit controls are implemented and reviewed.
- Managed service: internal operator workflow; customer-facing publication remains approval-gated.

## Documentation

- ARCHITECTURE.md — system planes and integration boundaries.
- PRODUCT_SERVICE_CATALOG.md — product and service portfolio.
- CHANNEL_ADAPTER_CONTRACT.md — provider-neutral adapter contract.
- CONTENT_LIFECYCLE.md — lifecycle, workflows and approval gates.
- DATA_MODEL.md — entities, relationships and storage boundaries.
- COMMERCIAL_MODEL.md — offers, unit economics and commercial blockers.
- ROADMAP_AND_ACCEPTANCE.md — phases and acceptance evidence.
- ../../schemas/content-item.schema.json — content item contract.
- ../../schemas/content-channel-adapter.schema.json — channel adapter manifest.

## Current implementation boundary

This v0.1.0 deposit is documentation and schema foundation only. It does not implement a new application UI, database service, scheduler, publishing gateway, analytics collector, billing system or production agent. Existing subsystem capabilities retain their own status. CODE runtime and integration tests are NOT RUN because no runtime implementation is included in this change.


## Customer, User & Commerce Operations Atlas

The [Customer, User & Commerce Operations Atlas](CUSTOMER_COMMERCE_ATLAS.md) extends CODE with cross-business actor and account roles, segmentation and personas, customer lifecycle, CRM responsibilities, membership/loyalty/subscription concepts, requests and service cases, quote/order/payment/receipt/delivery distinctions, marketing and sales funnels, content production/distribution funnels, channel catalogue, scenarios, service quality, metrics and privacy controls. The [operational model](CUSTOMER_COMMERCE_OPERATIONAL_MODEL.md) defines entity boundaries, relationships, state patterns, event envelopes, delivery evidence and required test scenarios.

This is a documentation-level reference model. Existing CODE remains authoritative for content and distribution; Applied Systems Studio remains authoritative for its service-led commercialization workstream. No production CRM, billing, POS, loyalty ledger, customer database or messaging runtime is claimed.
