# Polyglot Engineering Architecture

## Architecture decision: additive domain with native toolchains

EKTA adopts a modular, additive domain under projects/polyglot-engineering/. It does not replace the Python runtime, existing orchestration, Offline Vault, repository intelligence, source acquisition or knowledge registries.

## Runtime topology

~~~text
EKTA Interfaces (existing)
        |
        v
Polyglot Project Descriptor + CLI
        |
        +--> Toolchain Probe (Rust / Go / R / Python / PHP)
        |
        +--> Acquisition Policy + Source Catalog
        |        |
        |        +--> allowlisted HTTPS, explicit invocation only
        |        +--> size limits, redirect checks, SHA-256
        |        +--> inert staging; no extraction or execution
        |
        +--> Vault Import Adapter (hash/size verification; no archive extraction)
        |
        +--> Existing Offline Vault (immutable storage)
        |
        +--> Existing EKTA evidence / validation contracts
~~~

## Language responsibilities

- Rust: native core, high-throughput parsing, deterministic file and compute operations.
- Go: bounded worker processes, queueing and service orchestration.
- Python: AI/ML, data ingestion, adapters and automation.
- R: statistical analysis and reproducible research.
- PHP: optional web/product integration and commercial application layer.

## Cross-language interface

Prefer process boundaries with JSON Lines for local MVP tools. Adopt Protobuf/gRPC only where a stable multi-process or remote contract is needed. Avoid FFI until benchmarks demonstrate that process/serialization overhead is material. If Python-native acceleration is justified, PyO3/Maturin is the preferred Rust-to-Python evaluation path.

## Trust boundaries

1. Catalog metadata is untrusted until schema and allowlist validation.
2. Redirects must remain HTTPS and on an exact allowlisted host.
3. Documentation bytes are data, never executable input.
4. Release artifacts require immutable revisions, upstream SHA-256 and license review.
5. Archives are not extracted by the acquisition engine.
6. Secrets are not accepted as CLI arguments, embedded in URLs, or written to logs.
7. CI receives contents: read; no Git write permission is needed.

## Offline acceptance criteria

A profile is VALIDATED_OFFLINE only when toolchain binaries and exact versions are recorded; dependency locks are immutable; all required target-specific dependencies are cached or vendored; license and redistribution review is complete; SHA-256 and provenance records exist; build and tests pass with network access disabled; and target OS, architecture and hardware profile are recorded.

## Known constraints

GitHub-hosted Actions runners are connected cloud machines. They can acquire and package files, but they do not prove that the local EKTA device can execute them offline. The downloaded artifact must be transferred to the target device and tested with network access disabled.


## Offline Vault integration

The Polyglot Vault Import Adapter reads the two acquisition manifests, rejects unsafe relative paths and symlinks, verifies each payload's exact byte count and SHA-256, then calls the existing EKTA Offline Vault import API. It does not initialize, overwrite, extract or execute anything in the vault. The GitHub Actions acquisition path initializes a fresh temporary vault, imports the acquired records, verifies the complete vault and exports a portable vault backup. Vault records remain LOCAL_ONLY and REVIEW_REQUIRED until a separate license review is completed.
