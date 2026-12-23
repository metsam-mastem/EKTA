# EKTA
## Engineering Knowledge & Techniques Atlas

**A local-first, evidence-backed engineering knowledge and workbench ecosystem.**

EKTA connects engineering concepts, domains, sources, architectures, tools, decisions and repeatable practices. It helps people and AI systems move from a question or problem to structured understanding, an informed decision, a practical implementation and verifiable evidence.

**فارسی:** اکتا اکوسیستمی محلی‌محور و مبتنی بر شواهد برای کشف، سازمان‌دهی، اتصال، ارزیابی و به‌کارگیری دانش مهندسی است؛ از پژوهش و مفهوم تا تصمیم، ساخت و اعتبارسنجی.

---

## Start here

| I want to… | Start here |
|---|---|
| Understand what EKTA is | [Project Profile](docs/PROJECT_PROFILE.md) |
| Understand its purpose and boundaries | [Product Constitution](docs/PRODUCT_CONSTITUTION.md) |
| Get the full product explanation | [Project Overview](docs/PROJECT_OVERVIEW.md) |
| Understand the system architecture | [Unified Architecture](docs/UNIFIED_ARCHITECTURE.md) |
| Explore the navigation and content model | [Product Information Architecture](docs/PRODUCT_INFORMATION_ARCHITECTURE.md) |
| Learn how humans and AI agents interact | [Human & Agent Access Model](docs/HUMAN_AGENT_ACCESS_MODEL.md) |
| Understand lifecycle, execution and quality gates | [Product Operating Model](docs/PRODUCT_OPERATING_MODEL.md) |
| Find files and subsystem locations | [Repository Map](docs/REPOSITORY_MAP.md) |
| Install and use the current runtime | [User Documentation Index](docs/USER_DOCUMENTATION_INDEX.md) |
| Understand project authority and contribution | [Project Charter](docs/PROJECT_CHARTER.md) · [Governance](docs/GOVERNANCE.md) · [Contributing](CONTRIBUTING.md) |

## What EKTA is

EKTA is not simply a glossary, a document archive, a GitHub repository or an AI chatbot. It is an integrated ecosystem with six cooperating planes:

1. **Knowledge** — taxonomy, canonical concepts, methods, techniques and maps.
2. **Evidence** — sources, claims, provenance, references and verification records.
3. **Experience** — the user workspaces through which people and agents discover and use knowledge.
4. **Engineering** — architectures, projects, tools, procedures and implementations.
5. **Platform** — runtime, web workbench, APIs, CLI, local indexes and replaceable adapters.
6. **Governance** — schemas, policies, approvals, decisions, validation and release evidence.

These are logical responsibilities, not six new services or duplicate repositories. Existing subsystem ownership and canonical registries remain in place.

## The user journey

`Discover → Capture → Structure → Connect → Evaluate → Decide → Execute → Verify → Learn`

<details>
<summary>Four connected workspaces</summary>

- **DISCOVERY** — start from a question, problem, source, artifact or research task; gather evidence and candidate knowledge.
- **ENCYCLOPEDIA** — inspect canonical concepts, architectures, methods, techniques, standards, tools, systems and typed relationships.
- **DECISION LAB** — compare alternatives against criteria, constraints, costs, risks and trade-offs; preserve the rationale in decision records.
- **EXECUTION LAB** — use playbooks, workflows and project assets; run bounded experiments and capture verification evidence.

These are connected workspaces and lifecycle stages, not necessarily separate applications or services. A user can enter at any stage.

</details>

## Engineering portfolio

EKTA's knowledge portfolio spans:

- Mathematics, science and systems engineering.
- Software engineering, computer science, operating systems and platform engineering.
- Data, databases, search, knowledge representation and distributed systems.
- Artificial intelligence, machine learning, model runtimes, agents and AI infrastructure.
- Electronics, semiconductors, computer architecture, PCB, firmware and embedded systems.
- Mechanical engineering, materials, manufacturing and product fabrication.
- Robotics, control, automation and mechatronics.
- Networking, communications, cybersecurity, safety and reliability.
- Testing, verification, validation, quality and engineering operations.
- UX, UI, human-machine interaction and accessible workbenches.
- Research methods, standards, project engineering and interdisciplinary applications.

The authoritative classification is in [taxonomy/](taxonomy/). Territory, domain, system layer and knowledge type are separate axes and must not be conflated.

## How the parts connect

```text
People / AI Agents / Tools
          |
          v
DISCOVERY — ENCYCLOPEDIA — DECISION LAB — EXECUTION LAB
          |
          v
Shared Knowledge & Evidence Foundations
  ├─ Identity, taxonomy and schemas
  ├─ Canonical records and typed relationships
  ├─ Sources, claims and provenance
  ├─ Validation, status and evidence
  └─ Governance, decisions and continuity
          |
          v
Platform & Delivery
  ├─ Local-first runtime, web workbench, APIs and CLI
  ├─ Orchestration and bounded adapters
  └─ Validators, tests, CI and release evidence
          |
          v
Reviewed, traceable and reusable outcomes
```

Canonical project knowledge and source code remain in Git. Search indexes, graph exports, rendered pages, caches and AI context are derived views; they must not silently become competing sources of truth.

## Access surfaces

| Surface | Role |
|---|---|
| GitHub repository | Canonical source, history, review and collaboration |
| Web workbench | Human navigation, search and workspace experience |
| Local/offline runtime | Device-side services and local workflows where implemented |
| CLI / API | Scriptable access and integration |
| AI assistants and agents | Bounded retrieval, analysis and reviewable proposals |
| Plugins and adapters | Optional external capabilities behind permission and evidence gates |

Read, analyze, draft, write, execute, approve, publish and administer are distinct capabilities. AI-generated content is not canonical or verified until it passes the relevant review and validation.

## Current capability and maturity

EKTA is an evolving engineering knowledge and platform project. Capabilities differ by subsystem. A document, registry entry or discovered tool does not prove that a feature is installed, integrated, tested or validated.

Use the [Project State](docs/PROJECT_STATE.md), [Active Work Register](docs/ACTIVE_WORK.md), [Completion Sweep](docs/audits/EKTA_COMPLETION_SWEEP_2026-12-15.md) and subsystem-specific evidence for current status. Do not infer a single project-wide completion percentage from mixed workstreams.

## Selected systems and atlases

- [Atlas of Atlases](docs/ATLAS_OF_ATLASES/README.md) — atlas directory and cross-links.
- [Software Intelligence Atlas](docs/SOFTWARE_INTELLIGENCE_ATLAS/README.md) — software discovery and assessment.
- [AI Systems Engineering Atlas](docs/AI_SYSTEMS_ENGINEERING_ATLAS/README.md) — AI system architecture and components.
- [Knowledge Intelligence / RAG & MCP](docs/KNOWLEDGE_INTELLIGENCE/README.md) — retrieval and tool integration architecture.
- [Universal Canonical Memory](docs/UCM/README.md) — canonical memory model.
- [Universal Workbench Integration](docs/UNIVERSAL_WORKBENCH/README.md) — workbench integration.
- [Runtime Modes](docs/RUNTIME_MODES/README.md) — local, offline, online and hybrid runtime boundaries.
- [Plugin Orchestration](docs/PLUGIN_ORCHESTRATION/README.md) — capability discovery and governed orchestration.
- [Engineering Fabric](architecture/engineering-fabric/README.md) — cross-subsystem integration contracts.
- [SHEED-FORGE](projects/sheed-forge/README.md) — geometry build and delivery workbench.
- [Invention Factory](docs/INVENTION_FACTORY/README.md) — discovery-to-product engineering.
- [Media & Motion Foundry](docs/MEDIA_MOTION_FOUNDRY/README.md) — media and creative engineering.
- [StickerForge](docs/STICKERFORGE/README.md) — sticker production workflow.

## Repository map

| Path | Responsibility |
|---|---|
| `taxonomy/` | Canonical classification registries |
| `encyclopedia/` | Canonical knowledge records and specialist atlases |
| `research/`, `references/` | Sources, research and provenance |
| `schemas/`, `templates/` | Data contracts and reusable forms |
| `architecture/`, `maps/` | Cross-cutting architecture and navigation maps |
| `decision-lab/` | RFCs and architecture/engineering decisions |
| `execution-lab/`, `workflows/` | Playbooks and repeatable procedures |
| `projects/` | Scoped projects and subsystem implementations |
| `runtime/`, `apps/` | Runtime services and user-facing applications |
| `orchestration/` | Workstream and dependency coordination |
| `tools/`, `tests/` | Validators, automation and tests |
| `.github/workflows/` | CI and repository automation |
| `docs/` | Product, user, architecture, governance and continuity documentation |

See the [full Repository Map](docs/REPOSITORY_MAP.md) for detailed path ownership and integration rules.

## Governance and contribution

- The [Project Charter](docs/PROJECT_CHARTER.md) defines approved purpose, scope and governance.
- The [Product Constitution](docs/PRODUCT_CONSTITUTION.md) clarifies product identity and boundaries.
- The [Unified Architecture](docs/UNIFIED_ARCHITECTURE.md) defines system integration rules.
- The [Governance](docs/GOVERNANCE.md) and [Contributing](CONTRIBUTING.md) guides define review and change control.
- Preserve stable IDs, provenance, licensing boundaries and subsystem ownership.
- Never claim completion without inspectable implementation and verification evidence.
- Do not commit credentials, private data or unlicensed third-party material.

## English

EKTA is an evidence-backed, Git-native and local-first engineering knowledge ecosystem. It connects structured knowledge with research, decisions, implementation and verification. The repository is the canonical source; web, local runtime, API, CLI and AI interfaces are governed access surfaces. Its long-term direction is a usable engineering environment for humans and AI—not an unstructured collection of documents and tools.
