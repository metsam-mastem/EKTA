# Rust Security, Safety & Quality Engineering

## 1. Safety model

Rust's safe subset prevents many classes of memory errors through ownership, borrowing, type checking and concurrency traits. This is not a complete security proof. Unsafe Rust, FFI, dependency code, logic flaws, side channels, resource exhaustion and configuration mistakes remain in scope.

## 2. Unsafe policy

Every unsafe block or API should document:
- the safety invariant required by the operation;
- pointer validity, alignment, initialization and lifetime assumptions;
- aliasing and concurrency requirements;
- ownership and destruction responsibilities;
- panic/unwind and FFI behavior;
- tests that exercise valid and invalid boundaries.

Keep unsafe code small, encapsulated and reviewed. Prefer safe wrappers and established crates.

## 3. Dependency and supply-chain controls

- Review crate identity and upstream repository.
- Verify license compatibility and provenance.
- Inspect transitive dependencies and feature activation.
- Run cargo-audit against RustSec advisories.
- Apply cargo-deny policy for licenses, sources, duplicate versions and advisories.
- Pin lockfiles and toolchain in release pipelines.
- Avoid unpinned Git dependencies in reproducible releases.
- Vendor dependencies for controlled offline builds when needed.
- Treat build scripts and procedural macros as executable supply-chain code.

## 4. Test strategy

| Test class | Purpose |
|---|---|
| Unit | Local function/type behavior |
| Integration | Public API and component interaction |
| Doc tests | Documentation examples remain executable |
| Property | Invariants over generated input |
| Fuzz | Unexpected inputs and parser/state robustness |
| Miri | Selected undefined-behavior detection |
| Cross-target | Architecture/OS compatibility |
| Performance | Latency, throughput, memory and binary size |
| Reproducibility | Same inputs/toolchain produce expected artifacts |

## 5. Baseline CI

For ordinary stable crates, a useful baseline is:
```bash
cargo fmt --all -- --check
cargo clippy --all-targets --all-features -- -D warnings
cargo test --all-targets --locked
cargo doc --no-deps
cargo audit
```
Not every command is available by default; install/pin external tools explicitly. Do not enable every feature blindly if features are mutually exclusive or target-specific.

## 6. Performance engineering

Measure:
- throughput, tail latency and allocation count;
- peak resident memory and stack use;
- startup time and binary size;
- cache behavior and contention;
- CPU/GPU utilization;
- energy use on embedded devices.

Use profiling and representative workloads. “Zero-cost abstraction” is a design goal, not a guarantee that every abstraction is free in every program.

## 7. Release assurance record

For each release store: source commit, toolchain, target, dependency lock, build flags, test results, audit output, SBOM/provenance if used, artifact hashes and release notes.

## 8. Official resources

[Rustonomicon](https://doc.rust-lang.org/nomicon/), [RustSec Advisory Database](https://rustsec.org/), [Cargo Book](https://doc.rust-lang.org/cargo/), [Rust Embedded Book](https://doc.rust-lang.org/embedded-book/).
