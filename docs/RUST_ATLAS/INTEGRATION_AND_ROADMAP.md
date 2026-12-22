# Rust Atlas — EKTA Integration & Roadmap

## 1. Integration position

Rust is an implementation technology and engineering domain in EKTA. It must not become a parallel source of truth for taxonomy, canonical memory, software catalogues or system architecture.

Reuse:
- EKTA Atlas of Atlases and existing taxonomy.
- Existing software intelligence records and source provenance conventions.
- CESA geometry domain and `ekta-geometry`.
- Existing GitHub Actions governance and change ledger.
- Existing schemas and canonical data contracts where applicable.

## 2. Recommended architecture

```text
Rust Atlas (knowledge)
  ├── Language / syntax / semantics
  ├── Compiler / toolchain / Cargo
  ├── Standard library map
  ├── Crate catalogue + evidence
  └── Patterns / recipes / decision records
          |
          v
Rust Discovery & Assessment (future tooling)
  ├── crates.io metadata adapter
  ├── docs.rs / upstream source adapter
  ├── License and advisory checks
  ├── Version/MSRV/target analysis
  └── Reproducible evaluation harness
          |
          v
EKTA Engineering Workbench
  ├── Local crate cache / vendor store
  ├── Build & test runner
  ├── Source and dependency graph
  ├── Benchmark / audit evidence
  └── Adapter interfaces to EKTA subsystems
```

## 3. EKTA-specific use cases

| Workstream | Rust role | Candidate direction |
|---|---|---|
| CESA | Geometry and numerical primitives | Extend `ekta-geometry` with tested modules |
| Knowledge ingestion | Fast parsers, indexing and validation | serde, tantivy, tree-sitter |
| Local services | Small, reliable background services | axum or a minimal std service |
| CLI/workbench | Portable command-line utilities | clap, ratatui |
| Storage | Embedded local persistence | SQLite/redb evaluation |
| Graph | Typed graph algorithms | petgraph |
| Media | Image/audio/codec adapters | image and domain-specific crates |
| AI | Local inference adapters | candle/burn/tract/ort evaluation |
| Embedded | Firmware and device tools | embedded-hal, embassy, probe-rs |
| WASM | Portable browser compute | wasm-bindgen, wgpu |

These are candidate routes, not implementation claims.

## 4. Phased roadmap

### R0 — Foundation (documented)
- Record current crate and CI assets.
- Publish core, syntax, standard library, Cargo and ecosystem maps.
- Establish evidence and maturity vocabulary.

### R1 — Reproducible Rust workspace
- Decide whether multiple crates justify a workspace.
- Add toolchain pin and lockfile policy.
- Add formatting, Clippy, tests and docs CI.
- Run the existing geometry test workflow and retain evidence.

### R2 — Crate intelligence
- Define a JSON Schema for crate records.
- Build a crates.io metadata importer with rate limits and caching.
- Add source/license/advisory checks.
- Track crate versions and review expiry.

### R3 — Engineering workbench
- Add isolated build/test profiles.
- Add offline vendoring and target profiles.
- Produce machine-readable test, benchmark and audit reports.
- Add local searchable crate documentation.

### R4 — Domain integrations
- CESA geometry, graph, file processing, local database, embedded and WASM pilots.
- Compare alternatives with benchmarks and architecture decision records.
- Promote only verified modules to reusable EKTA foundations.

## 5. Acceptance criteria

- Existing `ekta-geometry` remains intact and its tests pass.
- No duplicated atlas registry or taxonomy is introduced.
- Every crate candidate has source, version, license and review metadata.
- No crate is marked APPROVED without policy checks and a documented use case.
- Offline behavior is tested, not assumed.
- Runtime, benchmark and security claims have attached evidence.

## 6. Current status

| Item | Status |
|---|---|
| Rust atlas documentation baseline | DOCUMENTED |
| Existing geometry crate | PRESENT; test execution not verified by this documentation change |
| Existing geometry CI workflow | PRESENT |
| Full crate registry crawler | NOT IMPLEMENTED |
| Crate schema / automated assessment | NOT IMPLEMENTED |
| Workspace-wide CI | NOT VERIFIED |
| Offline crate mirror | NOT IMPLEMENTED |
| Rust workbench integration | PROPOSED |

## 7. First practical pilot

Use `rust/crates/ekta-geometry` as the first reference package. Next add finite-value and overflow policies, explicit coordinate/frame/unit types, matrix convention tests, degeneracy handling, property tests and benchmarks. Keep the dependency-free implementation as a baseline while comparing external geometry libraries.
