# EKTA Execution Orchestration

**Status:** PROPOSED operational protocol  
**Canonical repository:** https://github.com/metsam-mastem/EKTA  
**Registry:** `orchestration/WORKSTREAMS.yml`  
**Date:** 2026-12-09

## Mission

Run EKTA as a repository-centered engineering knowledge program: parallelize independent research, serialize shared-state writes, preserve project identity, and convert findings into versioned, testable, traceable artifacts.

## Operating model

### Roles

| Role | Responsibility | Authority boundary |
|---|---|---|
| Chief Orchestrator | Selects work, resolves dependencies, assigns branches and integrates handoffs | Cannot bypass owner gates |
| Research Agent | Collects sources, extracts claims, drafts research records | Cannot promote claims to VERIFIED |
| Architecture Agent | Produces models, contracts, diagrams and ADR proposals | Cannot change canonical schemas/taxonomy without review |
| Implementation Agent | Writes code and tests in assigned paths | Cannot merge or publish |
| Verification Agent | Runs validators, tests, diff and source checks | Reports observed evidence only |
| Librarian/Curator | Maintains source register, IDs, crosswalks and navigation | One serialized writer for shared registries |
| Reviewer | Independently reviews diff, claims, security and acceptance | Review does not equal owner approval |

## Workstream lanes

1. **Foundation and governance:** canonical policy, ID allocation, evidence, traceability, schemas and validators.
2. **Vendor ecosystems:** NVIDIA, Apple, Intel, Microsoft, Google, AMD, Arm, Qualcomm and hyperscalers.
3. **Semiconductor chain:** EDA, IP, lithography, foundry, packaging, memory, boards and systems.
4. **Compute architecture:** CPU/GPU/NPU/DSP/FPGA/ASIC, memory hierarchy, interconnect and chiplets.
5. **Software platforms:** OS, kernel, firmware, drivers, compiler, runtime, SDK, APIs and developer tools.
6. **AI/HPC/robotics:** model training/inference, distributed systems, simulation, robotics and edge.
7. **Applied lab:** reproducible prototypes, benchmarks, hardware experiments and verification.
8. **Knowledge product:** search, graph, workspaces, documentation, APIs and local-first runtime.

## Parallelization policy

- Parallelize only tasks with disjoint paths and no shared mutable state.
- One coordinator owns `orchestration/WORKSTREAMS.yml`, taxonomy registries, canonical ID allocation and project state snapshots.
- Each worker gets an exact branch, base SHA, allowed paths, acceptance tests and stop conditions.
- Merge work through PR review; do not merge to main automatically.
- If a workstream depends on another unmerged PR, either wait or branch explicitly from that PR head and record the dependency. Never pretend pending work is on main.
- Avoid duplicate research: NVIDIA deep atlas already exists under `encyclopedia/nvidia-engineering/`; GTCSA already exists under `encyclopedia/technology-systems/`. Extend these rather than create competing directories.

## Delivery cadence

**Sprint 0 — establish control plane**
- Canonical artifact policy, workstream registry entries, run template, handoff template, branch/PR rules.

**Sprint 1 — vendor coverage**
- Deep vendor dossiers for Apple, Intel, Microsoft and Google; reconcile NVIDIA dossier with GTCSA; add AMD, Arm, Qualcomm, AWS and Meta.

**Sprint 2 — cross-layer technical maps**
- Chip-to-cloud stack, semiconductor value chain, memory/interconnect/chiplet atlas, OS/compiler/runtime/API matrix.

**Sprint 3 — structured knowledge**
- Source/claim/evidence/traceability records, canonical ID collision checks, typed graph edges, validation tests.

**Sprint 4 — lab and productization**
- Reproducible benchmark harnesses, local-first device experiments, API/search integration, documentation and recovery drills.

## TEIR quality loop

1. Test: run the stated acceptance checks.
2. Evaluate: compare observed results with requirements.
3. Identify deviation: record failures, missing evidence and scope drift.
4. Correct: make the smallest additive correction.
5. Retest: rerun failed and regression checks.
6. Re-evaluate: inspect final diff, evidence and status.

Allowed outcomes: PASS, FAIL, NOT RUN, BLOCKED. Never infer PASS from a successful file write or a green unrelated CI run.

## Stop conditions

Stop and report BLOCKED if: canonical ID collision; missing or incompatible schema; source license unclear for copied content; branch base unexpectedly changed; destructive diff; secret exposure; tests fail; vendor claim cannot be sourced; workstream boundary conflicts; or a requested action would merge/publish/alter account settings without authorization.
