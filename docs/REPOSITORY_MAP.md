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
│   ├── PROJECT_OVERVIEW.md
│   ├── USER_SETUP.md
│   ├── USER_INSTALLATION.md
│   ├── USER_MANUAL.md
│   ├── INPUT_GUIDE.md
│   ├── INDEPENDENCE_AND_RECOVERY.md
│   ├── TROUBLESHOOTING.md
│   ├── AGENT_ONBOARDING.md
│   ├── semiconductor-atlas/ # Semiconductor, IC, processor and MCU engineering atlas
│   └── architecture, governance, continuity, roadmap, handoff
├── taxonomy/             # 26 territories, 25 operational domains, layers, types, relations
├── encyclopedia/         # canonical concepts and engineering knowledge
├── maps/                 # stack, domain, cross-layer and graph maps
├── schemas/              # machine-readable data contracts
├── research/             # literature and source assessment
├── references/           # standards, tools and primary-source indexes
├── decision-lab/         # RFCs and ADRs
├── execution-lab/        # playbooks, checklists and workflows
├── workflows/            # knowledge intake and maintenance procedures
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

## Additional engineering foundations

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


## HES — Hardware & Embedded Systems Engineering (proposed)

The additive HES charter, architecture, four-ecosystem research plan, decision proposals and roadmap are under `docs/HARDWARE_ENGINEERING/`. Its chat-independent session archive is under `docs/PROJECT_CONTINUITY/CHAT_SESSION_ARCHIVE_2026-12-09_HES.md`.

HES reuses EID, the semiconductor atlas, EKTA taxonomy and EKTA Studio's adapter strategy. No HES runtime implementation or complete tool reverse engineering is claimed. This documentation path does not authorize moving existing electronics, EID, semiconductor or project assets.


## EKTA Intelligence and Plugin Orchestration (additive)

- `docs/EKTA_INTELLIGENCE/`: understanding maturity and Engineering Intelligence contracts.
- `docs/PLUGIN_ORCHESTRATION/`: plugin registry, policy, workflow planning and execution-boundary documentation.
- `orchestration/plugins.yml`: declarative plugin/adapter registry.
- `orchestration/HES_PARALLEL_WORKSTREAMS.yml`: seven HES tracks and their dependencies.
- `schemas/plugin-manifest.schema.json`: plugin manifest contract.
- `runtime/ekta_runtime/plugin_orchestrator.py`: safe registry loader and DAG planner.
- `tests/test_plugin_orchestrator.py`: planner and API regression coverage.

These additions do not replace the repository-level workstream registry or EKTA Studio adapter contract.

- `schemas/hardware-digital-twin.schema.json`: revision-aware hardware digital twin data contract.
- `schemas/plugin-workflow.schema.json`: declarative plugin workflow DAG contract.


## PESA — Power Electronics & Supply Engineering Atlas

- `docs/HARDWARE_ENGINEERING/POWER_SUPPLY/`: power conversion science, curriculum, design workflow, topology atlas, components/magnetics, simulation/measurement/verification, safety/standards, fault diagnosis, practical projects and source register.
- `schemas/power-supply-design.schema.json`: revision-aware power supply design record linked to canonical EID component identities.

PESA is a specialist HES domain inside EKTA. It does not create a separate repository, parallel taxonomy or component identity authority.
