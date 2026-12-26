# Existing Domain Integration Profiles
**Status:** DOCUMENTED — identity and ownership boundaries only  
**Parent:** UKA / AoA  
**Purpose:** Give explicitly requested domains a canonical location without creating duplicate atlases where EKTA already has an owner.

## REUSE-001 — Cinema, Film & Creative Content Production
**Knowledge owner:** `docs/CREATIVE_ARTS_ATLAS/`  
**Execution owner:** `docs/MEDIA_MOTION_FOUNDRY/`  
**Related candidate:** CAND-006 (existing; reuse)

**Identity:** A connected domain for cinema, screen arts and production practice. It covers film history, genres, directing, screenwriting, cinematography, production design, editing, sound, color, animation, motion graphics, VFX, compositing, virtual production, documentary, broadcast, distribution, exhibition, criticism and audience research. Content production also covers editorial planning, publishing, audio/video workflows, asset management and rights tracking.

**Ownership split:** Creative Arts Atlas owns disciplines, history, genres, forms and cultural knowledge. Media & Motion Foundry owns project intake, production pipelines, tools and execution. Do not create another media factory or creative-arts taxonomy.

**Structural outputs:** Cinema discipline crosswalk, production-role map, pipeline-stage taxonomy, asset metadata links, rights/clearance fields and toolchain references. Full domain inventory and end-to-end production coverage are NOT RUN.

## REUSE-002 — Knowledge, Information, Epistemology & Knowledge Hierarchy
**Navigation owner:** `docs/UNIVERSAL_KNOWLEDGE_ATLAS/`  
**Asset/lexical/evidence owner:** `docs/KNOWLEDGE_LIBRARY/`  
**Related candidate:** CAND-005 applies to memory/knowledge ingestion, not a second universal knowledge atlas.

**Identity:** A connected knowledge domain covering epistemology, philosophy of science, logic, data, information, knowledge, understanding, judgment, wisdom, information theory, information science, knowledge organization, library/archive science, records management, data governance, content systems, evidence evaluation and knowledge management.

**Knowledge hierarchy model:** Data → information → knowledge → understanding → judgment/action is a useful teaching and analysis model (often discussed as DIKW), not a universal law, a single linear maturity scale or a settled epistemological theory. Wisdom and understanding require context-specific definitions and must not be assigned automatic numeric levels.

**Ownership split:** UKA owns universal field and epistemic navigation. Knowledge Library owns knowledge assets, lexical records, references, citations and evidence links. Existing schemas and controlled taxonomies remain authoritative.

**Structural outputs:** Concept crosswalk, knowledge-form map, epistemic-status vocabulary, data/information/knowledge distinctions, source/claim/evidence relationships and coverage dimensions. Full theoretical corpus and validation are NOT RUN.

## REUSE-003 — Technical Documentation & Information Architecture
**Owners:** `docs/KNOWLEDGE_LIBRARY/`, `docs/GLOSSARY_POLICY.md`, existing documentation/standards engineering domain.

**Identity:** Technical documentation, requirements, specifications, architecture decision records, API references, manuals, procedures, standards, technical writing, editorial review, localization, diagrams, traceability, document metadata, versioning, provenance and quality assurance.

**Ownership rule:** Extend existing document, glossary and source governance. Do not establish a competing document registry, source registry or glossary.

**Structural outputs:** Document-type taxonomy, lifecycle, template index, writing/localization QA matrix, traceability rules and terminology crosswalk. Full document inventory and conformance audit are NOT RUN.

## REUSE-004 — TradingView Platform & Pine Script Tool Profile
**Parent domain:** CAND-015 Financial Systems, Investment & Trading  
**Canonical placement:** Financial Markets & Trading atlas, under market-analysis platforms and programmable charting tools.

**Identity:** TradingView is represented as a platform/service/tool profile: charting, market data display, watchlists, alerts, screeners, community-published analysis and Pine Script-based indicator/strategy development. Pine Script is a language/tool record linked to software engineering and quantitative/technical analysis.

**Boundary:** Product features, plan limits, broker/data availability and APIs are version- and region-sensitive and require current source verification. Platform presence does not validate a strategy or signal. No trading execution or account connection is implied.

**Structural outputs:** Capability matrix, feature/source register, Pine Script language profile, data/broker integration map and strategy validation checklist. Current feature verification is NOT RUN.

## REUSE-005 — Freelancing, Remote Work & Online Service Delivery
**Primary owner:** CAND-020 Occupations, Professions & Labor Market  
**Business owner:** CAND-019 Entrepreneurship, Business & SaaS  
**Industry owner:** CAND-012 Industry & Production Systems

**Identity:** Work arrangement and service-delivery domain covering independent contracting, remote employment, gig/platform work, consulting, digital services, online shops, marketplaces, online support/customer service, digital products and cross-border service export.

**Classification rule:** Freelancing is a work arrangement, not an industry or occupation by itself. A freelancer has an occupation/skill profile, serves an industry/customer segment, operates a business/revenue model and uses one or more channels/platforms. Keep these axes separate and linked.

**Structural outputs:** Service taxonomy, skill-to-service map, platform/source register, pricing and contract concepts, customer acquisition channels, payment/settlement constraints and Iran/international jurisdiction crosswalk. Current platform, legal and payment availability is NOT RUN.

## Cross-profile invariants
- Each concept or asset has one canonical owner.
- Integration profiles use stable references; they do not duplicate full content.
- Current commercial, legal, regulatory and platform claims require dated evidence.
- All profiles remain DOCUMENTED only; no runtime, corpus ingestion or validation is claimed.
