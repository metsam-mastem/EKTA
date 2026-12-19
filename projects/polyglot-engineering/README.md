# EKTA Polyglot Engineering

**Domain ID:** polyglot-engineering  
**Version:** 0.1.0  
**Status:** IMPLEMENTATION_CANDIDATE  
**Execution profile:** offline-first; network is restricted to explicit acquisition.

## Objective

Provide a reproducible engineering environment for Rust, Go, R, Python and PHP without forcing every product to depend on all five runtimes. This is an additive EKTA domain. It reuses canonical Git records, the Offline Vault, source-acquisition policy, evidence model and existing repository intelligence tools.

## Architecture

| Component | Responsibility | Implementation |
|---|---|---|
| Language toolchains | Compiler/interpreter and package-manager discovery | rustc/Cargo, Go, R/Rscript, CPython/pip/uv, PHP/Composer |
| Polyglot Probe | Detect toolchains and run fixed hello-world probes | tools/polyglot_probe.py |
| Documentation Catalog | Official language docs, references, package managers, frameworks | catalog/sources.json |
| Repository Catalog | Immutable source revisions for language runtimes and selected libraries | catalog/github-repositories.json |
| Acquisition Engine | Allowlisted HTTPS docs downloads, redirect validation, byte budgets and SHA-256 | tools/polyglot_acquire.py |
| Source Acquisition | Pinned GitHub source snapshots | Existing SOURCE/scripts/source_fetcher.py |
| Artifact Storage | Verified immutable local storage and provenance | Existing tools/offline_vault.py |
| Repository Analysis | Existing inventory and architecture maps | Existing tools/repo_intelligence.py |

## Language responsibilities

- Rust: native core, high-throughput parsing and safety-critical compute.
- Go: bounded worker processes, queueing and service orchestration.
- Python: AI/ML, data ingestion, adapters and automation.
- R: statistical analysis and reproducible research.
- PHP: optional web/product integration and commercial application layer.

PHP is not a required runtime dependency of the core. Rust or Go should be introduced only where measured requirements justify them. Cross-language interfaces should use versioned JSON Lines locally and Protobuf/gRPC only where process or network boundaries are required. PyO3/Maturin is the preferred Rust-to-Python FFI evaluation path when benchmarks justify FFI.

## Vertical Slice 0.1

1. python tools/polyglot_probe.py doctor emits a JSON inventory of all five toolchains.
2. python tools/polyglot_probe.py smoke --language python runs a fixed isolated Python probe.
3. python tools/polyglot_probe.py smoke --language all tests every installed compiler/interpreter and reports missing toolchains as NOT_RUN.
4. python tools/polyglot_acquire.py --output build/polyglot-docs --profile docs --dry-run validates the documentation catalog without network access.
5. An explicit docs acquisition downloads inert documentation snapshots from exact allowlisted HTTPS hosts and records local SHA-256 values.
6. GitHub source snapshots use the existing source_fetcher.py and the immutable catalog/github-repositories.json; the new domain does not implement a second GitHub repository downloader.

## Offline package strategies

| Language | Lock / resolution | Offline package strategy | Official source |
|---|---|---|---|
| Rust | Cargo.lock | cargo fetch; cargo vendor; cargo build --frozen | https://doc.rust-lang.org/cargo/ |
| Go | go.mod, go.sum | go mod download; go mod vendor; GOPROXY=off | https://go.dev/ref/mod |
| Python | uv.lock or hash-pinned requirements | pip download wheelhouse; pip install --no-index --find-links | https://pip.pypa.io/en/stable/cli/pip_download/ |
| R | renv.lock | renv::retrieve; populate cache; renv::restore | https://rstudio.github.io/renv/ |
| PHP | composer.lock | populate Composer cache; install locked dependencies from cache | https://getcomposer.org/doc/articles/caching.md |

## Execution

~~~bash
python tools/polyglot_probe.py doctor
python tools/polyglot_probe.py smoke --language python
python tools/polyglot_acquire.py --output build/polyglot-docs --profile docs --dry-run
python tools/polyglot_acquire.py --output build/polyglot-docs --profile docs --max-total-mb 100
python SOURCE/scripts/source_fetcher.py --registry projects/polyglot-engineering/catalog/github-repositories.json --profile all --max-repos 20 --max-total-mb 2048 --max-repo-mb 500 --output build/polyglot-sources
python -m unittest discover -s tests -v
~~~

After acquisition, verified bytes can be imported into the existing vault using python tools/offline_vault.py import. The vault remains the canonical immutable storage layer.

## Acquisition constraints

Documentation snapshots are inert bytes. Their locally calculated SHA-256 is an integrity fingerprint, not proof of upstream authenticity. GitHub source snapshots are pinned to immutable commit IDs and use EKTA's existing source-fetcher size caps, retry handling, archive hashing and no-extraction workflow. Release binaries require an exact platform, immutable version, upstream SHA-256/signature and reviewed license identifier.

The acquisition engine does not extract, install, import or execute downloaded artifacts. Binary toolchains and dependency closures are platform-specific. Large source trees, model weights and datasets belong in the existing Offline Vault or external artifact storage, not normal Git history. GitHub Actions downloads to a temporary cloud runner and produces an artifact; this is not proof that a local device is offline-ready.

## Status and evidence

| Claim | Status | Evidence |
|---|---|---|
| Repository baseline inspected | VERIFIED | EKTA main tree and governing docs reviewed |
| Existing Offline Vault and source-fetcher reuse identified | VERIFIED | tools/offline_vault.py, SOURCE/scripts/source_fetcher.py and acquisition policies |
| Five-language probe implemented | IMPLEMENTED | tools/polyglot_probe.py |
| Documentation and source catalogs implemented | IMPLEMENTED | catalog/sources.json and catalog/github-repositories.json |
| Documentation acquisition controls implemented | IMPLEMENTED | tools/polyglot_acquire.py |
| Local unit tests | NOT RUN until CI evidence is attached | GitHub Actions workflow |
| Five-language end-to-end execution | NOT RUN until each toolchain is installed | polyglot_probe.py smoke --language all |
| Offline completeness | NOT RUN | Requires per-platform dependency closure and network-disabled acceptance |

## Non-goals for 0.1

- Downloading every package in any ecosystem.
- Copying entire compiler SDKs, frameworks or source repositories into Git.
- Executing third-party build/install scripts during acquisition.
- Starting distributed workers, network listeners or AI model servers.
- Claiming reproducible or fully offline builds before per-platform acceptance tests.
