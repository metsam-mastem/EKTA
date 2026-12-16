# EKTA Local-First and Offline Independence

**Status:** implementation programme / first executable inventory delivered  
**Principle:** the repository must remain usable when every remote service is unavailable.

## 1. Independence contract

EKTA has three supported operating profiles:

- **OFFLINE:** no DNS, internet, hosted API, cloud model, remote database, remote package registry, or remote source checkout is required for core operations.
- **LOCAL:** local services and local model/tool adapters may be used; network access is denied by default and selectively granted.
- **HYBRID:** local core remains authoritative; remote adapters are optional accelerators and can be disabled without data loss.

OFFLINE and LOCAL must support repository navigation, knowledge search, graph projection, local project records, deterministic planning, validation, draft editing, import/export, backup and recovery. A missing remote adapter must never prevent these operations.

## 2. Definition of "zero external dependency"

The acceptance target is **zero mandatory external service dependencies at runtime** and a reproducible offline installation package. It does not mean that EKTA can run without an operating system, CPU architecture, Python interpreter or legally required third-party components. Those foundations must be declared, versioned and included in a verified offline distribution where redistribution is permitted.

External providers remain optional adapters. Credentials, provider accounts, network endpoints and remote availability must never be required by the core.

## 3. Existing repository baseline

The current repository already contains a Python runtime, Git-native knowledge source, lexical search, graph projection, workspace services, plugin metadata and a deterministic workflow planner. These are to be extended, not duplicated.

Known external build/distribution boundaries found in the repository:
- Python packages declared in `pyproject.toml`;
- Git submodules declared in `.gitmodules`;
- GitHub Actions referenced by CI workflows;
- optional service URLs and integration endpoints in runtime source;
- external model weights, native tools and OS packages that need separate inventory.

A submodule or GitHub Action is not automatically a runtime dependency. Each finding must be classified before remediation.

## 4. First executable increment

The standard-library-only auditor is available through:

```bash
python -m ekta_runtime.cli --root . offline-audit
python -m ekta_runtime.cli --root . offline-audit --output build/offline-readiness.json
python -m ekta_runtime.cli --root . offline-audit --strict
```

The audit is static and deterministic. It reports package declarations, submodules, workflow action references and URL literals under runtime source. It intentionally does not claim that every network path has been found or that the project is already offline-ready.

## 5. Machine-readable dependency policy

The current dependency inventory is stored in `config/offline/dependency-policy.json`. It records required and optional Python dependency groups, build tools, optional Git submodules, CI-only action policy and release gates.

The policy remains deliberately marked `inventory_only_hashes_pending`. It is not a fully hash-locked dependency release: platform-specific transitive locks, wheel hashes, licenses, provenance and native prerequisites are still required. A regression test compares its Python dependency groups with `pyproject.toml` so the inventory cannot silently drift.

## 6. Executable offline wheelhouse

The initial wheelhouse engine is available from the repository root:

```bash
# Connected staging machine: build a fresh wheelhouse
python tools/offline_bundle.py build --profile core --output dist/ekta-wheelhouse

# On the target machine: verify the complete wheel set and hashes
python tools/offline_bundle.py verify --wheelhouse dist/ekta-wheelhouse

# Install only from the verified local wheelhouse (no package index)
python tools/offline_bundle.py install --profile core --wheelhouse dist/ekta-wheelhouse
```

Use `--profile dev` to include development/test dependencies. Build requires a connected staging machine and an empty output directory. Verification rejects missing, modified, duplicated, unsafe, symlinked and unlisted artifacts. Installation uses pip's `--no-index` and the local wheelhouse only.

This is an executable packaging foundation, not a complete offline release. The dependency policy still has pending transitive hashes and license reviews; OS-native tools, GPU drivers, model weights, clean-machine network-disabled installation and restore tests remain separate acceptance gates. A SHA-256 manifest establishes byte integrity against that manifest, not authenticity or redistribution permission.

## 7. Target architecture

1. **Canonical core:** repository-owned code, schemas, knowledge, project state and deterministic services.
2. **Local data plane:** SQLite or existing file-backed stores, rebuildable local indexes, content-addressed artifacts and local backups.
3. **Local intelligence plane:** pluggable inference gateway with CPU-first fallback, optional local model runtimes, local embeddings and lexical retrieval fallback.
4. **Toolchain plane:** version-pinned local executables, reproducible builds, offline package cache and hardware/tool adapters.
5. **Compatibility plane:** provider-neutral contracts and optional adapters for web, Git hosting, cloud storage, SaaS and hosted models.
6. **Governance plane:** capability grants, approval gates, audit ledger, provenance, licensing and supply-chain records.
7. **Recovery plane:** exportable repository snapshot, data backup, verified restore and clean-machine cold-start tests.

## 8. Required engineering controls

- No remote call from core startup, health checks, search, graph, local editing or local validation.
- Network disabled by default for tool execution; explicit per-adapter allowlists.
- Every external adapter has a local fallback or reports BLOCKED without blocking unrelated work.
- Model weights, package wheels and native tools are separately licensed, hashed and version-pinned.
- No secrets or private user datasets in public Git.
- No automatic download or dynamic code execution from plugin manifests.
- Git submodules are pinned, mirrored or replaced with reviewed repository-owned snapshots; no silent dependency drift.
- All indexes are rebuildable from canonical repository data.
- Every migration is additive, versioned, reversible and tested.

## 9. Offline distribution plan

- Generate a platform matrix (Linux, Windows, macOS; x86_64 and ARM64 where supported).
- Build a hash-locked wheelhouse for each supported Python/platform combination.
- Record OS/native prerequisites and licenses in a machine-readable manifest.
- Provide a one-command installer that refuses network access in OFFLINE mode.
- Package optional local model runtimes and model weights as separately selectable, checksummed bundles.
- Provide an exportable USB/portable distribution with repository, wheelhouse, manifests, docs and verification scripts.
- Test on a clean machine with no package cache and networking disabled.

## 10. Acceptance gates

| Gate | Acceptance evidence |
|---|---|
| A0 — inventory | Every dependency classified and owner assigned |
| A1 — core isolation | Core starts and works with network blocked |
| A2 — offline install | Clean install from local artifacts only |
| A3 — knowledge | Search, graph and repository records work offline |
| A4 — intelligence | Local model path and deterministic fallback tested |
| A5 — tools | Local tools resolve by manifest, version, license and hash |
| A6 — recovery | Backup restored on a clean workspace with integrity checks |
| A7 — portability | Supported OS/CPU matrix tested |
| A8 — independence | No mandatory hosted service or account required for core workflows |

A gate is not PASS until a reproducible test and exact revision are recorded.

## 11. Next implementation sequence

1. Complete dependency inventory and classify every finding.
2. Add hash-locked offline packaging and a local artifact mirror.
3. Separate core imports from optional integrations and make startup network-silent.
4. Provide local inference and retrieval interfaces with deterministic fallbacks.
5. Replace mandatory submodule checkout assumptions in CI with verified local snapshots or a self-contained source layout.
6. Add network-denied integration tests and clean-machine recovery drills.
7. Promote OFFLINE profile only after all A0–A8 gates pass.

## 12. Scope and limitations

The first increment adds an auditor and CLI entry point only. It does not vendor packages, download model weights, remove submodules, alter existing data stores, or claim offline acceptance. Those changes require license, compatibility, security and reproducibility evidence.


## Offline Vault Manager

The [Offline Vault Manager](OFFLINE_VAULT_MANAGER.md) provides immutable local artifact storage, provenance, verification and backup/restore. It reuses the wheelhouse, AI Foundry and VIA source-specific validators; it is not a second package manager. License status defaults to REVIEW_REQUIRED and distribution remains LOCAL_ONLY.

## AI model and source acquisition

The model registry, immutable source checkout helper, hardware inventory and transferable model-bundle verification are defined in [EKTA AI Foundry](../AI_FOUNDRY/README.md). The first loopback-only adapters for local Ollama and llama.cpp inference are documented in the [Local Inference Gateway](../AI_FOUNDRY/LOCAL_INFERENCE_GATEWAY.md). These extend the offline distribution plan; they do not claim that model weights or third-party source bundles are already vendored or that a local model runtime is installed.
