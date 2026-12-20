# Rust Atlas — Source Register

Research snapshot: 2026-12-20. Recheck URLs and versions when updating this atlas.

## Official Rust documentation
- [Rust Documentation index / Bookshelf](https://doc.rust-lang.org/)
- [The Rust Programming Language](https://doc.rust-lang.org/book/)
- [The Rust Reference](https://doc.rust-lang.org/reference/)
- [Standard Library API](https://doc.rust-lang.org/std/)
- [Cargo Book](https://doc.rust-lang.org/cargo/)
- [rustc Book](https://doc.rust-lang.org/rustc/)
- [Rustdoc Book](https://doc.rust-lang.org/rustdoc/)
- [Clippy Book](https://doc.rust-lang.org/clippy/)
- [Rustonomicon](https://doc.rust-lang.org/nomicon/)
- [Unstable Book](https://doc.rust-lang.org/unstable-book/)
- [Edition Guide](https://doc.rust-lang.org/edition-guide/)
- [Rust By Example](https://doc.rust-lang.org/rust-by-example/)
- [Rustlings](https://rustlings.rust-lang.org/)
- [Rust Performance Book](https://nnethercote.github.io/perf-book/)
- [Rust Cookbook](https://rust-lang-nursery.github.io/rust-cookbook/)

## Specialized documentation
- [Embedded Rust Book](https://doc.rust-lang.org/embedded-book/)
- [Embedded Rust resources](https://embedded.rs/)
- [Async Book](https://rust-lang.github.io/async-book/)
- [Rust and WebAssembly](https://rustwasm.github.io/docs/book/)
- [Rust API Guidelines](https://rust-lang.github.io/api-guidelines/)
- [Rust Compiler Development Guide](https://rustc-dev-guide.rust-lang.org/)

## Registries and security
- [crates.io](https://crates.io/)
- [crates.io API and data access policy](https://crates.io/data-access)
- [docs.rs](https://docs.rs/)
- [Lib.rs](https://lib.rs/)
- [Rust Bookshelf](https://bookshelf.rs/)
- [RustSec Advisory Database](https://rustsec.org/)
- [cargo-audit](https://github.com/RustSec/rustsec)
- [cargo-deny](https://github.com/EmbarkStudios/cargo-deny/)

## Research caveats
- The Rust Reference is the primary language reference, but not a formal complete specification.
- The Rust Book is the learning path; the Reference is the detailed language guide; rustc and Cargo have separate references.
- The Async Book notes that it is being rewritten and some sections are incomplete; cross-check current runtime and crate documentation.
- crates.io API asks clients to respect a maximum of one request per second and identify themselves with a User-Agent. Any EKTA crawler must cache, rate-limit and expose a contact identity.
- Registry presence or download counts do not establish quality, security or maintenance.
