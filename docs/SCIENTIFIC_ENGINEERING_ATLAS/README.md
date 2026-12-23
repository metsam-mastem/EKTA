# Scientific & Engineering Systems Atlas
**Atlas of Atlases ID:** `EKTA-ATL-000020`  

Document ID: EKTA-SEA-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — coverage architecture; no universal implementation claim  
**Scope:** Cross-disciplinary navigation and integration map for scientific knowledge, engineering practice, laboratories, tools, processing engines, datasets and production systems.
**Scope:** Cross-disciplinary navigation and integration map for scientific knowledge, engineering practice, laboratories, tools, processing engines, datasets and production systems.

## 1. Purpose

This atlas organizes EKTA's scientific and engineering coverage as a navigable, evidence-backed system. It connects disciplines to existing canonical taxonomy, concept records, specialist workstreams, UEIL capabilities, processing-engine declarations, computational engineering, laboratories and verification procedures.

It is not a replacement taxonomy, runtime, engine registry, laboratory platform or canonical knowledge store.

## 2. Existing authorities to reuse

| Concern | Existing authority | Boundary |
|---|---|---|
| Territories, domains, layers, knowledge types | `taxonomy/` | Preserve IDs and orthogonal axes |
| Mathematical and computational foundations | MUA and CESA | CESA extends; does not replace |
| Integrated laboratory architecture | UEIL, `docs/UNIVERSAL_ENGINEERING_LAB/` | Shared local-first lab environment |
| Device and hardware integration | EID / HES / UEIL | No direct device access from knowledge records |
| Processing engine contracts and planner | `schemas/processing-engine.schema.json`, `orchestration/processing-engines.yml` (established in merged PR #99) | Capability declarations and plan-only boundary |
| Graph, vector and knowledge interpretation | Knowledge Intelligence architecture merged in PR #100; vector retrieval remains proposed and is not an implemented runtime capability | Rebuildable projections; Git remains canonical |
| Evidence and verification | Existing evidence/provenance and VES contracts | No claim without traceable evidence |
| Domain-specific atlases | Existing specialist workstreams | Link; do not copy their authoritative content |

## 3. Coverage model

Each discipline is described through independent dimensions:

1. **Scientific foundations:** objects, laws, models, assumptions, units and uncertainty.
2. **Engineering practice:** requirements, architecture, methods, design rules and trade-offs.
3. **Computational methods:** algorithms, numerical methods, solvers and data transformations.
4. **Laboratory systems:** physical, virtual, computational, field and hybrid facilities.
5. **Tools and instruments:** software, libraries, instruments, machines and interfaces.
6. **Processing capabilities:** ingestion, analysis, simulation, optimization, control and verification.
7. **Data and evidence:** datasets, schemas, calibration, provenance, benchmarks and reproducibility.
8. **Production:** digital media, software, electronics, materials, fabrication and industrial output.

A topic may belong to multiple disciplines. Cross-domain links use canonical IDs and typed relations; duplication is not permitted.

## 4. Discipline families

The initial coverage map is in [DISCIPLINE_COVERAGE.md](DISCIPLINE_COVERAGE.md). It spans mathematical sciences, physical sciences, chemistry and materials, life and environmental sciences, electrical/electronic systems, computing and software, communications and space systems, mechanical/manufacturing systems, energy, civil infrastructure, robotics/control, data/AI, media/content production and interdisciplinary engineering.

## 5. Laboratory system model

Laboratory topology, lifecycle, interfaces and safety boundaries are specified in [LABORATORY_ARCHITECTURE.md](LABORATORY_ARCHITECTURE.md). UEIL is the shared integration environment; domain laboratories are governed configurations and workspaces, not duplicate runtimes.

## 6. Tools and processing

[TOOLCHAIN_CROSSWALK.md](TOOLCHAIN_CROSSWALK.md) maps tool families and engine families to existing EKTA authorities. It is a discovery map, not an installed-software inventory or execution authorization.

## 7. Maturity and evidence

Use independent maturity fields:
- `DISCOVERED`: identified, not yet assessed.
- `RESEARCHED`: sources and scope reviewed.
- `SPECIFIED`: requirements and contracts defined.
- `IMPLEMENTED`: exact implementation path and version exist.
- `VALIDATED`: acceptance evidence exists for stated conditions.
- `PARTIAL`: only a bounded subset is implemented.
- `PROPOSED`: design candidate, not operational.
- `BLOCKED`, `NOT_RUN`, `DEPRECATED`: explicit non-success states.

A discipline appearing in this atlas does not mean EKTA contains complete coverage, an operational lab, or installed tools for that discipline.

## 8. Integration rules

- Keep Git-native EKTA records canonical.
- Reuse existing taxonomy, IDs, schemas, registries, graph predicates, evidence and runtime interfaces.
- Do not add a second processing-engine registry or capability authority.
- Do not create a separate scheduler, plugin system, device registry, lab runtime or canonical database.
- Separate description, planning, authorization, execution and verification.
- Default to local-first and read-only; remote dispatch, paid APIs, device I/O, publication and physical actuation require scoped approval.
- Apply domain-specific safety, calibration, licensing, privacy and data-governance controls.
- Preserve uncertainty, conflicting claims, failed experiments and negative results.

## 9. Delivery sequence

See [IMPLEMENTATION_ROADMAP.md](IMPLEMENTATION_ROADMAP.md). Initial delivery is a coverage and integration foundation. Subsequent work should be prioritized by user value, reuse, measurable demand, cost and verifiable acceptance—not by attempting to claim every discipline is complete at once.
