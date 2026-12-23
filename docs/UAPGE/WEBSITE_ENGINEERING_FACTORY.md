# UAPGE Website Engineering Factory Profile

**Profile ID:** `uapge.profile.website`  
**Version:** 0.1.0  
**Status:** DOCUMENTED — existing Web/PWA scaffold capability; production pipeline PARTIAL  
**Owner:** UAPGE  
**Execution authority:** UAPGE CLI and its registered adapters  
**Knowledge federation:** Atlas of Atlases + canonical specialist atlases

## 1. Decision

The Website Engineering Factory is a **domain profile of UAPGE**, not a new independent application generator, plugin registry, workflow runtime, artifact store or knowledge base.

UAPGE already owns:
- normalized application briefs;
- target and adapter selection;
- deterministic Web/PWA scaffold generation;
- cross-platform packaging and distribution boundaries.

The website profile adds website-specific requirements, design/architecture crosswalks, QA gates, examples and provider selection. It does not duplicate UAPGE's application brief schema or execution boundary.

The ChatGPT Website Maker integration is an optional external handoff provider. It is not the canonical website generator and is not required for local generation.

## 2. System boundary

```mermaid
flowchart TD
  USER[Human / Authorized Agent] --> UX[EKTA Studio / UWIA]
  UX --> INTAKE[Website Profile Intake]
  INTAKE --> BRIEF[Canonical UAPGE Application Brief]
  BRIEF --> KNOW[Atlas Federation + Evidence Retrieval]
  KNOW --> DESIGN[Contextual Style + Design Resources]
  DESIGN --> PLAN[UAPGE Route Planner]
  PLAN --> POLICY[Plugin Orchestration / Approval Policy]
  POLICY --> GEN[UAPGE Web/PWA Generator]
  GEN --> QA[Website QA and Verification]
  QA --> AEDS[Artifact Atlas + Delivery Control Plane]
  AEDS --> OUT[Verified Artifact / Handover]
  PLAN -. optional external handoff .-> PROVIDER[Website Maker / Emergent]
  MEDIA[Media & Motion Foundry] --> DESIGN
  AI[AI Foundry / Inference Shell] --> INTAKE
```

The optional provider edge is a handoff, not a local execution adapter. The current UAPGE generator remains the local-first baseline.

## 3. Ownership and non-duplication rules

| Concern | Canonical owner | Website profile use |
|---|---|---|
| Application brief and project intake | UAPGE | Reuse `schemas/uapge-app-brief.schema.json` |
| Web/PWA scaffold generation | UAPGE | Invoke existing `uapge generate` |
| Atlas identity and federation | Atlas of Atlases | Resolve registered knowledge authorities |
| Universal knowledge classification | Universal Knowledge Atlas | Map website subject and disciplines |
| System lifecycle and architecture decisions | Applied Systems Engineering Atlas | Requirements through validation |
| Software/tool discovery and licensing | Software Intelligence Atlas | Select frameworks and providers |
| AI/agent architecture | AI Systems Engineering Atlas | Optional AI features and agent UX |
| Retrieval and knowledge interfaces | RAG + Knowledge Intelligence | Source-grounded content and retrieval; no second store |
| Tool permissions and workflow planning | Plugin Orchestration | Existing manifests, deny-by-default and plan-only workflow |
| Capability projection | Engineering Enablement Capability Genome | Read-only derived view of engines, tools and agents |
| Visual identity and contextual styling | Contextual Style Engine | Resolve approved style profiles and tokens |
| UI references and design resources | Design Resource Atlas | Curated component and design-system selection |
| Typography and scripts | Typography & Type Engineering Atlas | Font, shaping, RTL/LTR and accessibility requirements |
| Image, video and audio assets | Media & Motion Foundry | Asset creation and conversion through its adapters |
| Web/PWA packaging and target routes | UAPGE | Build route and target compatibility |
| Artifact formats and packaging knowledge | Artifact Atlas / AEDS | Select output profile |
| Delivery identity, integrity and acceptance | Delivery Control Plane | Manifest, hashes, verification and handover |
| Workspace composition | EKTA Studio + UWIA | User interface and adapter composition |
| Optional local model acquisition/runtime | AI Foundry + Inference Shell | Local inference; never required for deterministic generation |
| Android native build | JARYAN Android Forge | Specialist adapter only when a native Android target is requested |
| 3D geometry | SHEED-FORGE | Separate domain; reuse adapter patterns, not CAD engines |

## 4. Canonical atlas federation

The website profile consumes the following atlas authorities by reference. Their content remains in their canonical locations.

| Atlas ID | Atlas | Canonical location | Factory responsibility |
|---|---|---|
| EKTA-ATL-000002 | Universal Knowledge Atlas | `docs/UNIVERSAL_KNOWLEDGE_ATLAS/` | Subject and discipline classification |
| EKTA-ATL-000011 | Applied Systems Engineering Atlas | `docs/APPLIED_SYSTEMS_ENGINEERING_ATLAS/` | System requirements, lifecycle and verification |
| EKTA-ATL-000013 | AI Systems Engineering Atlas | `docs/AI_SYSTEMS_ENGINEERING_ATLAS/` | AI system architecture and evaluation |
| EKTA-ATL-000014 | Systems Graph/Vector/Signal Atlas | `docs/SYSTEMS_GRAPH_VECTOR_SIGNAL_ATLAS/` | Data visualization, graph and signal interfaces |
| EKTA-ATL-000009 | Software Intelligence Atlas | `docs/SOFTWARE_INTELLIGENCE_ATLAS/` | Framework, library, CMS and provider selection |
| EKTA-ATL-000015 | Language Systems Atlas | `docs/LANGUAGE_SYSTEMS_ATLAS/` | Language and communication requirements |
| EKTA-ATL-000016 | Creative Arts & Engineering Atlas | `docs/CREATIVE_ARTS_ATLAS/` | Visual, interaction and media principles |
| EKTA-ATL-000018 | Typography & Type Engineering Atlas | `docs/TYPE_ATLAS/` | Typography, scripts, shaping and bidi |
| EKTA-ATL-000022 | Artifact Engineering & Delivery | `docs/ARTIFACT_ATLAS/` | Output formats, packaging and constraints |
| EKTA-ATL-000027 | RAG Engineering Atlas | `docs/RAG/` | Retrieval architecture and evaluation |
| EKTA-ATL-000021 | Orchestration Atlas | `docs/ORCHESTRATION_ATLAS/` | Workflow theory and orchestration patterns |
| EKTA-ATL-000026 | Application Atlas | `docs/APP_ATLAS/` | Application ecosystem discovery and comparison |
| EKTA-ATL-000017 | Rust Atlas | `docs/RUST_ATLAS/` | Rust/WASM/native implementation options where justified |
| EKTA-ATL-000019 | Semiconductor Atlas | `docs/semiconductor-atlas/` | Device/platform knowledge for embedded or edge sites |
| EKTA-ATL-000005 | Hardware and Embedded Systems Engineering Atlas | `docs/HARDWARE_ENGINEERING/` | Hardware lifecycle, safety, manufacturing and embedded constraints |
| EKTA-ATL-000004 | Electronics Identification and Intelligence | `encyclopedia/electronics/eid/` | Component identification and evidence-backed part intelligence |
| EKTA-ATL-000003 | Computational Engineering and Spatial Sciences Atlas | `docs/COMPUTATIONAL_ENGINEERING_ATLAS/` | Geometry, computation and spatial engineering foundations |
| EKTA-ATL-000029 | Electronics, Digital Logic and Processor Engineering Atlas | `docs/ELECTRONICS_DIGITAL_PROCESSOR_ATLAS/` | Digital systems, processors and embedded interfaces |
| EKTA-ATL-000030 | Persian Mathematical Geometry and Proportion Atlas | `docs/PERSIAN_MATHEMATICAL_GEOMETRY_ATLAS/` | Proportion, geometric construction and Iranian design heritage |
| EKTA-ATL-000020 | Scientific & Engineering Systems Atlas | `docs/SCIENTIFIC_ENGINEERING_ATLAS/` | Scientific/engineering content and lab workflows |
| EKTA-ATL-000028 | Grand Systems Architecture Atlas | `docs/GSA/` | Jurisdictional and institutional systems content when relevant |

| EKTA-ATL-000001 | EKTA Engineering Knowledge Atlas | `taxonomy/MASTER_TAXONOMY.md` | Stable identifiers, predicates, provenance and engineering taxonomy |
| EKTA-ATL-000006 | PAPERFORGE Atlas | `docs/PAPERFORGE_ATLAS/` | Print, PDF, color, surface and packaging requirements for print-oriented sites |
| EKTA-ATL-000010 | Customer, User and Commerce Operations Atlas | `docs/CONTENT_OPERATIONS/` | Customer journeys, conversion, commerce and content operations |
| EKTA-ATL-000012 | Poetic Engineering and Cross-Domain Meaning Atlas | `docs/POETIC_ENGINEERING/` | Editorial, literary and cross-domain meaning; not a source for technical claims |
| EKTA-ATL-000023 | Ganjoor Knowledge Integration Atlas | `docs/GANJOOR_KNOWLEDGE_ATLAS/` | Persian literature corpus, search, rights and provenance |
| EKTA-ATL-000024 | Neurocognitive and Brain-Body Systems Atlas | `docs/NEUROCOGNITIVE_ATLAS/` | Only for relevant educational or informational content with domain evidence |
| EKTA-ATL-000025 | Human Performance, Physical Education, Sport and Nutrition Atlas | `docs/SPORT_MOVEMENT_PERFORMANCE_ATLAS/` | Sport, physical education, movement and nutrition-related website domains |

Other domain atlases are discoverable through `registry/atlases.json`; this table is the factory's primary integration set, not an exhaustive copy of the atlas registry.

## 4.1 Atlas selection policy

All 28 active atlas identities are now available to the website profile through the canonical registry. The two deprecated records for EKTA Studio and JARYAN Android Forge are excluded from atlas selection; they remain discoverable as subsystems through the repository integration map.

Selection policy:
1. Read `registry/atlases.json` and `registry/relations.json`; never copy atlas content into a second website knowledge store.
2. Use the UAPGE brief's subject, audience, site class, locale and requested features to select relevant active atlas IDs.
3. Apply universal taxonomy and system-engineering authorities first; add specialist atlases only when the website domain requires them.
4. Traverse only approved relation types and a bounded relation depth; record the atlas IDs and source paths used in the project evidence manifest.
5. Exclude `DEPRECATED`, `BLOCKED`, `UNKNOWN` and `REQUESTED` records from automatic context selection unless an explicit review permits them.
6. Preserve provenance and distinguish sourced facts from generated copy and unverified placeholders.

**Runtime status:** a deterministic read-only resolver is implemented. It selects active atlas IDs from brief topic tags and bounded typed relations, then emits a revision-linked reference manifest. It does not copy or retrieve atlas content. Plugin Orchestration remains plan-only because the context and generator plugin manifests are `registered` / `manual_handoff`, not `available`.

## 5. Factory data flow

1. **Intent intake:** identify website class, audience, user journey, conversion goal and target.
2. **Evidence resolution:** retrieve relevant canonical records and sources; unresolved business facts remain placeholders.
3. **Brief compilation:** populate the existing UAPGE Application Brief; no parallel website brief schema.
4. **Design resolution:** reference approved style profiles, design resources, typography and accessibility constraints.
5. **Architecture selection:** choose static site, PWA, content site, web app or external platform based on actual requirements.
6. **Route planning:** inspect declared adapter capability, host readiness, dependencies, cost and policy.
7. **Generation:** use the current deterministic UAPGE Web/PWA scaffold or a separately reviewed provider adapter.
8. **Verification:** run schema, structure, security, accessibility, responsive, performance and functional tests.
9. **Packaging:** use Artifact Atlas and Delivery Control Plane; do not create a second delivery lifecycle.
10. **Handover:** provide source, artifact inventory, SHA-256, test evidence, operating instructions and known limitations.

## 6. Current executable boundary

| Capability | Current evidence |
|---|---|
| UAPGE brief validation | Implemented in `runtime/ekta_runtime/uapge.py` |
| Atlas context selection | PARTIAL — read-only resolver in `runtime/ekta_runtime/website_context.py`; no atlas-content retrieval or automatic plugin execution | `registry/atlases.json` and `registry/relations.json` remain authoritative |
| Plugin workflow planning | Registered in `orchestration/workflows/uapge-website-generation.json`; plan-only | `uapge.website.generator` remains `registered` / `manual_handoff`; automatic execution is BLOCKED until a reviewed adapter exists |
| Static Web scaffold | Implemented; automated verification must be run at exact head |
| PWA manifest and service-worker scaffold | Implemented; browser/offline verification not established here |
| Website-specific multi-page generator | Not implemented |
| CMS/content editor | Not implemented by UAPGE |
| Database/auth/payment integration | Not implemented by UAPGE |
| Visual design-token resolver | Existing design authorities documented; UAPGE adapter not established |
| Browser automation and accessibility suite | Not established as an integrated UAPGE gate |
| Website Maker external handoff | Separate optional provider integration |
| Production deployment and DNS | Not exposed by the Website Maker connector contract; UAPGE adapter not established |

A scaffold is not a production website. Do not promote maturity based on generated files alone.

## 7. Standard commands

From the repository root, after installing the declared EKTA development environment:

```bash
uapge engines
uapge validate --brief docs/UAPGE/examples/sheed-powerhub-brief.json
uapge generate --brief docs/UAPGE/examples/sheed-powerhub-brief.json --output build/uapge/sheed-powerhub
```

The output path must not already exist. The generator does not install dependencies, execute generated code or access the network.

## 8. Provider strategy

Provider selection is a replaceable adapter decision:
- local UAPGE generator: deterministic baseline, no external account required;
- [Website Maker provider dossier](../WEBSITE_MAKER_ATLAS/README.md): observed ChatGPT integration contract and Emergent handoff; optional hosted handoff subject to provider terms and user consent;
- future static-site, CMS, full-stack or visual-builder adapters: only after source, license, compatibility, security and test review.

No provider is canonical. The UAPGE Application Brief remains provider-neutral.

## 9. Promotion gates

A website-generation capability may be called `IMPLEMENTED` only when its adapter, schema, tests and reproducible output are present. It may be called `VALIDATED` only after exact-head test evidence, browser/runtime checks and acceptance results are recorded.

Required gates: brief validity, deterministic generation, no-overwrite behavior, safe output paths, no arbitrary execution, RTL/LTR correctness, WCAG 2.2 target review, responsive breakpoints, Core Web Vitals measurement, link/form behavior, dependency/license review, package integrity and explicit publish approval.
