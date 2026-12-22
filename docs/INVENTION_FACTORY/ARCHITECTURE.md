# Invention Factory — System Architecture

**Status:** PROPOSED · **Version:** 0.1.0

## 1. Architecture principles

1. Git-native canonical records; runtime indexes and embeddings are rebuildable projections.
2. Modular monolith first, following EKTA's existing runtime and Studio boundaries.
3. Schema-first contracts; stable EKTA IDs; typed relations; explicit provenance.
4. Offline-first operation with optional remote research/model/build adapters.
5. Human approval for consequential writes, physical actuation, external publishing and promotion.
6. Evidence-gated maturity: discovery is not implementation; implementation is not validation.
7. Product modules share platform services but retain independent requirements, tests and release maturity.

## 2. Logical planes

```text
Users: researcher | inventor | architect | electronics | mechanical | tester | maintainer
                                  |
                 Web / Desktop / Mobile / CLI / API
                                  |
                         Product Workbenches
  Discovery | Portfolio | Hardware Design | Signal Lab | Robotics | Validation
                                  |
                         Shared EKTA Services
  Identity & Taxonomy | Evidence | Provenance | Graph | Search | Decisions
  Requirements | Assets | Experiments | BOM | Test Records | Audit
                                  |
                       Canonical Git Records
  docs/ | data/ | schemas/ | taxonomy/ | references/ | tests/
                                  |
                    Adapter / Execution Boundary
  GitHub | CAD/EDA | simulators | compilers | local models | instruments
                                  |
                        Physical / Digital Systems
```

## 3. Core bounded contexts

- **Discovery:** questions, searches, candidate technologies, source assessments, claims.
- **Evidence:** immutable references, source versions, hashes where available, access date, license and claim support.
- **Portfolio:** product identity, value hypothesis, stakeholders, requirements, maturity, dependencies and risks.
- **Engineering design:** system decomposition, interfaces, typed components, constraints, BOM and design revisions.
- **Experimentation:** hypothesis, protocol, apparatus, calibration, safety review, raw data, analysis and conclusion.
- **Verification:** requirements traceability, test cases, results, deviations, corrective actions and acceptance.
- **Release:** packaging, documentation, compatibility, license notices, support and change history.

## 4. Canonical data boundaries

| Information | Authority |
|---|---|
| Product and research records, schemas, architecture, decisions | EKTA Git repository |
| Canonical concepts and taxonomy | Existing EKTA registries |
| Git history and review | Git provider |
| Search index, graph cache, embeddings | Rebuildable derived data |
| Experiment raw data and artifacts | Versioned evidence/artifact store, linked by digest |
| Runtime job state | Existing runtime's operational storage, not a new canonical database |
| External source material | Source registry; retain upstream ownership and license |

Do not add a parallel database or replace existing repositories. A future index may accelerate retrieval but must be reconstructable from canonical records.

## 5. Product module contract

Each product module exposes, at minimum:

- stable product ID and version;
- scope, non-goals and lifecycle state;
- requirements and acceptance criteria;
- architecture and interface contracts;
- dependencies and source evidence;
- experiment/test plan and result references;
- safety, security and license review;
- known limitations and next decision.

Modules communicate through EKTA IDs and versioned schemas, not hard-coded cross-module file assumptions.

## 6. API surface and implementation status

The existing FastAPI application exposes read-only, schema-validated projections:

- `GET /api/v1/inventions/catalog` — portfolio catalog.
- `GET /api/v1/inventions/sources` — pinned source records, revision and asset-level license metadata.
- `GET /api/v1/inventions/claims` — claims using EKTA's existing claim schema, with source/claim cross-reference checks.
- `GET /inventions` — Persian portfolio explorer.

Git records remain canonical; these endpoints are read-only and do not mutate repository files. Planned, not yet implemented: discovery intake, evidence event/run APIs, experiment writes, design/BOM writes and validation workflows. All future writes require authorization, expected revision, schema validation and audit trail.

## 7. Adapter contracts

Adapters are capability-limited and declare: name, version, supported operations, input/output schema, network requirement, filesystem scope, license, trust level, resource limits and failure behavior.

Potential adapters include:
- Git and repository inspection;
- KiCad/EDA file inspection and ERC/DRC invocation;
- CAD/mesh and simulation tools;
- compiler, unit-test and hardware-in-the-loop runners;
- local model inference and retrieval;
- instrument data import (serial, USB, SCPI or file-based).

An adapter declaration is not evidence that the tool is installed or operational.

## 8. Safety and security

- Treat external repositories, model outputs, CAD files, firmware and datasets as untrusted.
- Never expose secrets to research agents or build logs.
- Use isolated worktrees/sandboxes and explicit file/network permissions.
- No direct hardware actuation from a research agent.
- Require manual review of electrical ratings, power, thermal behavior, mechanical loads, RF exposure, battery chemistry and fail-safe behavior.
- Keep test fixtures and physical outputs behind explicit operator enablement.
- Record tool versions, calibration state, environmental conditions and raw measurements.

## 9. Deployment topology

Phase 1: repository-native documents, schemas and data.  
Phase 2: local EKTA runtime views and read-only portfolio browsing.  
Phase 3: controlled write workflows and local tool adapters.  
Phase 4: optional hybrid remote research/build workers.  
Phase 5: multi-user governance and field-test evidence.

No microservice split is justified until independent scaling, ownership or security boundaries require it.
