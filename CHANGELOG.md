# Changelog

## Unreleased — data and graph integrity (2026-12-11)

- Corrected active taxonomy documentation to match the canonical registries: 26 territories, 28 operational domains, 10 layers, 30 knowledge types and 20 relation predicates.
- Mapped the existing `identity-biometrics-forensics` domain to the `security-safety-resilience` territory without changing stable IDs.
- Extended taxonomy validation to reject unmapped domains, malformed domain mappings and duplicate mappings within a territory.
- Hardened typed graph identity resolution so shared aliases remain ambiguous instead of silently selecting the last concept.
- Added independent predicate/target-resolution diagnostics while preserving the existing `unresolved_edge_count` compatibility meaning.
- Added regression coverage for alias ambiguity, invalid predicates and complete domain-to-territory mapping.
- Added a current-main data/graph integrity audit and explicit search/graph coverage limitations. Exact-head CI is pending.

## 0.2.0 — Search and Explore Workbench

- Added unified deterministic search across concept identities and selected repository Markdown/YAML/JSON records.
- Added free-text AND matching, exact phrases, hashtags, field selectors, ranking, snippets, result pagination, and search facets.
- Added scoped document IDs and a document-detail API; arbitrary filesystem-path reads are not exposed.
- Added Persian/Arabic character normalization and a Persian-first RTL browser explorer.
- Added identity-card detail tabs for content, relationships, and metadata; added territory/domain/layer/type/status/source filters.
- Formalized the 26 top-level engineering territories separately from 25 operational domain tags.
- Added a repeatable knowledge intake workflow, work-item template, and pull-request review checklist.
- Extended CI validation to enforce 26 unique territories and valid territory-to-domain mappings.
- Added search parser, territory filter, API, document detail, and RTL shell tests.

## 0.1.0 — Runtime foundation

- Added Python local-first runtime package and FastAPI read-only endpoints.
- Added canonical concept loading, taxonomy access, and typed relationship extraction.
- Added the initial browser concept explorer and CLI graph export.
- Added JSON Schema for canonical concept front matter and schema/taxonomy validation.
- Added automated API, runtime, schema, and repository tests.
- Added runtime architecture and implementation planning documents.

## Repository bootstrap — 2026-11-23

- Established the EKTA charter, governance, taxonomy, knowledge architecture, lifecycle, source registers, templates, and master handoff.
- Approved the charter and product vision on 2026-11-23.
- License remains undecided; no downstream reuse permission should be inferred from repository visibility.

## 0.3.0 — Independent user and continuity documentation

- Added a central Persian-first user documentation index.
- Added project overview covering what EKTA is, why it exists, product spaces, lifecycle, taxonomy, architecture, use cases, current features, and explicit non-features.
- Added user setup and platform installation instructions for Windows, Linux, and macOS based on the actual launch scripts and dependencies.
- Added a comprehensive workbench manual for search, hashtags, exact phrases, field selectors, filters, result cards, identity records, documents, and read-only API.
- Added an input guide separating search query input from canonical knowledge contribution and documenting supported file types and ingestion limitations.
- Added independence and recovery protocol so project context is preserved in Git rather than chat history.
- Added troubleshooting and AI/developer onboarding procedures.
- Updated README navigation, repository map, and context continuity handoff.
- Documented that deleting a ChatGPT conversation does not delete GitHub repository content, while uncommitted chat-only decisions may be lost.
- Explicitly documented current non-features: no UI upload/edit, semantic/AI search, authentication, multi-user cloud, Android package, or production public deployment.

## Operational Workspace v0.4 — 2026-11-23

- Added first-run onboarding and repository self-test.
- Added bounded Markdown/YAML/JSON import staging; canonical knowledge remains unchanged.
- Added a Git-separated draft editor for proposed concept records.
- Added allowlisted ZIP backup export and safe restore preview staging; no automatic overwrite.
- Added a Markdown documentation center.
- Added API tests and user/security documentation for the new workflows.

### Workspace verification hardening

- Enforced the canonical `EKTA-CON-######` draft ID format and blocked collisions with existing canonical concept IDs.
- Added metadata bounds, malformed YAML rejection, restore traversal regression coverage, and workspace UI JavaScript/structure validation.
- Replaced HTML string interpolation in documentation listing and backup-link rendering with DOM text nodes.

## Unreleased — integrated engineering foundations (2026-12-02)

- Added MUA mathematical-object and coordinate-frame contracts with reference validation and tests.
- Added VEL visual engineering language specification, schema, semantic validator and example model.
- Added USDO descriptive facets, schema, validator and CPU example without replacing canonical EKTA taxonomies.
- Added parallel workstream registry, schema, deterministic validator and integration matrix.
- Added a non-canonical engineering organization crosswalk and validator.
- Added UPDS document contracts, registry foundation, continuity records, onboarding and recovery documentation.
- Added collaboration engineering knowledge and reusable team/meeting/governance templates.
- Registered GitHub Docs as a curated, version-aware external source with a staged intake workflow.
- CI now runs the focused validators and VES test suite across all pushed branches.

## Unreleased — JARYAN Android Forge local CLI foundation (2026-12-09)

- Added a `jaf` console entry point for local environment inspection, engine registry listing, project manifest validation and non-overwriting Kotlin source scaffolding.
- Added JSON Schema-backed manifest validation, host tool detection and path-containment checks for workspace-scoped project creation.
- Added unit tests for valid/invalid manifests, secret-field rejection, non-overwrite behavior, path escape rejection, engine registry and environment report shape.
- Gradle project generation, actual Android builds, APK/AAB packaging, signing and additional engine adapters remain unimplemented.


## Unreleased — PAPERFORGE ATLAS (2026-12-10)

- Added PAPERFORGE as an additive EKTA specialist domain for paper, pulp, fibers, printing, color, inks, coatings, surfaces, packaging, testing, printed electronics, equipment and commercialization.
- Added domain architecture, taxonomy crosswalk, material/process engineering, production, research, open-source, HSE, commercialization, workplan and continuity documentation.
- Added proposed material and process JSON Schemas and ADR-PF-0001.
- Registered the additive `paper-print-color-engineering` operational domain and mapped it to existing territories; no existing IDs or paths were removed.
- No physical validation, industrial qualification, production runtime, legal standards review or market validation is claimed.


## Unreleased — EKTA Universe operating model (2026-12-10)

- Added an additive federated ecosystem operating model defining EKTA as the shared knowledge/coordination core, not a mandatory runtime owner of every platform.
- Added architecture planes, platform boundaries, canonical-data/projection rules, integration contracts, agent/plugin execution gates, resilience and security boundaries.
- Added stable addressing, knowledge forest/graph navigation, search transparency, guided engineering routes and comparison contracts.
- Added phased roadmap, maturity states, agile workstream contracts, release gates and measurable success indicators.
- Added a Mermaid system topology and linked the new documents from the root README, user documentation index and repository map.
- No existing canonical records, IDs, source records, taxonomy values, or paths were deleted or renamed. All new ecosystem capabilities are target architecture unless separately evidenced as implemented and verified.


## Unreleased — HES and Plugin Orchestration (2026-12-10)

- Added HES as a specialist engineering workstream integrated with EKTA's shared semantic, provenance and evidence core while keeping vendor tools external.
- Added initial Altium, Proteus, Arduino and Raspberry Pi research dossiers, engineering lifecycle, module catalog, architecture, roadmap and continuity archive.
- Added hardware digital-twin, plugin-manifest and workflow schemas; a deny-by-default plugin registry; deterministic DAG plan preview; read-only plugin inventory/plan API; and regression tests.
- Exact PR-head CI passed in run 48417262833 before PR #70 merge; 23 paths changed, 2,871 additions, 0 deletions.
- Plugin execution, external tool automation, firmware flashing, device control and physical verification remain unimplemented.

## Unreleased — EKTA Invention Factory integration

- Added the evidence-governed Invention Factory portfolio, 12-record catalog, schema, research register, experiment governance and provenance policy.
- Added read-only catalog API and responsive Persian portfolio explorer; integrated navigation with EKTA Atlas and World.
- Existing canonical knowledge, EKTA World, KAI Companion and Agent Ecosystem sections are preserved. Validation is pending GitHub Actions on this integration commit.


## Unreleased — Telegram Connector 0.1 — EKTA integration

- Added a local-first Telegram Bot API client with environment-only token loading, deterministic response handling, and explicit outbound-message approval guard.
- Added Persian Termux setup guidance and mocked unit tests; no live bot token or provider round-trip is included.
- Long-poll network timeout now exceeds the Telegram server polling timeout by a safety margin.

## Unreleased — UAPGE application packaging foundation

- Added UAPGE project charter, architecture, pack specification, build compatibility matrix, security model, implementation plan and Android Forge integration boundary.
- Added declarative UAPGE pack and cross-platform project JSON Schemas with schema contract tests.
- Proposed ADR-UAPGE-0001 to keep UAPGE cross-platform and delegate Android-specific project/build operations to JARYAN Android Forge.
- Reused existing EKTA taxonomy and repository contracts; no duplicate Android runtime or third-party source code was introduced.
- Prior standalone prototype source was not imported as trusted runtime because destructive output replacement, source mutation during ZIP generation and incomplete process-execution controls require remediation.
- No APK/EXE compilation, installer compilation, signing, device installation, publishing or external service execution is claimed.


## Unreleased — ICI Android Share Target

- Added a loopback-only Android PWA Share Target for local Instagram URL intake, with bounded payload parsing and explicit separation from media acquisition.
- Added local record inspection and asset download with MIME, path-containment, size and SHA-256 checks.
- Added parser/API regression tests and included them in the CI pytest suite. Physical Android share-sheet behavior and live Instagram provider access remain NOT RUN.


## Unreleased — ICI v0.4 Android media Share Target

- Added bounded URL-plus-media multipart intake with URL-only compatibility, allowlisted file signatures, per-file/request limits and SHA-256 asset metadata.
- Added explicit USER_PROVIDED provenance and local asset retrieval tests. Received files are not treated as proof of ownership or redistribution rights.
- Physical Android acceptance and live Instagram provider validation remain NOT RUN.


## Unreleased — PESA power electronics foundation

- Added the PESA power electronics and supply engineering curriculum, topology atlas, design workflow, component/magnetics, simulation/verification, safety, fault diagnosis, practical projects and source register.
- Added a revision-aware power-supply design schema and first-order idealized buck CCM calculation module with regression tests.
- Calculator outputs are educational estimates only; no EDA integration, hardware build, bench validation or product certification is claimed.

## Unreleased — Invention Factory evidence registry

- Added six pinned primary-source records with revision SHAs, asset-level license findings and explicit technical limitations.
- Added six source-linked claims using EKTA's existing claim schema; added a source-record schema and bidirectional cross-reference checks.
- Added read-only, schema-validated source and claim APIs; no upstream code or design assets were copied.
- Corrected Invention Factory architecture and roadmap to distinguish shipped catalog/API capabilities from planned execution and hardware work.
- Source metadata review is not an independent hardware reproduction or reuse approval; all physical experiments remain NOT RUN.


## Unreleased — BAIE bus architecture v0.2

- Extended the merged Bus Architecture & Interconnect Engineering baseline with a protocol-family engineering matrix covering embedded, industrial, host/expansion, storage, Ethernet, on-chip and memory interconnect families.
- Added deterministic first-order calculators for parallel and serial link rates, theoretical addressable capacity, DC power-path drop/loss and capacitor transient droop.
- Added calculator and JSON Schema regression tests, an illustrative schema-valid interface record, and a dedicated GitHub Actions validation step.
- Documented SI-unit contracts, model assumptions, error handling and non-claims. Physical testing, SI/PI closure and standards compliance remain NOT RUN.


## 2026-12-15 — Repository governance

- Added a coordinated vulnerability reporting policy in `SECURITY.md` without inventing a maintainer email address.
- Added a SHA-bound completion sweep recording current CI evidence, active-work preservation, unresolved blockers and the deletion review.
- Linked the security policy and audit from the root and user documentation indexes.
