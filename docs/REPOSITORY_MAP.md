# EKTA Repository Map

```text
EKTA/
├── README.md
├── CONTRIBUTING.md
├── GOVERNANCE.md
├── CHANGELOG.md
├── LICENSE-STATUS.md
├── docs/
│   ├── USER_DOCUMENTATION_INDEX.md
│   ├── EWAR/               # Integrated engineering workbench and automation runtime
│   ├── PROJECT_OVERVIEW.md
│   ├── USER_SETUP.md
│   ├── USER_INSTALLATION.md
│   ├── USER_MANUAL.md
│   ├── INPUT_GUIDE.md
│   ├── INDEPENDENCE_AND_RECOVERY.md
│   ├── TROUBLESHOOTING.md
│   ├── AGENT_ONBOARDING.md
│   ├── QR_FAST_RESPONSE/ # Offline-first QR decoding adapters, signed actions, security and benchmarks (initial runtime slice)\n│   ├── semiconductor-atlas/ # Semiconductor, IC, processor and MCU engineering atlas
│   ├── HARDWARE_ENGINEERING/DOMAIN_RESEARCH_2026-12-15/ # Page-reviewed electronics, electrical, robotics and mechatronics source atlas
│   └── architecture, governance, continuity, roadmap, handoff
├── taxonomy/             # 26 territories, 28 operational domains, 10 layers, 30 knowledge types, relations
├── encyclopedia/         # canonical concepts and engineering knowledge
├── maps/                 # stack, domain, cross-layer and graph maps
├── schemas/              # machine-readable data contracts
├── research/             # literature and source assessment
├── references/           # standards, tools and primary-source indexes
├── decision-lab/         # RFCs and ADRs
├── execution-lab/        # playbooks, checklists and workflows
├── workflows/            # knowledge intake and maintenance procedures
├── projects/             # project implementations and subsystem specifications
│   ├── instagram-content-intelligence/ # Instagram URL intake, evidence archive and analysis handoff
│   └── sheed-forge/      # Manifest-driven multi-engine geometry build, QA and artifact delivery
├── runtime/
│   ├── ekta_runtime/      # Python services, search, API, EID and repository facade
│   └── web/               # Persian RTL browser workbench, including /eid
├── scripts/               # local launch scripts
├── templates/             # canonical record and work-item forms
├── tools/                 # validators and graph builder
├── tests/                 # runtime, workspace API and repository tests
└── .github/workflows/     # continuous integration gates
```

## Directory rules
- docs: project, product, user, developer, governance, lifecycle, continuity and domain-atlas documentation.
- taxonomy: canonical classification registries.
- encyclopedia: canonical knowledge records; IDs are stable.
- maps: human-readable and generated knowledge maps.
- schemas: machine-readable data contracts.
- research: literature discovery, source metadata and provenance.
- references: curated standards, tools and primary-source indexes.
- decision-lab: proposals and accepted/rejected decisions.
- execution-lab: repeatable procedures and verification.
- workflows: intake, review, publishing and maintenance procedures.
- runtime: local-first services, API and browser explorer.
- scripts: local start and maintenance scripts.
- templates: reusable record and work-item forms.
- tools/tests: automation, validators and test coverage.
- .github/workflows: continuous integration gates.

## Naming
Use stable IDs in canonical filenames, e.g. EKTA-CON-000001-runtime.md. IDs are immutable and never recycled. Use lowercase kebab-case for scripts and assets. Do not silently rename a stable ID.


## EID — Electronics Identification & Intelligence

EID is scoped beneath the existing encyclopedia rather than creating a parallel root taxonomy.

```text
encyclopedia/
└── electronics/
    └── eid/
        ├── README.md
        ├── 01-project-charter.md
        ├── 02-system-architecture.md
        ├── 03-identification-protocol.md
        ├── 04-image-acquisition-standard.md
        ├── 05-marking-decoding-method.md
        ├── 06-package-and-taxonomy.md
        ├── 07-source-and-datasheet-verification.md
        ├── 08-evidence-and-confidence.md
        ├── 09-electrical-test-and-safety.md
        ├── 10-case-data-model.md
        ├── 11-source-register.md
        ├── 12-roadmap-and-acceptance.md
        ├── adr/
        ├── cases/          # Markdown investigation narratives + structured JSON case records
        ├── schemas/        # case, component, marking, datasheet and package contracts
        ├── taxonomy/       # component classes and package family registries
        └── templates/
```

See [EID index](../encyclopedia/electronics/eid/README.md). EID reuses parent taxonomy, source/evidence conventions and governance.

## Knowledge Intelligence — RAG and MCP

- `docs/KNOWLEDGE_INTELLIGENCE/` — integrated RAG, MCP Client/Server/Gateway architecture, retrieval contracts, security/governance and phased acceptance criteria.
- RAG reuses canonical Git-native records, source/evidence provenance, existing typed graph and Plugin Orchestration policy; derived lexical/vector indexes are rebuildable projections.
- MCP reuses Plugin Orchestration and shared policy gates; ICI's local stdio server remains a bounded subsystem implementation. General EKTA-wide RAG runtime and MCP Client/Server/Gateway remain PROPOSED / NOT IMPLEMENTED until code and tests establish them.


## PowerBox P30 product package\n\n- `docs/INVENTION_FACTORY/products/powerbox-p30/` — product requirements, mechanical/electrical architecture, preliminary BOM, source register, verification gates and progress ledger.\n- `assets/powerbox-p30/` and `cad/powerbox-p30/` — authored SVG and parametric OpenSCAD concept assets; not released manufacturing drawings.\n- `tools/powerbox_p30/` — asset consistency validator and byte-preserving original-media intake utility.\n\n## AI Systems Engineering Atlas\n\n- `docs/AI_SYSTEMS_ENGINEERING_ATLAS/` — system architecture, component taxonomy, models/inference, multimodal, agents, data/memory, infrastructure, safety, evaluation, provider comparison, implementation guide and roadmap.\n- `docs/AI_SYSTEMS_ENGINEERING_ATLAS/SOURCE_REGISTER.csv` and `system-catalog.json` — source register and machine-readable component/relationship catalog.\n- `schemas/ai-system-component.schema.json` — component catalog contract.\n- `assets/ai-systems-atlas/` — six authored SVG reference diagrams.\n- `tools/validate_ai_system_atlas.py` — schema, relationship, source and SVG consistency validator.\n\n## Additional engineering foundations

- `docs/MATHEMATICAL_UNIVERSE/`, `schemas/mathematical-object.schema.json`, `schemas/coordinate-frame.schema.json`, `runtime/ekta_runtime/mathematics.py`: MUA contracts and reference validation.
- `projects/vel/`, `runtime/ekta_runtime/vel.py`, `schemas/vel-model.schema.json`, `tools/validate_vel.py`: VEL model language and validator.
- `docs/USDO_*.md`, `taxonomy/usdo-facets.yml`, `schemas/usdo-entity.schema.json`: non-canonical USDO descriptive facets.
- `orchestration/`, `docs/ORCHESTRATION/`, `tools/validate_orchestration.py`: active workstream registry and dependency checks.
- `docs/ENGINEERING_*.md`, `taxonomy/ENGINEERING_ORGANIZATION_VIEW.json`: non-canonical engineering organization crosswalk.
- `docs/INTEGRATION/`, `docs/PROJECT_CONTINUITY/`, `upds/`, `runtime/ekta_runtime/upds_registry.py`: proposed UPDS and continuity foundation.
- `encyclopedia/methods/`, `templates/collaboration/`: collaboration engineering atlas and reusable templates.
- `research/sources/`, `references/sources/`, `workflows/INGEST_GITHUB_DOCS.md`: external source registry and curated ingestion metadata.

These locations describe implemented files on this branch, not necessarily complete runtime products or approved canonical knowledge.


## Unified architecture and integration contract

The repository-wide architecture and subsystem integration rules are defined in [UNIFIED_ARCHITECTURE.md](UNIFIED_ARCHITECTURE.md). The machine-readable path/ownership map is [REPOSITORY_INTEGRATION_MAP.yml](REPOSITORY_INTEGRATION_MAP.yml), and actual search/graph limits are documented in [REPOSITORY_COVERAGE.md](REPOSITORY_COVERAGE.md). The `execution-lab/` directory now contains an additive navigation index only; existing workflows, projects, tools and tests remain in their original locations. See the repository-root [AGENTS.md](../AGENTS.md) for non-destructive contributor/agent rules.


## JARYAN Android Forge

Android Forge is documented as an additive software-engineering subsystem. Its project charter, architecture, engine contract, implementation plan, local operator guide and architecture decision are under `docs/ANDROID_FORGE/`. The engine-neutral project manifest contract is under `schemas/android-forge-project.schema.json`.

The current V0.1 implementation includes the `jaf` local CLI, environment inspection, engine registry, manifest validation, non-overwriting project initialization and Kotlin source scaffold under `runtime/ekta_runtime/android_forge.py`, with regression coverage in `tests/test_android_forge.py`. Gradle project generation, build execution, APK/AAB packaging, signing and additional engine adapters remain unimplemented. Exact-main CI verifies the current test suite; real Android builds and device validation remain NOT RUN.




## Texture, Structure & Pattern Atlas (TSPA)

- `docs/TEXTURE_PATTERN_ATLAS/` — cross-disciplinary atlas for texture, surface topography, material microstructure, textile structures, pattern geometry, fabrication, metrology and digital material pipelines.
- Reuses UKA, CAEA, PAPERFORGE, USDO and existing EKTA taxonomy/evidence contracts; it does not add a parallel master taxonomy.
- `assets/texture-patterns/` — eight original SVG schematics; these are illustrative diagrams, not measured specimens.
- `docs/TEXTURE_PATTERN_ATLAS/schemas/` and `templates/` — pattern-record schema and surface-specimen template.
- `docs/TEXTURE_PATTERN_ATLAS/visual-asset-index.json`, `PATTERN_CATALOG.csv`, `VISUAL_SPECIMEN_LIBRARY.md` and `gallery.html` — asset provenance, structured catalogue and visual navigation.
- `tools/tspa/validate_tspa_assets.py` — validates manifest paths, SVG XML/accessibility metadata, JSON and catalogue consistency. CI executes this validator.
- Canonical concept population, measured specimen acquisition and runtime integration remain staged work.

## PAPERFORGE ATLAS

- `docs/PAPERFORGE_ATLAS/` — paper, pulp, fibers, printing, color, inks, coatings, surfaces, packaging, testing, production and commercialization domain documentation.
- `schemas/paperforge-material.schema.json` — proposed specialist material record contract.
- `schemas/paperforge-process.schema.json` — proposed specialist process record contract.
- `taxonomy/domains.yml` — additive `paper-print-color-engineering` operational domain.

PAPERFORGE reuses the existing territory/layer/knowledge-type registries, canonical identifiers, evidence model, graph, runtime and CI. It does not create a separate repository or duplicate master taxonomy.


## EKTA Universe — ecosystem operating model

```text
docs/EKTA_UNIVERSE/
├── README.md                    # Product purpose, ecosystem boundaries, launch scope
├── ARCHITECTURE.md              # Planes, canonical data, integration and trust boundaries
├── NAVIGATION_AND_ADDRESSING.md # Stable addresses, forest, graph, search and routes
├── ROADMAP_AND_MATURITY.md      # Phases, workstreams, maturity and release gates
└── SYSTEM_MAP.mmd               # Mermaid system topology
```

These documents are additive integration/navigation artifacts. Existing subsystem files remain in their original locations and retain local authority for their own detailed contracts.


## HES and Plugin Orchestration — merged baseline

- `docs/HARDWARE_ENGINEERING/` — HES charter, architecture, lifecycle, module catalog, research plan, decisions, roadmap and bounded Altium/Proteus/Arduino/Raspberry Pi dossiers.
- `docs/EKTA_INTELLIGENCE/UNDERSTANDING_MODEL.md` — three maturity levels and Engineering Intelligence capability model.
- `docs/PLUGIN_ORCHESTRATION/README.md` — declarative registry, capability policy, workflow DAG and current execution boundary.
- `orchestration/plugins.yml` and `orchestration/HES_PARALLEL_WORKSTREAMS.yml` — plugin inventory and seven HES workstreams.
- `schemas/plugin-manifest.schema.json`, `schemas/plugin-workflow.schema.json`, `schemas/hardware-digital-twin.schema.json` — machine-readable contracts.
- `runtime/ekta_runtime/plugin_orchestrator.py` and `tests/test_plugin_orchestrator.py` — plan-only registry and deterministic DAG planner.

PR #70 merged the HES/plugin foundation; PR #71 merged its five-file continuity crosswalk. PR #64 remains a stale draft and is not a safe merge candidate. External plugin execution, authenticated grants, sandboxing, persistent jobs, vendor adapters and physical hardware operations are not implemented.


## Instagram Content Intelligence (ICI)

- `projects/instagram-content-intelligence/` — معماری، راهنمای کاربر، مدل امنیت و حقوق، ارزیابی Adapterها، Schemaها، تصمیمات و Agent Skill.
- `runtime/ekta_runtime/instagram_urls.py` و `instagram_intake.py` — نرمال‌سازی URL و ساخت Manifest محلی.
- `runtime/ekta_runtime/instagram_acquisition.py` — Adapterهای اختیاری yt-dlp/gallery-dl، کنترل مجوز، محدودیت فایل و هش.
- `runtime/ekta_runtime/instagram_mcp.py` — MCP محلی stdio برای ثبت لینک، دریافت رسانه و تحویل تصویر/فریم ویدئو.
- `tools/instagram_content_intake.py` و `tools/instagram_content_acquire.py` — رابط CLI.
- `tests/test_instagram_content_intake.py` و `tests/test_instagram_content_acquisition.py` — آزمون‌های intake و acquisition.

این موارد روی شاخه PR #77 پیشنهاد شده‌اند؛ وضعیت live acquisition و remote MCP برابر NOT RUN است.


## UAPGE — Universal Application Packaging & Generation Engine

- `docs/UAPGE/` — cross-platform application intake, pack specification, route planning, build matrix, security model and JAF integration boundary.
- `docs/UAPGE/WEBSITE_ENGINEERING_FACTORY.md`, `WEBSITE_PIPELINE_AND_QA.md` and `ATLAS_INTEGRATION_AND_DEDUPLICATION.md` — website-specific UAPGE profile, federated knowledge crosswalk, quality gates and overlap decisions; no second website-generation runtime.
- `docs/UAPGE/WEBSITE_IMPLEMENTATION_ROADMAP.md` — phased runtime work, acceptance criteria, release promotion gates and low-cost static-site MVP sequence.
- `docs/WEBSITE_MAKER_ATLAS/` — legacy path retained for the optional external Website Maker provider dossier; it is not a canonical atlas or local generation runtime.
- `orchestration/workflows/uapge-website-generation.json` and `orchestration/plugins.yml` — plan-only Website Factory workflow and manual-handoff UAPGE generator registration; no automatic plugin execution is enabled.
- `runtime/ekta_runtime/website_context.py` — read-only deterministic atlas selector for UAPGE briefs; returns canonical references and relation evidence without copying atlas content.
- `samples/website-maker/sheed-powerhub/` — hand-authored concept landing page; not an output generated by the current UAPGE scaffold engine.
- `schemas/uapge-pack.schema.json` and `schemas/uapge-project.schema.json` — declarative pack and project contracts.
- `decision-lab/ADR-UAPGE-0001-application-engineering-boundary.md` — proposed UAPGE/JAF responsibility split.
- UAPGE reuses EKTA taxonomy, evidence/provenance, runtime conventions and CI. JARYAN Android Forge remains the Android-specific build subsystem. No UAPGE runtime adapter or native package build is claimed by this documentation/schema foundation.

## PESA — Power Electronics & Supply Engineering Atlas

- `docs/HARDWARE_ENGINEERING/POWER_SUPPLY/` — power electronics curriculum, design workflow, topology atlas, component/magnetics, simulation/verification, safety, fault diagnosis, practical projects and source register.
- `schemas/power-supply-design.schema.json` — revision-aware design record linked to canonical EID component identities.
- `runtime/ekta_runtime/pesa_calculations.py` — idealized first-order buck CCM calculation aid; no hardware actuation.
- `tests/test_pesa_calculations.py` and `tests/test_pesa_schema.py` — calculation and schema regression tests.



## Independent project integrations

- `integrations/gtc`: existing pinned GTC submodule.
- `integrations/3dcap`: pinned 3DCAP source reference; initialize with `git submodule update --init --recursive`.
- `docs/integrations/`: source inventory, technical crosswalk, evidence, execution handoff and license/dependency review.

External project source remains governed by its own repository. A submodule pointer is not a license grant and does not imply EKTA has validated the external application.


## Universal Engineering & Intelligence Laboratory (UEIL)

- `docs/UNIVERSAL_ENGINEERING_LAB/`: integrated local-first engineering laboratory architecture, deployment profiles, hardware platform, device adapters, AI automation, toolchains, safety, evidence, roadmap and acceptance criteria.
- `catalogs/ueil/`: descriptive capability and deployment profile catalogs; these do not grant authorization.
- `schemas/ueil-*.schema.json`: device and capability contracts.
- `tests/test_ueil_contracts.py`: schema, catalog, safety-default and navigation contract tests.

UEIL is a specialist EKTA domain. It reuses existing Engineering Enablement, CESA, NCEA, HES, EID, semiconductor, Agent Ecosystem, Execution Lab, EKTA Studio, VES and Invention Factory assets. See [UEIL integration crosswalk](UNIVERSAL_ENGINEERING_LAB/INTEGRATION_CROSSWALK.md). The architecture baseline is proposed; device adapters, job scheduling, cloud dispatch and physical actuation are not implemented by these documents.


## RIMF — Robotics & Intelligent Manufacturing Factory

- `docs/ROBOTICS_MANUFACTURING_FACTORY/` — domain architecture, knowledge atlas, component catalog, AI engine design, workflows, safety and roadmap.
- `orchestration/robotics_engines.yml` and `schemas/robotics-engine-manifest.schema.json` — declarative engine catalog and manifest contract.
- `runtime/robotics_factory/engine_registry.py` — read-only registry loader and deny-by-default plan-only coordinator.
- `tests/test_robotics_engine_registry.py` — registry and authorization-gate tests.
- `runtime/robotics_factory/robot_model.py` — first deterministic URDF subset parser and forward-kinematics engine.
- `tests/test_robot_model.py` — model topology, joint limits and transform tests.

The initial coordinator does not execute models, adapters, external processes or physical devices. HES remains authoritative for electronics/embedded systems; UEIL remains the lab infrastructure.


## Electronics, Digital Logic & Processor Engineering Atlas (EDPA)

- `docs/ELECTRONICS_DIGITAL_PROCESSOR_ATLAS/` — scientific foundations, circuit/electronic systems, digital logic, computer/processor engineering, system design, verification, standards and execution roadmap.
- EDPA is an additive knowledge atlas. HES owns integrated hardware/embedded lifecycle; Semiconductor Atlas owns device and processor part-family records; EID owns component identification; PESA owns detailed power conversion; UEIL owns laboratory deployment and execution boundaries.
- EDPA reuses existing EKTA taxonomy, stable identifiers, source/evidence model and graph. It does not create a duplicate component registry or standards text repository.


## Scientific & Engineering Systems Atlas

- `docs/SCIENTIFIC_ENGINEERING_ATLAS/` — cross-disciplinary coverage, laboratory architecture, toolchain crosswalk and phased implementation roadmap.
- Reuses the existing canonical taxonomy, UEIL laboratory architecture, merged processing-engine contract/registry (PR #99), and Knowledge Intelligence architecture (PR #100).
- The atlas is a discovery and coverage map. It does not imply that every listed discipline, tool, laboratory or engine is implemented, installed, commissioned or validated.


## BAIE — Bus Architecture & Interconnect Engineering

- `docs/ELECTRONICS_DIGITAL_PROCESSOR_ATLAS/BUS_ARCHITECTURE/` — system, data, address, control, power/PDN, topology, protocol, verification and calculator references.
- `schemas/bus-interface.schema.json` and `examples/bus-interface-record.example.json` — interface metadata contract and illustrative record.
- `runtime/ekta_runtime/bus_calculations.py` — pure first-order throughput, address-capacity, power-path and capacitor-transient calculators.
- `tests/test_bus_calculations.py` and `tests/test_bus_schema.py` — calculator and schema regression coverage.
- BAIE is an EDPA/HES specialization and reuses PESA for power-conversion engineering; it does not create a duplicate component registry or taxonomy.


## Content Operations & Distribution Ecosystem (CODE)

- `docs/CONTENT_OPERATIONS/` — integrated content lifecycle, product/service portfolio, channel adapter contract, workflow, data model, commercial model and acceptance roadmap.
- `schemas/content-item.schema.json` — channel-neutral content item contract.
- `schemas/content-channel-adapter.schema.json` — declarative provider adapter manifest; metadata does not grant execution permission.
- CODE reuses `projects/jaryan-creative-studio/` for creative production, `projects/social-platform-connectors/` for official provider connector primitives, `projects/instagram-content-intelligence/` for source intake, and existing Agent Ecosystem / Plugin Orchestration / UWIA for agent and workflow composition.
- The CODE v0.1.0 deposit is documentation/schema only. UI, content database, scheduler, publishing gateway, analytics ingestion and billing are not implemented by this package.

## ECCS — Capability Continuity

- `docs/CAPABILITY_CONTINUITY/`: capability continuity architecture, failure taxonomy and fallback policy.
- `runtime/ekta_runtime/capability_continuity.py`: deterministic policy-first fallback resolver.
- `tests/test_capability_continuity.py`: focused resolver tests.
- ECCS extends Plugin Orchestration and Tool Adapter contracts; it does not create a parallel plugin registry or execute tools itself.


## AI Business Ecosystem Builder

- `docs/AI_BUSINESS_ECOSYSTEM/` — product blueprint, target architecture, open-source candidate stack, security/governance, commercial hypotheses, source register and conversation handoff.
- Reuses Agent Ecosystem, Plugin Orchestration, Knowledge Intelligence and EKTA Studio/UWIA; does not introduce a parallel agent runtime, plugin registry, workflow engine, knowledge store or permission authority.
- **Maturity:** researched/proposed documentation package. SaaS portal, tenant control plane, business connectors, billing, production RAG and autonomous execution are not implemented or validated by this deposit.


## Human–AI Collaboration Engineering

- `docs/HUMAN_AI_COLLABORATION/` — collaboration model, operating protocol, formation history, memory/context governance, learning guide, gap analysis, evaluation, research register and implementation roadmap.
- Extends `encyclopedia/methods/EKTA-MTH-000001-collaboration-engineering.md`; reuses EKTA-DAEES, existing collaboration templates, DARBAST, UPDS/Project Continuity, Agent Ecosystem, Plugin Orchestration, EEF and EKTA-CSE.
- No parallel collaboration atlas, agent registry, skill registry, work-package schema, memory store or workflow runtime is introduced.


## Universal Canonical Memory (UCM)

- `docs/UCM/` — UCM specification draft, architecture, canonical data model, transformation pipeline, validation/security, implementation plan, source register, integration contract and conversation dossier.
- `schemas/ucm/memory-record.schema.json` — draft portable memory-envelope schema.
- `docs/UCM/reference/sqlite-schema.sql` — reference SQLite DDL; not yet wired into runtime.
- UCM reuses existing EKTA taxonomy, relation registry, graph, search and Knowledge Intelligence; no parallel master taxonomy or graph is introduced.
- **Maturity:** documentation and reference-contract deposit on `feat/ucm-universal-canonical-memory-mainline`; executable ingestion/runtime and tests remain NOT IMPLEMENTED.

## EKTA FontLab

- `projects/fontlab/` — local-first font engineering workbench: architecture, source registry, data model, offline synchronization policy, research register, build/test plan, roadmap and initial Python CLI.
- `docs/TYPE_ATLAS/` remains the canonical typography knowledge atlas; `docs/TYPE_ATLAS/VAZIR_NEXT/` remains the flagship typeface design project.


## SHEED-FORGE and inference shell reference

- projects/sheed-forge/ — geometry workbench architecture, manifest contract, engine adapters, QA/security, implementation plan, source register and sample job.
- schemas/sheed-forge-job.schema.json — versioned job manifest contract.
- tools/validate_sheed_forge_manifest.py and tests/sheed_forge/ — manifest validation tooling and contract tests.
- .github/workflows/sheed-forge-contract.yml — read-only CI contract validation; does not execute CAD builds or publish artifacts.
- docs/INFERENCE_SHELL/ — external platform reference and H2H orchestration pattern derived from Hth.pdf and checked against official sources.


## Software Intelligence Atlas (ESIA)

- `docs/SOFTWARE_INTELLIGENCE_ATLAS/` — discovery, architecture, evidence protocol and commercialization assessment.
- `data/software-catalog.json` — curated software seed catalog; upstream identity links require item-level metadata verification.
- `schemas/software-record.schema.json` — software record contract.
- `tools/validate_software_atlas.py`, `tests/test_software_atlas.py` — standard-library structural validation and focused tests.
- `.github/workflows/software-atlas.yml` — focused catalog validation workflow.


## Universal Workbench Integration Architecture (UWIA)

- `docs/UNIVERSAL_WORKBENCH/` owns cross-domain workspace composition, workspace/profile/toolbox contracts, adapter integration, execution boundaries and acceptance gates.
- `docs/UNIVERSAL_WORKBENCH/MEMORY_AND_CREATIVE_INTEGRATION.md` maps UWIA to the existing UCM, Knowledge Intelligence, Model Gateway, EKTA Studio, Media & Motion Foundry and JARYAN Creative Studio owners.
- UWIA reuses existing UCM memory/provenance, Plugin Orchestration, Agent Ecosystem, Workspace services, Media Foundry asset intake and specialist engines. It does not create a parallel memory store, plugin registry, worker scheduler or media engine.
- `tests/test_uwia_memory_creative_integration.py` checks integration navigation and canonical owner paths.

## EKTA Duality Observatory

- `docs/DUALITY_OBSERVATORY/` — project charter, conceptual model, QR/data specification and staged roadmap.
- `apps/duality-observatory/index.html` — offline-capable static web UI with locally rendered QR canvases, knowledge tree and comparison view.
- `assets/duality-observatory/duality-map.svg` — authored conceptual vector diagram.
- `data/duality/duality.json` — canonical messages, QR matrices, tree nodes, comparison dimensions and safeguards.
- `data/duality/taxonomy-crosswalk.json` — curated links to existing EKTA taxonomy IDs; no parallel concept registry.
- `tools/validate_duality_observatory.py` and `tests/test_duality_observatory.py` — structural validation and regression test.

The prototype has no tracking, remote QR dependency, AI classifier or write-back service. Independent scanner verification and authoritative religious-reference review remain release gates.


## Atlas federation and consolidation

- `registry/atlases.json` and `registry/relations.json` — canonical atlas identities and typed federation relations.
- `docs/ATLAS_OF_ATLASES/REPOSITORY_ATLAS_INVENTORY.md` — repository-wide active atlas inventory, embedded sub-atlas classification, deprecated misclassifications and pruning decisions.
- `registry/candidate-atlases.json` — unresolved or resolved candidate provenance; candidate history is retained rather than silently deleted.
