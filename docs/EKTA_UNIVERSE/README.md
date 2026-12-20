# EKTA Universe — Operating Model

**Document ID:** EKTA-UNIVERSE-0001  
**Status:** PROPOSED — additive ecosystem integration baseline  
**Created:** 2026-12-10  
**Canonical repository:** https://github.com/metsam-mastem/EKTA  
**Preservation rule:** additive evolution; no canonical record, identifier, source, path, branch, or history is deleted or silently replaced.

## 1. Executive definition

EKTA (Engineering Knowledge & Techniques Atlas) is an evidence-backed, Git-native engineering knowledge environment. EKTA Universe is the broader operating model around it: a federated family of independently operable platforms, specialist workspaces, software tools, hardware systems, research environments, and external ecosystems connected through explicit contracts.

**EKTA is the shared knowledge and coordination core, not the mandatory runtime owner of every platform.** HTH, local development factories, hardware labs, creative studios, research systems, and future products retain their own lifecycle and failure boundaries. They exchange versioned knowledge, identities, evidence, decisions, and approved events through documented interfaces.

This document does not rename EKTA, create a new product repository, or claim that all target systems already exist.

## 2. Where EKTA came from

The project began as an Engineering Knowledge & Techniques Atlas: a way to preserve engineering concepts, techniques, architectures, standards, tools, and implementation evidence so that information could be discovered, understood, compared, and reused rather than remaining scattered across documents.

Its existing evolution has added:
- orthogonal engineering classification axes and stable canonical identifiers;
- source, claim, evidence, provenance, and traceability conventions;
- typed knowledge relationships and graph/map generation;
- DISCOVERY, ENCYCLOPEDIA, DECISION LAB, and EXECUTION LAB product workspaces;
- local-first Python runtime, lexical search, APIs, Persian RTL workbench, and bounded staging/draft workflows;
- specialist foundations including MUA, VEL, VES, ECPS, EID, semiconductor atlas, USDO, UMSF, UPDS, EKTA Studio, JARYAN Android Forge, PAPERFORGE, HES proposal, and plugin orchestration proposal.

The history and accepted state of each subsystem remain authoritative in its own records. This document connects them; it does not rewrite their origin stories or maturity.

## 3. Why launch EKTA Universe

The launch objective is not to launch a giant generic AI chatbot. It is to launch a usable engineering environment that solves concrete recurring problems:

1. **Find:** locate concepts, sources, tools, projects, decisions, procedures, and evidence quickly.
2. **Understand:** see what an item means, where it belongs, what it depends on, and what it is not.
3. **Compare:** compare alternatives under explicit criteria, constraints, assumptions, versions, and evidence.
4. **Decide:** record a durable decision, rejected alternatives, risks, owner, and review date.
5. **Build:** turn decisions into reproducible procedures, tasks, adapters, and implementation work.
6. **Verify:** attach exact revision, environment, commands, test results, measurements, and limitations.
7. **Learn:** feed failures, deviations, and validated outcomes back into canonical knowledge.

The first product promise should be **less time lost searching, fewer repeated investigations, fewer incompatible decisions, and more reproducible engineering work**. AI autonomy is an optional accelerator, not the product's trust foundation.

## 4. The ecosystem and its boundaries

| Ecosystem / platform | Role in the universe | Integration contract |
|---|---|---|
| EKTA Core | Canonical engineering knowledge, taxonomy, evidence, graph, decisions, navigation | Stable IDs, typed relations, provenance, versioned schemas |
| EKTA Runtime / Workbench | Local search, APIs, browse, stage, draft, compare, inspect | Read/write scopes explicit; canonical promotion gated |
| EKTA Studio | Engineering workbench and replaceable tool adapters | Capability manifests, adapter contracts, isolation declaration |
| HES | Hardware and embedded engineering domain | Shared EKTA semantic core; vendor tools remain external engines |
| EID / Semiconductor Atlas | Electronic component identification and semiconductor knowledge | Canonical component identities, evidence, confidence, source lineage |
| PAPERFORGE | Paper, pulp, fiber, print, color, surface and process engineering | Specialist schemas and taxonomy crosswalks; shared provenance |
| JARYAN Android Forge | Local-first Android project factory | Project manifests, engine adapters, build evidence |
| HTH | Organization-facing collaboration and service ecosystem | Independent identity, tenant boundary, workflow/API contracts |
| Research / AI agents | Discovery, extraction, analysis, planning and bounded assistance | Source citations, scoped permissions, review and audit |
| Hardware / edge labs | Workstations, FPGA, MCUs, sensors, test equipment and local clusters | Device registry, hardware profiles, signed/verified procedures, safety interlocks |
| Creative / media studios | Visual communication, simulation, rendering and educational media | Asset provenance, rights, reproducible build and human review |
| External tools and open-source projects | Specialized capabilities outside EKTA ownership | Replaceable adapters; license, version, support and supply-chain review |

A connection is not ownership. An integration does not imply redistribution rights, endorsement, compatibility, or production readiness.

## 5. The shared architecture principles

- **Federated autonomy:** each platform can operate and recover independently.
- **One canonical identity per entity:** aliases and crosswalks are references, not duplicate identities.
- **One shared semantic contract:** reuse existing taxonomy, source/evidence conventions, schemas, and typed relations.
- **Evidence before confidence:** distinguish source, claim, inference, test, measurement, and approval.
- **Local-first and portable:** Git remains canonical; indexes and databases are rebuildable projections.
- **Replaceable tools:** external products are adapters, never hard dependencies of the knowledge core.
- **Deny by default:** agents and plugins receive only declared, approved capabilities.
- **Human control of consequential actions:** merge, release, external transmission, firmware flashing, GPIO actuation, energizing equipment, and physical tests require explicit gates.
- **No silent loss:** deprecation is a status transition with lineage, not deletion.
- **Observable operations:** every consequential action has actor, scope, inputs, outputs, revision, result, and audit event.

## 6. Product experience

The four existing workspaces remain the primary user journey:

- **DISCOVERY:** ask, search, inspect sources, collect claims, stage candidates.
- **ENCYCLOPEDIA:** browse canonical concepts, taxonomies, systems, methods, and relations.
- **DECISION LAB:** compare options, constraints, costs, risks, trade-offs, and ADRs.
- **EXECUTION LAB:** use playbooks, create work items, run approved tools, verify, and record outcomes.

Cross-cutting navigation should expose:
- global search and command palette;
- knowledge tree / forest by territory, domain, layer, type, project, and lifecycle;
- graph exploration with typed edges and provenance;
- map views for architecture, dependencies, lifecycle, ownership, and maturity;
- source/evidence inspector;
- project and workstream dashboards;
- version/revision comparison;
- glossary, onboarding, troubleshooting, and recovery guides.

## 7. What is in scope for the first launch

The launch must be deliberately smaller than the full universe.

**Launch candidate (local-first engineering atlas):**
- reliable clean-clone installation and startup;
- searchable and browsable canonical knowledge with transparent coverage;
- stable IDs, taxonomy filters, source/evidence inspection, and graph navigation;
- compare view for selected records and alternatives;
- staged intake and draft editing separated from canonical records;
- explicit review/promotion workflow with audit trail;
- backup, restore drill, and offline use;
- developer guide, user guide, troubleshooting, architecture map, and release manifest.

**Not a launch claim:** autonomous general-purpose engineering, complete semantic search, universal CAD integration, remote multi-user collaboration, hosted SaaS, mobile APK, arbitrary plugin execution, physical hardware control, or verified coverage of every engineering domain.

## 8. Success criteria

The product is useful when a new user can:
1. install from a clean clone using the documented path;
2. find a known concept and see why it matched;
3. navigate from concept to source, relation, decision, procedure, and test;
4. compare two alternatives without losing assumptions or versions;
5. stage new material without modifying canonical data;
6. review and promote a change with provenance and validation;
7. back up and restore into a separate clean environment;
8. understand which capabilities are implemented, partial, proposed, blocked, or unverified.

Measure task completion time, search success, unresolved-reference rate, evidence coverage, stale-record rate, restore success, test reliability, integration failure rate, and user-reported usefulness. Establish baselines before setting numeric targets.

## 9. Authority and status

Authority order:
1. approved governance and accepted ADRs;
2. canonical registries and machine-readable contracts;
3. canonical knowledge/source/evidence records;
4. subsystem specifications and tested implementation;
5. generated maps, indexes, APIs, and UI projections;
6. chat summaries and temporary agent context.

Use explicit maturity labels: IMPLEMENTED, PARTIAL, PROPOSED, VERIFIED, NOT_RUN, BLOCKED, DEPRECATED, SUPERSEDED, and AMBIGUOUS. Implementation, verification, approval, and evidence quality are separate dimensions; do not collapse them into one status.

## 10. Preservation and migration

- Do not delete or bulk-move existing files.
- Do not recycle or silently reassign canonical IDs.
- Do not replace a source record with a summary.
- Do not resolve duplicate-looking records by destructive deduplication; create an alias/crosswalk and review.
- Keep superseded branches, PRs, and decisions as historical evidence.
- Use additive revisions and explicit migration records.
- Generated files must be reproducible and clearly marked as derived.
- A new canonical record must pass identity, schema, reference, provenance, and review gates.

## 11. Immediate next steps

1. Reconcile the HES/plugin orchestration PR #64 against current main; it remains Draft/Open and is not merged.
2. Establish one canonical ecosystem registry and link it to existing registries rather than duplicating them.
3. Complete repository-wide identifier/reference integrity and semantic review of known modified paths.
4. Complete clean-clone and independent backup/restore drills.
5. Benchmark lexical search and graph coverage before selecting semantic retrieval.
6. Define threat model, license decision, release policy, and production boundaries.
7. Deliver a narrow local-first launch slice with measurable acceptance criteria.

See [Architecture](ARCHITECTURE.md), [Navigation and Addressing](NAVIGATION_AND_ADDRESSING.md), [Roadmap and Maturity](ROADMAP_AND_MATURITY.md), [Project Integration Matrix](PROJECT_INTEGRATION_MATRIX.md), and [System Map](SYSTEM_MAP.mmd).
