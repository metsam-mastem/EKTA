# EKTA Software Intelligence Atlas (ESIA)

**Version:** 0.1.0  
**Status:** DOCUMENTED — initial catalog and discovery contract  
**Atlas ID:** EKTA-ATL-000009  
**Canonical owner:** EKTA Software Intelligence Atlas  
**Operating model:** local-first, source-backed, federated

## Purpose

ESIA discovers, classifies, verifies, compares and composes software products, libraries, frameworks, developer tools, runtimes, services and open-source projects. It also provides a governed method for designing new software concepts from verified capabilities and unmet needs.

The atlas distinguishes:
- **EXISTING:** an identifiable software project or product with a primary source.
- **EMERGING:** a real project with recent activity or a developing capability; release freshness must be checked before recommendation.
- **PROPOSED:** a software concept designed during EKTA analysis. It is not represented as an existing product.
- **UNVERIFIED:** an item whose identity, source, license, maintenance or capability claims remain unresolved.

## Scope

1. Software discovery and technology radar.
2. Open-source, source-available, proprietary and hosted-service classification.
3. Software identity, vendor/project, version, platform, deployment, license and lifecycle metadata.
4. Capability taxonomy and cross-domain mappings.
5. Alternatives, feature comparison, interoperability and migration.
6. Local/offline, hybrid and hosted deployment assessment.
7. Software composition and adapter/integration design.
8. Software concept generation, feasibility analysis and product engineering.
9. Commercial opportunity, cost model and validation hypotheses.
10. Source provenance, evidence review, update monitoring and deprecation.

Out of scope: copying third-party source code into EKTA, executing untrusted software during discovery, treating a GitHub star count as quality proof, and implying that a listed product is installed or tested.

## Repository artifacts

- `data/software-catalog.json` — initial structured catalog.
- `schemas/software-record.schema.json` — software record contract.
- `docs/SOFTWARE_INTELLIGENCE_ATLAS/ARCHITECTURE.md` — data and service boundaries.
- `docs/SOFTWARE_INTELLIGENCE_ATLAS/DISCOVERY_PROTOCOL.md` — discovery and evidence workflow.
- `docs/SOFTWARE_INTELLIGENCE_ATLAS/COMMERCIALIZATION.md` — product and revenue assessment.
- `tools/validate_software_atlas.py` — standard-library catalog validator.
- `tests/test_software_atlas.py` — focused validation tests.

## Classification model

| Dimension | Values / examples |
|---|---|
| Product type | application, library, framework, runtime, platform, service, CLI, IDE, engine |
| Domain | AI, data, developer tooling, design, media, CAD/CAE, automation, security, infrastructure, productivity |
| Source model | open-source, source-available, proprietary, hosted-service, mixed, unknown |
| Deployment | local, self-hosted, cloud, hybrid, browser, mobile, desktop, CLI |
| Lifecycle | experimental, active, stable, maintenance, deprecated, unknown |
| Evidence state | source-linked, metadata-checked, capability-reviewed, tested, field-validated |
| Recommendation state | candidate, shortlisted, recommended, rejected, archived |

Do not infer a license from a repository's public visibility. Record the exact license identifier and source evidence only after checking the upstream license file or official legal page.

## Discovery-to-product lifecycle

`DISCOVER → IDENTIFY → CLASSIFY → VERIFY → COMPARE → SELECT/COMPOSE → DESIGN → BUILD → TEST → COMMERCIALIZE → MONITOR`

A proposed concept must include a problem statement, target users, capability map, differentiation hypothesis, existing alternatives, technical feasibility, data/security constraints, MVP boundary, validation plan and cost/revenue hypothesis.

## Initial catalog

The first catalog was a 26-record curated seed and now contains 33 curated software records, not an exhaustive census of all software. It deliberately mixes newer or fast-moving projects with mature reference tools. Each record links to an upstream project; release, license, platform support and current maintenance must be rechecked before a deployment decision.

See [Software catalog](../../data/software-catalog.json), [Architecture](ARCHITECTURE.md), [Discovery protocol](DISCOVERY_PROTOCOL.md) and [Commercialization assessment](COMMERCIALIZATION.md).

## Maturity and verification

Atlas content, catalog coverage, runtime integration and validation are separate maturity dimensions. A source link is not proof of installation, execution, security, performance or production readiness.

Initial implementation status:
- Documentation and seed catalog: added on this feature branch.
- Record schema and validator: added on this feature branch.
- Automated focused tests: configured; result must be read from the exact branch CI run.
- Runtime search UI, scheduled discovery, release monitoring, recommendation ranking and live integrations: NOT IMPLEMENTED in this slice.
- Software installations and external publishing: NOT RUN.


## Development platform ecosystem

See [Development Platform Ecosystem Crosswalk](DEVELOPMENT_PLATFORM_CROSSWALK.md) and the [curated development resource discovery catalog](../../data/development-resource-catalog.json). The crosswalk maps Google AI Studio, Google One/AI plans, Google Flow, Lovable, AppDeploy, Vercel and Supabase to existing ESIA, Design Resource Atlas, Application Atlas, SOURCE/RAKE, UAPGE and Universal Workbench authorities. It is a non-exhaustive cross-platform discovery baseline. The Google AI Studio template gallery is separately indexed in the [31-route inventory](../../data/google-ai-studio-template-inventory.json) with five browser-first detail reviews; no source export or GitHub sync was performed. The Lovable sitemap snapshot is separately enumerated in the [227-template inventory](../../data/lovable-template-inventory.json), with 23 category routes and 250 unique sitemap paths; twenty representative detail pages have description-level audits. The Vercel public gallery is separately indexed in the [486-route main-gallery inventory](../../data/vercel-template-gallery-inventory.json) across pages 1–41; page 42 exposes no template routes. Main-gallery pagination is exhausted for this snapshot. Six category pages (Next.js, React, SaaS, Other, Starter and AI) were separately sampled, yielding 72 visible links / 62 unique routes; category coverage remains non-exhaustive. Five detail reviews are recorded: [Payload Website Starter](https://vercel.com/templates/template/payload-website-starter), [Platforms Starter Kit](https://vercel.com/templates/next.js/platforms-starter-kit), [Next.js & shadcn/ui Admin Dashboard](https://vercel.com/templates/next.js/next-js-and-shadcn-ui-admin-dashboard), [MCP Apps Next.js Starter](https://vercel.com/templates/next.js/mcp-apps-next-js-starter), and [AI SDK Internal Knowledge Base](https://vercel.com/templates/next.js/ai-sdk-internal-knowledge-base). Two exact root licenses (MIT and Apache-2.0) were verified; two projects have no license evidence. Build/test remains NOT RUN, and redistribution is NOT APPROVED. The manifest identifies a production risk: PAYLOAD_SECRET defaults to an empty string when unset. Further route extraction, detail audits and source checks remain pending. The first pinned Vercel source batch is governed by [RAKE manifest](../../SOURCE/RAKE/development-platform-starters.json) and the [manual acquisition workflow](../../.github/workflows/rake-development-platform-acquisition.yml); source archives are not yet acquired.
