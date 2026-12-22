# EKTA Rust Atlas

**ID:** EKTA-ATL-0000XX (registry allocation pending)  
**Status:** DOCUMENTED — research baseline; not a claim of exhaustive crate validation  
**Scope:** Rust language, compiler, toolchain, package ecosystem, standard library, application domains, engineering integration.

## Mission

Build a source-backed, version-aware, offline-capable knowledge and engineering atlas for Rust. Treat Rust as a language + compiler/toolchain + package ecosystem + runtime/application engineering platform, not merely a syntax tutorial.

## Existing EKTA assets — preserve and extend

- `rust/crates/ekta-geometry/`: existing dependency-free CESA geometry crate.
- `.github/workflows/cesa-rust.yml`: existing CI test workflow for that crate.

This atlas is additive. Do not duplicate, rename, or silently replace those assets.

## Atlas map

| Document | Purpose |
|---|---|
| [Core & Toolchain](CORE_AND_TOOLCHAIN.md) | Language model, compiler, editions, toolchain |
| [Syntax Atlas](SYNTAX_ATLAS.md) | Syntax, semantics, types, ownership, macros |
| [Standard Library](STANDARD_LIBRARY.md) | `core`, `alloc`, `std` and API map |
| [Crate Ecosystem](CRATE_ECOSYSTEM.md) | Curated library map by engineering domain |
| [Build & Package System](CARGO_AND_BUILD.md) | Cargo, workspaces, features, reproducibility |
| [Security & Quality](SECURITY_AND_QUALITY.md) | Safety, supply chain, testing, performance |
| [Integration & Roadmap](INTEGRATION_AND_ROADMAP.md) | EKTA integration, use cases, staged plan |
| [Source Register](SOURCES.md) | Primary documentation and registries |

## Coverage model

“Every Rust library” is not a finite static deliverable. crates.io reports a changing package population (the registry showed more than 416,000 crates when researched on 2026-12-20). This atlas therefore defines:
1. A curated, human-reviewed shortlist of important crates.
2. A machine-readable discovery and metadata ingestion process to be implemented.
3. Per-crate provenance, version, license, maintenance, security and compatibility checks.
4. Explicit states: DISCOVERED, REVIEWED, TESTED, APPROVED, DEPRECATED, REJECTED.

A crate appearing in this atlas is a discovery lead, not a security or quality endorsement. Re-check current versions, licenses, MSRV, maintenance, advisories and platform support before adoption.

## Rust at a glance

Rust combines low-level control with compile-time safety mechanisms. Its central engineering properties include ownership and borrowing, algebraic data types, pattern matching, traits and generics, explicit error handling, zero-cost abstractions, concurrency safety, and a mature build/package ecosystem.

Rust does not guarantee that all programs are memory-safe: `unsafe`, foreign code, logic errors, resource exhaustion and dependency vulnerabilities remain engineering concerns.

## Operating principles

- Prefer stable Rust for production unless a documented requirement justifies nightly.
- Pin toolchain and dependencies for reproducible builds; commit `Cargo.lock` for applications and tools.
- Prefer safe abstractions; isolate and document every unsafe boundary.
- Separate `no_std`, embedded, hosted and WASM targets.
- Use adapters around third-party crates; keep EKTA canonical data formats independent of vendor APIs.
- Preserve source URLs, retrieval date, package version and license evidence.
- Distinguish documented, implemented, tested and independently verified capabilities.

## Initial adoption profile for EKTA

1. Keep `ekta-geometry` as the first Rust reference crate.
2. Add a workspace only when a second maintained crate justifies it.
3. Introduce `serde` for explicit data interchange after defining canonical schemas.
4. Evaluate `clap` for CLI utilities, `tracing` for observability, and `proptest` for property tests.
5. Evaluate `tokio` only for workloads that require asynchronous I/O.
6. Evaluate `rusqlite` or `sqlx` against EKTA's actual local database boundary; do not introduce multiple database abstractions prematurely.

## Definition of done for this atlas

- Source-backed core documentation and syntax map.
- Standard-library map and ecosystem taxonomy.
- Curated crate shortlist with adoption caveats.
- Explicit discovery protocol and maturity labels.
- Integration plan with existing EKTA assets.
- CI that tests real Rust code before declaring implementation complete.
