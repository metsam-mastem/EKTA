# Rust Crate Ecosystem Atlas

**Important:** this is a curated discovery map, not an exhaustive catalogue and not a blanket endorsement. Package status, versions, licenses, MSRV, feature defaults, maintenance and advisories must be checked at adoption time.

## 1. Core data and serialization

| Area | Crates to investigate | Role |
|---|---|---|
| Serialization | serde, serde_json, serde_yaml, toml, ron | Typed data formats |
| Compact/binary | postcard, bincode | Compact encoding; verify format/version guarantees |
| Validation | validator, garde | Input validation |
| Dates/time | time, chrono | Date and time handling |
| IDs | uuid, ulid | Identifier generation |

## 2. Errors, logging and observability

- Errors: thiserror, anyhow, eyre, miette.
- Logging: log, env_logger.
- Structured diagnostics: tracing, tracing-subscriber, tracing-opentelemetry.
- Metrics: metrics, prometheus-client, opentelemetry.
- CLI progress: indicatif.

## 3. CLI and terminal applications

- clap: argument parsing and command trees.
- clap_complete: shell completion.
- dialoguer / inquire: interactive prompts.
- ratatui: terminal user interfaces.
- crossterm: terminal control.
- assert_cmd: CLI integration testing.

## 4. Async, concurrency and scheduling

- tokio: broad asynchronous runtime and ecosystem.
- async-std: alternative async runtime.
- smol: small async runtime ecosystem.
- futures: Future and stream utilities.
- rayon: data-parallel iterators.
- crossbeam: concurrency primitives.
- parking_lot: synchronization primitives.
- flume / crossbeam-channel: channels.

Choose one runtime intentionally for each executable. Libraries should avoid forcing a runtime unless required.

## 5. Networking and web

- HTTP clients: reqwest, hyper.
- Web frameworks: axum, actix-web, poem, rocket.
- Protocols: tonic (gRPC), tarpc (RPC), rumqttc (MQTT).
- WebSocket: tokio-tungstenite.
- TLS: rustls.
- URL and headers: url, http.
- Middleware and service abstractions: tower.

Check runtime integration, TLS backend, platform support and license before choosing.

## 6. Databases and storage

- SQLite: rusqlite, sqlx, diesel.
- Async SQL and multi-database: sqlx, sea-orm.
- Embedded key-value/storage: redb, heed; assess sled's maintenance and suitability before selection.
- Graph: petgraph is an in-memory graph data structure, not a complete graph database.
- Search: tantivy.
- Filesystem watching/indexing: notify, walkdir, ignore, globset.
- Git: git2, gix.

Do not select a database by crate popularity alone; benchmark durability, transactions, concurrency, migration, backup, file format and recovery.

## 7. Parsing, language tooling and formats

- nom, winnow: parser combinators.
- pest: grammar-driven parsing.
- chumsky: parser library.
- tree-sitter: incremental parsing and syntax trees.
- syn: Rust syntax parsing for macros/tooling.
- quote and proc-macro2: procedural macro support.
- pulldown-cmark: Markdown parsing.
- scraper: HTML extraction.

## 8. Mathematics, geometry and scientific computing

- nalgebra: linear algebra and geometry.
- glam: compact graphics-oriented math types.
- ndarray: N-dimensional arrays.
- faer: linear algebra.
- geo: geospatial algorithms and types.
- kiddo: spatial indexing / nearest-neighbor workloads.
- petgraph: graph algorithms and structures.
- ordered-float: total-order wrappers for floating-point values.

For EKTA CESA, evaluate glam or nalgebra against the existing dependency-free `ekta-geometry`; do not replace the reference implementation without benchmarks, precision policy and compatibility tests.

## 9. Graphics, games and UI

- wgpu: cross-platform GPU abstraction.
- winit: window and event loop.
- Bevy: game engine and ECS ecosystem.
- egui / eframe: immediate-mode GUI.
- iced: cross-platform GUI.
- Tauri: desktop application shell using web technologies.
- image: image processing and codecs (feature/license caveats apply).
- opencv: computer vision bindings.
- resvg: SVG rendering.
- plotters: plotting.

## 10. WebAssembly and frontend

- wasm-bindgen: JS/WASM interop.
- wasm-pack: packaging workflow.
- wasm-bindgen-futures: async interop.
- leptos, yew, dioxus: Rust UI frameworks; evaluate maturity and deployment needs.
- wasmparser / wasm-encoder: WebAssembly tooling.

## 11. Embedded and hardware

- embedded-hal: hardware abstraction traits.
- embassy: async embedded ecosystem.
- probe-rs: debug and flashing tools.
- defmt: embedded logging.
- heapless: statically allocated collections.
- cortex-m and cortex-m-rt: Cortex-M support.
- esp-hal: ESP microcontroller support.
- rp2040-hal: RP2040 ecosystem.
- embedded-graphics: embedded graphics primitives.
- postcard: compact embedded serialization.

Verify exact chip, PAC/HAL support, interrupt model, linker, memory layout and license.

## 12. Security and cryptography

- rustls: TLS implementation.
- ring: cryptographic primitives.
- RustCrypto family: algorithm-specific crates.
- argon2: password hashing.
- secrecy / zeroize: secret handling and zeroization support.
- ed25519-dalek: Ed25519 signatures.
- chacha20poly1305: authenticated encryption.
- subtle: constant-time primitives.

Cryptography is high-risk: prefer established, audited designs and protocol libraries; do not invent protocols or assume a crate is audited merely because it is written in Rust.

## 13. Compression and archives

- flate2, zstd, lz4_flex: compression.
- zip, tar: archive formats.
- walkdir, ignore: filesystem traversal.
- memmap2: memory-mapped files (unsafe/platform caveats).

## 14. AI, ML and inference

- candle: tensor and ML/inference ecosystem.
- burn: deep learning framework.
- tract: inference for selected model formats.
- ort: ONNX Runtime bindings.
- ndarray: numerical arrays.
- tokenizers: text tokenization.

Assess model/operator coverage, CPU/GPU backends, quantization, binary size, license, model licensing and offline operation separately.

## 15. Testing, quality and performance

- Unit/integration: built-in test harness, assert_cmd.
- Property testing: proptest, quickcheck.
- Snapshot testing: insta.
- Benchmarks: criterion.
- Fuzzing: cargo-fuzz and libFuzzer.
- Coverage: cargo-llvm-cov.
- Test execution: cargo-nextest.
- Static/dependency checks: Clippy, cargo-audit, cargo-deny.
- Performance: flamegraph, samply, cargo-bloat.

## 16. Crate discovery record

Every candidate crate should receive a structured record:
- crate name, canonical crates.io URL and upstream repository;
- current version, release date, MSRV and Rust edition if declared;
- license expression and license files;
- maintainers, recent activity and release cadence;
- reverse dependencies and download trend (context only, not quality proof);
- dependencies, features and default features;
- target/platform support;
- security advisories and audit status;
- API stability, docs and examples;
- benchmark/test evidence;
- EKTA decision, owner, review date and rationale.

## 17. Discovery sources

[crates.io](https://crates.io/), [crates.io Data Access/API](https://crates.io/data-access), [docs.rs](https://docs.rs/), [Lib.rs](https://lib.rs/), [Rust Cookbook](https://rust-lang-nursery.github.io/rust-cookbook/), [Rust Bookshelf](https://bookshelf.rs/).
