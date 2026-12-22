# Cargo, Packages & Build Engineering

## 1. Cargo responsibilities

Cargo is Rust's package manager and build system. It resolves dependencies, builds packages, runs tests and examples, generates docs, creates distributable packages and publishes crates to registries.

## 2. Core files

- `Cargo.toml`: package metadata, targets, dependencies, features and profiles.
- `Cargo.lock`: resolved dependency graph and exact versions.
- `src/lib.rs`: conventional library crate root.
- `src/main.rs`: conventional binary crate root.
- `build.rs`: optional build script.
- `.cargo/config.toml`: project-local Cargo configuration.
- `rust-toolchain.toml`: toolchain selection.
- `vendor/`: optional vendored dependency source.
- `Cargo.toml` workspace root: shared multi-crate project configuration.

## 3. Package and workspace concepts

- Package vs crate vs module: distinct concepts.
- Library and binary targets can coexist in a package.
- Workspaces coordinate multiple packages.
- Path, Git and registry dependencies have different reproducibility properties.
- Features are additive compile-time configuration switches; avoid uncontrolled feature explosion.
- Target-specific dependencies support platform-specific implementations.
- Build scripts should be deterministic, minimal and auditable.

## 4. Essential commands

```bash
rustup show
rustc --version --verbose
cargo new hello
cargo check
cargo build
cargo build --release
cargo run
cargo test
cargo test --all-targets
cargo fmt --check
cargo clippy --all-targets --all-features -- -D warnings
cargo doc --no-deps
cargo tree
cargo metadata --format-version 1
cargo update --dry-run
cargo package --list
cargo publish --dry-run
```

Check exact command flags against the installed Cargo version.

## 5. Reproducible build policy

- Commit Cargo.lock for applications and deployable tools.
- Pin the toolchain for CI and release builds.
- Record target triple, features, profile, environment and linker.
- Prefer offline-capable vendoring for disconnected environments.
- Use `--locked` in CI to prevent lockfile mutation.
- Use `--offline` only when the dependency cache/vendor set is complete.
- Separate dependency update PRs from feature changes.
- Generate SBOM/provenance when release assurance requires it.

## 6. Build profiles and optimization

Debug and release profiles affect optimization, debug information, overflow checks, panic behavior and code generation. Benchmark real workloads. LTO, codegen-units, panic=abort and stripping are trade-offs, not universal performance switches.

## 7. Registries

- crates.io is the public community registry.
- Cargo supports alternative registries and source replacement.
- Git dependencies can track moving refs unless pinned to immutable revisions.
- Internal registries can support enterprise/offline workflows.
- Treat registry metadata and crate source as untrusted input until reviewed.

## 8. Useful official documentation

[Cargo Book](https://doc.rust-lang.org/cargo/), [Cargo configuration](https://doc.rust-lang.org/cargo/reference/config.html), [Cargo manifests](https://doc.rust-lang.org/cargo/reference/manifest.html), [Cargo workspaces](https://doc.rust-lang.org/cargo/reference/workspaces.html).
