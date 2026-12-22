# Rust Core & Toolchain Atlas

## 1. Language identity

Rust is a compiled, statically typed, multi-paradigm systems programming language designed for performance, reliability and control over resource usage. Its signature model combines ownership, borrowing, lifetimes, traits, generics, algebraic data types and explicit error handling.

Typical domains:
- Systems software, command-line tools and developer infrastructure.
- Embedded firmware and bare-metal applications.
- Network services, proxies and high-throughput backends.
- WebAssembly modules and browser-side compute.
- Databases, storage engines and data processing.
- Graphics, game engines, simulation and scientific computing.
- Security-sensitive components and language tooling.

## 2. Compilation model

Typical pipeline (simplified):
1. Source files and module resolution.
2. Parsing into syntax structures.
3. Name resolution and macro expansion.
4. Type checking, trait resolution and borrow checking.
5. MIR-based analysis and optimization.
6. Code generation through LLVM for common targets (with other backends/target arrangements possible).
7. Linking, packaging and execution.

Do not confuse language guarantees with optimizer behavior or platform guarantees. ABI, linking, panic strategy, allocator, target triple and OS interfaces matter.

## 3. Core toolchain

| Tool | Responsibility |
|---|---|
| rustup | Install and select toolchains and targets |
| rustc | Compiler |
| cargo | Build, dependency and package manager |
| rustfmt / cargo fmt | Formatting |
| Clippy / cargo clippy | Lints and common correctness/style checks |
| rust-analyzer | IDE language server |
| rustdoc / cargo doc | API documentation generation |
| Miri | Interpreter-based checks for certain undefined-behavior classes |
| rust-gdb / rust-lldb | Debugging integration |
| cargo-audit | Advisory database checks |
| cargo-deny | Dependency/license/source policy checks |
| cargo-nextest | Test runner |
| cargo-bloat | Binary-size analysis |
| cargo-llvm-cov | Coverage workflows |
| cargo-fuzz | Fuzzing integration |

Tool availability and behavior vary by target and toolchain version. Keep a tool manifest and pin versions in CI where reproducibility matters.

## 4. Editions and release channels

- Rust editions are migration/idiom boundaries, not separate incompatible languages.
- Stable is the default production channel.
- Beta is a preview channel.
- Nightly exposes unstable features and compiler experiments; it adds compatibility and maintenance risk.
- The language and toolchain evolve continuously; record `rustc --version --verbose`, edition, target triple and date with test evidence.

The current Rust Book research snapshot describes Rust 1.97.0 or later and Rust 2024 edition. Re-check the official release channel before setting project policy.

## 5. Compilation targets

Targets include hosted operating systems, embedded architectures, WebAssembly and custom targets. A target triple identifies architecture, vendor, operating system and ABI environment. Cross-compilation often requires a linker, sysroot, target libraries and platform-specific build tools.

## 6. Runtime and memory

Rust does not impose a universal garbage-collected runtime. Many programs use deterministic ownership and destruction; runtime services depend on the application and libraries. `std` programs have OS/runtime support; `no_std` programs can use `core`, optionally `alloc`, and a target-provided allocator/runtime.

## 7. Engineering constraints

- Compile-time safety does not prove functional correctness.
- `unsafe` code requires invariants and focused review.
- FFI boundaries must define ownership, layout, error and unwind behavior.
- Real-time behavior is not guaranteed by Rust alone.
- Binary size, startup time, allocator behavior and target support must be measured.
- Cross-platform behavior must be tested on actual target environments.

## 8. Official references

See [The Rust Book](https://doc.rust-lang.org/book/), [Reference](https://doc.rust-lang.org/reference/), [rustc Book](https://doc.rust-lang.org/rustc/), [Cargo Book](https://doc.rust-lang.org/cargo/), [Rust Documentation](https://doc.rust-lang.org/).
