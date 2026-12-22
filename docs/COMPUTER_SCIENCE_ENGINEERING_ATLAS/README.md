# EKTA Computer Science & Software Engineering Atlas

**Version:** 0.1.0  
**Status:** RESEARCH BASELINE — repository mapping and implementation audit pending  
**Scope:** Computer science foundations, software engineering, platform engineering, developer ecosystems and practical capability extraction.

## Purpose

This atlas connects formal computer-science knowledge to concrete engineering capabilities in EKTA. It is not a second taxonomy, software catalog, execution runtime, graph store or tool registry. Canonical concepts remain in `encyclopedia/`; taxonomy identifiers remain in `taxonomy/`; software identities remain in `data/software-catalog.json`; source acquisition remains under `SOURCE/`; execution ownership remains with existing runtime and subsystem owners.

## Knowledge model

The baseline uses the 17 knowledge areas of ACM/IEEE-CS/AAAI CS2023:

| ID | Knowledge area | Main engineering outputs |
|---|---|---|
| AL | Algorithmic Foundations | Data structures, algorithms, complexity models, algorithm selection |
| AR | Architecture and Organization | Logic, processor architecture, memory hierarchy, accelerators |
| AI | Artificial Intelligence | Search, reasoning, ML, neural models, evaluation |
| DM | Data Management | Data models, query systems, storage, transactions, governance |
| FPL | Foundations of Programming Languages | Syntax, semantics, type systems, paradigms, compilation |
| GIT | Graphics and Interactive Techniques | Rendering, geometry, animation, visualization, interaction |
| HCI | Human-Computer Interaction | User research, interaction design, accessibility, usability evaluation |
| MSF | Mathematical and Statistical Foundations | Discrete math, probability, statistics, linear algebra, optimization |
| NC | Networking and Communication | Protocols, routing, transport, distributed communication |
| OS | Operating Systems | Processes, threads, memory, filesystems, drivers, isolation |
| PDC | Parallel and Distributed Computing | Concurrency, parallelism, distributed coordination, consistency |
| SEC | Security | Threat modeling, cryptography, identity, secure design, assurance |
| SEP | Society, Ethics, and the Profession | Privacy, safety, accessibility, law, professional practice |
| SDF | Software Development Fundamentals | Programming fluency, debugging, version control, basic testing |
| SE | Software Engineering | Requirements, architecture, construction, verification, evolution |
| SPD | Specialized Platform Development | Web, mobile, embedded, cloud, game and domain platforms |
| SF | Systems Fundamentals | Digital logic, data representation, computer systems foundations |

CS2023 is a knowledge framework, not a complete industrial technology inventory. EKTA extends it with production disciplines such as DevOps, SRE, platform engineering, API engineering, observability, supply-chain security, developer experience, release engineering and commercial product validation. These are mapped as applied specializations, not falsely attributed as extra CS2023 knowledge areas.

## Capability transformation model

Every knowledge item must pass through this traceable chain:

`Knowledge → Requirement → Capability → Interface → Implementation → Test → Evidence → Operational profile`

A capability is not considered implemented merely because a tool, library or concept is listed. Each capability record must identify:
- stable capability ID and canonical knowledge references;
- user/problem and measurable outcome;
- inputs, outputs, interfaces and data contracts;
- owner subsystem and dependencies;
- implementation paths and supported platforms;
- operational mode (offline, local, hybrid, hosted);
- permissions, trust boundary and side effects;
- tests, acceptance thresholds and evidence links;
- maturity and deployment limitations;
- cost, maintenance burden and commercial relevance where applicable.

## EKTA ownership crosswalk

| Concern | Existing canonical location | Integration rule |
|---|---|---|
| Concepts and definitions | `encyclopedia/` | Add or extend stable-ID records; do not duplicate |
| Classification | `taxonomy/` | Reuse existing territory/domain/layer/type/relation IDs |
| External software | `data/software-catalog.json`, ESIA | Catalog entries are not installation or test evidence |
| External sources and payloads | `SOURCE/`, `references/`, `research/` | Preserve upstream identity, version, license and hashes |
| Execution capabilities | `execution-lab/execution-capabilities.json` | Extend existing capability contract after schema review |
| Runtime services | `runtime/ekta_runtime/` | Keep runtime APIs and domain services under existing owners |
| Tool and plugin metadata | `orchestration/plugins.yml` | Deny by default; metadata does not grant execution |
| Agent definitions | `orchestration/agents.yml` | Agent registration does not imply autonomous operation |
| Tests and CI | `tests/`, `.github/workflows/` | Exact-head evidence required for every implementation claim |
| Decisions | `decision-lab/` | Record consequential architecture and dependency choices |

## Operating profiles

- **Offline:** all required code, dependencies, models/data and documentation are locally available; a network-disabled clean test is required.
- **Local-connected:** local execution with optional network access for updates or remote services.
- **Hybrid:** explicit local/remote task placement, data movement, authentication and failure behavior.
- **Hosted:** remote execution with identity, tenant isolation, data residency, availability and cost controls.

Do not label a subsystem offline-capable solely because its source code is present in Git.

## Completion criteria

The atlas reaches implementation-ready status only when:
1. all 17 CS2023 areas are mapped to existing canonical concepts and repository owners;
2. coverage gaps and unmapped areas are machine-readable;
3. capability candidates are prioritized by user value, reuse, cost and feasibility;
4. every selected capability has a testable interface and acceptance contract;
5. the execution catalog references real code and tests;
6. duplicate or conflicting ownership is resolved through explicit decisions;
7. repository-wide validators and exact-head CI pass.

## CS2023 taxonomy crosswalk

- [CS2023 to EKTA taxonomy crosswalk](CS2023_EKTA_CROSSWALK.md) — نگاشت اولیه ۱۷ حوزه به شناسه‌های موجود قلمرو، دامنه و لایه.
- [Machine-readable crosswalk](cs2023-ekta-crosswalk.json) — داده ساخت‌یافته برای اعتبارسنجی و تولید گزارش پوشش.

## Related atlases

- [Software Intelligence Atlas](../SOFTWARE_INTELLIGENCE_ATLAS/README.md)
- [AI Systems Engineering Atlas](../AI_SYSTEMS_ENGINEERING_ATLAS/README.md)
- [Knowledge Intelligence / RAG](../KNOWLEDGE_INTELLIGENCE/README.md)
- [Unified Architecture](../UNIFIED_ARCHITECTURE.md)
- [Execution capability catalog](../../execution-lab/execution-capabilities.json)
- [Canonical taxonomy](../../taxonomy/MASTER_TAXONOMY.md)

## Primary standards and references

- ACM/IEEE-CS/AAAI, [CS2023 Knowledge Areas](https://csed.acm.org/knowledge-areas/).
- IEEE Computer Society, [SWEBOK Guide](https://www.computer.org/education/bodies-of-knowledge/software-engineering).
- NIST, [Secure Software Development Framework SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final).
- NIST, [Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework).
- OWASP, [Software Assurance Maturity Model](https://owaspsamm.org/).
- OpenSSF, [Scorecard](https://scorecard.dev/) and [Best Practices Badge](https://bestpractices.coreinfrastructure.org/).
- SLSA, [Supply-chain Levels for Software Artifacts](https://slsa.dev/).
- CNCF, [Cloud Native Landscape](https://landscape.cncf.io/).
- SEBoK, [Systems Engineering Body of Knowledge](https://sebokwiki.org/wiki/SEBoK_Introduction).

Reference links are discovery entry points; each project/version/license must be verified at the upstream source before adoption.
