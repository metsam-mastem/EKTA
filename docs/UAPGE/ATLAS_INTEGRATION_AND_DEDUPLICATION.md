# UAPGE Website Profile — Atlas Integration and Deduplication Audit

**Version:** 0.1.0  
**Status:** Repository inspection baseline; no destructive pruning performed  
**Review scope:** Website generation, application production, design, orchestration, knowledge and delivery

## 1. Integration rule

The Website Engineering Factory profile consumes canonical knowledge and capabilities by stable IDs and repository references. It must not copy specialist atlas content, create parallel registries, or introduce a second application-generation runtime.

The read-only runtime resolver at `runtime/ekta_runtime/website_context.py` consumes `topic_tags` from the UAPGE brief and `routing_tags` from `registry/atlases.json`, then applies bounded `COMPLEMENTS` / `INTEGRATES_WITH` relations from `registry/relations.json`. It emits canonical atlas references and evidence paths only; it does not duplicate atlas content. The plugin workflow remains manual-handoff until a reviewed execution adapter exists.

The Atlas of Atlases is the discovery/federation authority. The Universal Knowledge Atlas classifies fields and record types. Specialist atlases own their detailed knowledge. UAPGE owns application generation and packaging routes.

## 2. Primary federation map

| Existing authority | Canonical owner | Factory operation |
|---|---|---|
| Atlas registry and typed atlas relations | `registry/atlases.json`, `registry/relations.json` | Discover domain knowledge and cross-domain relations |
| Universal taxonomy and field map | `docs/UNIVERSAL_KNOWLEDGE_ATLAS/` | Classify subject, audience and disciplines |
| System engineering lifecycle | `docs/APPLIED_SYSTEMS_ENGINEERING_ATLAS/` | Requirements, architecture, trade-offs and validation |
| AI systems | `docs/AI_SYSTEMS_ENGINEERING_ATLAS/` | AI-enabled functions, model boundaries and evaluation |
| Software discovery | `docs/SOFTWARE_INTELLIGENCE_ATLAS/` | Compare frameworks, CMS, libraries, hosting and licenses |
| Graph/vector/signal systems | `docs/SYSTEMS_GRAPH_VECTOR_SIGNAL_ATLAS/` | Search, graph and visualization patterns |
| Language systems | `docs/LANGUAGE_SYSTEMS_ATLAS/` | Locale, scripts and communication requirements |
| Creative arts | `docs/CREATIVE_ARTS_ATLAS/` | Visual composition and creative practice |
| Typography | `docs/TYPE_ATLAS/` | Font, shaping, glyph, script and bidi requirements |
| Design resources | `docs/DESIGN_RESOURCE_ATLAS/` | Curated UI kits, design systems and component references |
| Contextual styling | `docs/CONTEXTUAL_STYLE_ENGINE/` | Context-to-style resolution and visual invariants |
| Knowledge retrieval | `docs/RAG/`, `docs/KNOWLEDGE_INTELLIGENCE/` | Source-grounded content and retrieval |
| Orchestration | `docs/PLUGIN_ORCHESTRATION/`, `orchestration/plugins.yml` | Tool registry, capability policy and plan-only workflows |
| Website generation workflow | `orchestration/workflows/uapge-website-generation.json` | Plan-only DAG: atlas context inspection then manual UAPGE build handoff; no automatic execution |
| Capability projection | `tools/capability_genome.py` | Read-only graph over canonical declarations |
| Artifact formats | `docs/ARTIFACT_ATLAS/` | Output profile and packaging constraints |
| Delivery lifecycle | `docs/DELIVERY/` | Manifest, integrity, publication and acceptance |
| Workbench composition | `docs/UNIVERSAL_WORKBENCH/`, `docs/EKTA_STUDIO/` | User-facing workspace and adapter composition |
| Hardware and Embedded Systems | `docs/HARDWARE_ENGINEERING/` | Hardware lifecycle, safety, manufacturing and embedded constraints |
| Electronics Identification and Intelligence | `encyclopedia/electronics/eid/` | Evidence-backed component and part intelligence |
| Computational Engineering and Spatial Sciences | `docs/COMPUTATIONAL_ENGINEERING_ATLAS/` | Geometry, computation and spatial engineering |
| Electronics, Digital Logic and Processor Engineering | `docs/ELECTRONICS_DIGITAL_PROCESSOR_ATLAS/` | Digital systems, processors and embedded interfaces |
| Persian Mathematical Geometry and Proportion | `docs/PERSIAN_MATHEMATICAL_GEOMETRY_ATLAS/` | Domain-specific geometry and proportion knowledge |
| EKTA Engineering Knowledge Atlas | `taxonomy/MASTER_TAXONOMY.md` | Stable IDs, predicates, engineering taxonomy and provenance |
| Electronics Identification and Intelligence | `encyclopedia/electronics/eid/` | Component identification and evidence-backed part intelligence |
| PAPERFORGE Atlas | `docs/PAPERFORGE_ATLAS/` | Print, PDF, color and surface engineering for print-oriented sites |
| Customer, User and Commerce Operations Atlas | `docs/CONTENT_OPERATIONS/` | Customer journeys, conversion, commerce and content operations |
| Poetic Engineering and Cross-Domain Meaning Atlas | `docs/POETIC_ENGINEERING/` | Editorial and literary meaning; never substitutes for technical evidence |
| Rust Engineering Atlas | `docs/RUST_ATLAS/` | Rust/WASM/native implementation options when justified |
| Semiconductor Atlas | `docs/semiconductor-atlas/` | Semiconductor devices, processors and embedded platform context |
| Scientific and Engineering Systems Atlas | `docs/SCIENTIFIC_ENGINEERING_ATLAS/` | Scientific/engineering content and laboratory workflow domains |
| Ganjoor Knowledge Integration Atlas | `docs/GANJOOR_KNOWLEDGE_ATLAS/` | Persian literature, corpus provenance and search |
| Neurocognitive and Brain-Body Systems Atlas | `docs/NEUROCOGNITIVE_ATLAS/` | Domain-specific educational content where relevant |
| Human Performance, Sport and Nutrition Atlas | `docs/SPORT_MOVEMENT_PERFORMANCE_ATLAS/` | Sport, physical education and performance domains |
| EKTA Application Atlas | `docs/APP_ATLAS/` | Application ecosystem comparison and technical dossiers |
| Grand Systems Architecture Atlas | `docs/GSA/` | Institutional, infrastructure and jurisdiction-aware systems |
| Media production | `docs/MEDIA_MOTION_FOUNDRY/` | Images, motion, audio and video assets |
| Android application build | `docs/ANDROID_FORGE/` | Native Android adapter when requested |
| AI model acquisition | `docs/AI_FOUNDRY/` | Optional local inference/model lifecycle |

## 3. Similarity and ownership adjudication

| Compared assets | Similarity | Decision | Reason |
|---|---|---|---|
| Atlas of Atlases vs Universal Knowledge Atlas | Both navigate knowledge | KEEP BOTH | AoA indexes knowledge systems; UKA classifies knowledge fields and records |
| AoA registry vs `registry/atlases.json` | Same atlas information | KEEP BOTH AS DOCS + DATA | AoA documents policy; JSON is the canonical machine-readable registry |
| Processing Engine Architecture vs `orchestration/processing-engines.yml` | Same engine domain | KEEP BOTH AS DOCS + DATA | Architecture defines contract; YAML declares concrete engine capabilities |
| Capability Genome vs engine/plugin registries | Same capability facts appear | KEEP AS PROJECTION | Genome is a revision-bound, read-only derived graph; source registries remain canonical |
| UAPGE vs JARYAN Android Forge | Both create applications | KEEP BOTH | UAPGE owns cross-platform intake and packaging; JAF owns Android-specific build execution |
| UAPGE vs SHEED-FORGE | Both use engine adapters | KEEP BOTH | UAPGE generates/packages applications; SHEED-FORGE builds and validates 3D geometry |
| UAPGE vs Media & Motion Foundry | Both produce digital outputs | KEEP BOTH | UAPGE owns application source/target packaging; Media Foundry owns creative media production |
| Artifact Atlas vs Delivery Control Plane | Both concern artifacts | KEEP BOTH | AEDS owns format/profile knowledge; Delivery owns identity, lifecycle, integrity and acceptance |
| Website Maker vs UAPGE | Both can lead to a website | KEEP BOTH WITH STRICT BOUNDARY | Website Maker is an optional hosted handoff; UAPGE is the local-first canonical generator |
| UWIA vs EKTA Studio | Both compose workspaces | KEEP BOTH | UWIA defines cross-domain composition contracts; Studio is the user-facing workbench product |
| Design Resource Atlas vs Contextual Style Engine | Both affect appearance | KEEP BOTH | Resource Atlas curates references/components; Style Engine resolves contextual tokens and invariants |
| Creative Arts Atlas vs Media Motion Foundry | Both cover creative media | KEEP BOTH | CAEA owns knowledge and evaluation; Media Foundry owns project intake, adapters and rendering |
| Language Systems vs Typography Atlas | Both handle scripts/text | KEEP BOTH | Language Systems owns language/communication knowledge; Type Atlas owns glyph, font and shaping engineering |

## 4. Genuine duplication or consolidation actions

### 4.1 Website Factory as a second engine — REJECTED

Do not create a second website-generation engine or second application brief schema. The profile is consolidated under UAPGE.

### 4.2 Website Maker dossier classification — CORRECTED

`docs/WEBSITE_MAKER_ATLAS/` is retained for path continuity but classified as a **provider integration dossier**, not a canonical domain atlas. It is not allocated an Atlas of Atlases ID. Its content must link to this UAPGE profile.

### 4.3 Candidate CAND-002 — RESOLVE TO EXISTING OWNER

Typography & Font Technology is already represented by `docs/TYPE_ATLAS/` and the FontLab workbench. Preserve the candidate history and link it to the canonical atlas; do not create a second typography atlas.

### 4.4 Candidate CAND-005 — DO NOT CREATE A PARALLEL MEMORY ATLAS

Memory and knowledge ingestion are distributed responsibilities already owned by UCM, RAG, Knowledge Intelligence, source/evidence contracts and the Atlas of Atlases. Resolve the candidate into a crosswalk and workflow, not another knowledge store or registry.

### 4.5 Candidate CAND-006 — SPLIT KNOWLEDGE FROM PRODUCTION

Creative Arts Atlas owns creative knowledge; Media & Motion Foundry owns production workflows and adapters. Keep both; do not create a parallel media runtime.

### 4.6 Candidate CAND-009 — KEEP AS A GAP CANDIDATE

Universal Materials & Workshop remains a candidate until a domain coverage review proves that HES, PAPERFORGE, Robotics Manufacturing Factory and Invention Factory leave a coherent uncovered scope. Do not merge unrelated material domains prematurely.

## 5. Pruning report

### Conceptual pruning applied in this design

1. Removed the proposal for an independent Website Factory runtime; UAPGE is the owner.
2. Removed the proposal for a second website brief schema; reuse `schemas/uapge-app-brief.schema.json`.
3. Removed the proposal for a separate Website Factory plugin/tool registry; reuse Plugin Orchestration.
4. Removed the proposal for a separate website artifact manifest and delivery lifecycle; reuse AEDS and Delivery Control Plane.
5. Removed the proposal for a separate website knowledge graph or copied atlas corpus; use canonical atlas IDs and RAG/graph projections.
6. Removed the proposal for a parallel design-token registry; consume Contextual Style Engine and Design Resource Atlas.
7. Resolved the Typography candidate to the existing Type Atlas.
8. Resolved the memory-ingestion candidate as a composition of existing UCM/RAG/Knowledge Intelligence authorities.
9. Split the creative-media candidate between CAEA and Media & Motion Foundry.

### Physical file deletion report

**Files deleted: 0.** No source, schema, registry, test, workflow or project artifact was physically deleted in this change. Historical candidate records and existing specialized assets are preserved.

## 6. Open consolidation work

- Reconcile all atlas folders against the Atlas of Atlases registry; do not infer registration from a README title.
- Add source-backed relations only after checking both endpoint records.
- Run the existing Atlas of Atlases validator after registry updates.
- Run the capability-genome builder at an exact commit and inspect unresolved references.
- Reconcile website profile links in repository navigation and user documentation.
- Add browser, accessibility, performance and PWA runtime adapters only after their contracts and tests exist.
