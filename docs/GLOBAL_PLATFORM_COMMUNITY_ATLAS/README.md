# Global Platform & Community Atlas (GPCA)

- Atlas ID: `EKTA-ATL-0000XX` (provisional; allocate through Atlas Registry governance)
- Version: 0.1.0
- Lifecycle: DOCUMENTED / RESEARCHED (seed scope only)
- Scope: global, cross-domain platform and community discovery
- Commercial intelligence: enabled
- Runtime implementation: NOT_IMPLEMENTED
- Validation: NOT_RUN

## Mission

Provide an evidence-linked, searchable and locally usable map of digital platforms, developer ecosystems, specialist communities, open-source infrastructure and commercial opportunities. GPCA discovers and relates platforms; it does not replace EKTA's canonical taxonomy, source registry, evidence registry, connector orchestration, identity or knowledge graph.

## Operating boundaries

1. Reuse EKTA canonical registries, schemas, taxonomy, evidence and graph infrastructure.
2. Treat each platform, community, connector and opportunity as a separately identified record with explicit ownership and provenance.
3. Distinguish vendor claims, community-maintained facts, independent evaluation and locally reproduced tests.
4. Do not scrape or retain data contrary to platform terms, licenses, privacy rules or rate limits.
5. No credentials, access tokens, private user data or secrets in catalogs.
6. Offline-first: retain only permitted metadata and snapshots; record retrieval time and source revision.
7. No commercial opportunity is represented as available until eligibility, geography, deadline, compensation and terms have been checked.

## Domain coverage

The initial taxonomy spans code hosting and forge infrastructure; developer communities; documentation; AI/ML and data; research and scientific publishing; cybersecurity, CTF and vulnerability disclosure; hardware, electronics, embedded systems and robotics; CAD, additive manufacturing and creative production; geospatial and scientific infrastructure; startup, freelance, employment, funding and competition ecosystems; and community communication infrastructure.

## Package map

- [Architecture](ARCHITECTURE.md)
- [Taxonomy](TAXONOMY.md)
- [Research and acquisition plan](RESEARCH_PLAN.md)
- [Connector and API strategy](CONNECTOR_STRATEGY.md)
- [Commercial intelligence](COMMERCIAL_INTELLIGENCE.md)
- [Security, privacy and licensing](SECURITY_PRIVACY_LICENSES.md)
- [Validation plan](VALIDATION_PLAN.md)
- [Evidence and source register](SOURCE_REGISTER.md)
- [Platform seed catalog](../../catalogs/platform-ecosystem/platforms.json)
- [Community seed catalog](../../catalogs/platform-ecosystem/communities.json)
- [Platform profile schema](../../schemas/platform-profile.schema.json)
- [Community profile schema](../../schemas/community-profile.schema.json)
- [Opportunity profile schema](../../schemas/opportunity-profile.schema.json)
- [Connector profile schema](../../schemas/platform-connector.schema.json)

## Status semantics

Use EKTA's evidence/status vocabulary. For this package: `DISCOVERED` means an entity has been identified; `PRIMARY_SOURCE_REVIEWED` means its official documentation was inspected; `REPRODUCED` requires a repeatable local request/test; `INDEPENDENTLY_VALIDATED` requires independent corroboration. A source URL alone does not establish feature availability or legal permission.

## Initial delivery boundary

This commit adds documentation, schemas and seed records only. It does not add a crawler, scheduler, connector runtime, database migration, UI, external account integration or commercial transaction capability.
