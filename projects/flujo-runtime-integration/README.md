# FLUJO Runtime Integration

**Project ID:** `EKTA-PROJ-FLUJO-RUNTIME`  
**Version:** 0.2.0  
**Status:** source audited at archive-structure level; integration implementation is an initial, testable foundation.

## Purpose

Integrate [FLUJO](https://github.com/mario-andreschak/FLUJO) as an external, replaceable AI-agent and workflow runtime in EKTA. EKTA remains the canonical knowledge, evidence, policy and orchestration layer. FLUJO is treated as an execution subsystem, not as a replacement for EKTA's registries or knowledge model.

## Source identity

- Upstream: https://github.com/mario-andreschak/FLUJO
- License declared by the supplied source: MIT (`LICENSE`)
- Package: `flujo-ai`
- Package version in supplied archive: `3.51.3`
- Required Node.js: `^22.23.4 || ^24.22.1`
- Supplied archive SHA-256: `5dac6c891f910ef047de2bd636539b6c99e45a89e092e0541228f37eef070b0f`
- Supplied archive: 5,656 files; 209,688,512 uncompressed bytes
- Archive content digest (ordered path + per-file SHA-256): `8eb2d89546aef1d5e6e434b9e8dfa41548000c5fed2ec768fef7c8f1fa899d40`

The archive's exact upstream Git commit was not embedded in the ZIP metadata and is therefore **not inferred** from the current upstream branch. The current upstream branch head observed during this assessment was `32d197ca3efb1c0589344ad91146e0363d97e7ac`; this is a reference observation, not a proven archive revision.

## Latest upstream release and version management

- Latest published release observed on 2026-12-23: `v3.51.3` (2026-12-22).
- Exact release tag commit: `a6c057dd3beb56169df1c88d88d5576fa9aab1d1`.
- `RELEASE_CATALOG.json` indexes all 53 releases returned by the GitHub Releases API snapshot.
- `VERSION_COMPATIBILITY.md` defines supported Node.js lanes, platform artifacts, rollback and acquisition rules.
- `scripts/acquire-release.mjs` downloads one selected release/platform artifact and verifies the GitHub-published SHA-256 digest before finalizing it; it never runs the installer.
- Preferred runtime: Node.js 24.24.0; secondary compatibility lane: Node.js 22.24.0. Node 26.15.1 is current LTS but excluded by FLUJO's declared engine range.
- The supplied ZIP's package version matches 3.51.3, but its exact Git tag commit is not proven. The archive's original hash remains authoritative for that uploaded file.

## Included implementation

- `tools/audit_archive.py`: standard-library ZIP integrity, path safety, duplicate-entry, symlink, size and SHA-256 auditor.
- `adapter/client.py`: loopback-first, read-only Python client for health, flow listing/detail, active runs, human tasks, approval inbox and flow model scope.
- `ROUTE_COMPATIBILITY.md`: route-to-adapter mapping grounded in the upstream API inventory and handlers.
- `tests/test_audit_archive.py` and `tests/test_client.py`: 12 synthetic tests for archive safety, URL restrictions, read-only requests, query encoding and JSON handling.
- `SOURCE_MANIFEST.json`: source identity, license, archive measurements, latest release pin and provenance limitations.
- `RELEASE_CATALOG.json` and `VERSION_COMPATIBILITY.md`: historical release index and platform/runtime compatibility.
- `scripts/acquire-release.mjs`: exact-version or explicitly confirmed all-release artifact downloader with SHA-256 and size verification; no implicit install or execution.
- `tests/acquire-release.test.mjs`: version parsing and artifact-selection tests.
- `AUDIT_REPORT.md`: source-grounded assessment and explicit verification boundaries.
- `ARCHITECTURE.md`: subsystem boundaries and adapter architecture.
- `SECURITY_ASSESSMENT.md`: documented trust boundaries and deployment constraints.
- `IMPLEMENTATION_PLAN.md`: staged integration and acceptance gates.

## Run the archive auditor

Python 3.10+; no third-party packages required.

```bash
python projects/flujo-runtime-integration/tools/audit_archive.py /path/to/FLUJO-main.zip --json audit.json
python -m unittest discover -s projects/flujo-runtime-integration/tests -v
```

The auditor never extracts files. It reads every ZIP member, verifies CRC, hashes each file and flags unsafe paths, duplicate names, symlinks and oversized entries. A clean archive result is not a software security or runtime acceptance result.

## Integration policy

1. Keep FLUJO source as a separately versioned upstream dependency; do not copy the 84 MB walkthrough video or the 209 MB expanded tree into EKTA's Git history.
2. Preserve upstream license and notices when redistributing source or substantial portions.
3. Use a pinned release/commit and a verified source checksum for every acquired copy.
4. Put all FLUJO calls behind a versioned EKTA adapter. Never let FLUJO become the canonical store for EKTA knowledge, provenance or approval records.
5. Keep network exposure, credentials, MCP host execution and destructive actions disabled until explicit security and acceptance gates pass.
6. No production integration, deployment or release is claimed by this 0.2.0 foundation.

A dedicated GitHub Actions workflow (`.github/workflows/flujo-integration.yml`) now validates the release-acquisition script, JavaScript tests, Python adapter/archive tests and release-manifest consistency on changes to this project.

## Evidence status

| Item | Status |
|---|---|
| ZIP readable and CRC test | PASS |
| Full member inventory and SHA-256 pass | PASS |
| Unsafe archive paths / duplicate entries / symlinks in supplied ZIP | PASS (none found) |
| Package metadata inspected | PASS |
| Previously observed Node.js v22.16.0 satisfies upstream engine requirement | FAIL (below v22.23.4) |
| Current supported Node.js lanes | PASS (22.24.0 and 24.24.0 meet engine range) |
| Latest upstream FLUJO release | PASS (`v3.51.3`, tag commit pinned) |
| Historical release catalogue | PASS (53 releases indexed) |
| Release downloader tests | PASS (3 tests; GitHub Actions run 51198113063) |
| Full dependency installation | NOT RUN |
| Typecheck / lint / build / Jest / E2E | NOT RUN |
| Independent security review | NOT RUN |
| Read-only adapter unit tests (12 synthetic cases) | PASS |
| EKTA-to-FLUJO live API contract test | NOT RUN |
| Production deployment acceptance | BLOCKED |

## Version acquisition

See [version compatibility](VERSION_COMPATIBILITY.md) and [release catalogue](RELEASE_CATALOG.json). Example:

```bash
node projects/flujo-runtime-integration/scripts/acquire-release.mjs --version 3.51.3 --platform linux --arch x64 --format appimage

# Optional: acquire every published Linux x64 AppImage version (requires explicit multi-GB confirmation).
node projects/flujo-runtime-integration/scripts/acquire-release.mjs --all-versions --confirm-multi-gigabyte --platform linux --arch x64 --format appimage
```

The downloader is implemented but has not been executed here. Historical installers are fetched on demand; the repository does not mirror every multi-hundred-megabyte binary.

See [audit report](AUDIT_REPORT.md), [architecture](ARCHITECTURE.md), [security assessment](SECURITY_ASSESSMENT.md) and [implementation plan](IMPLEMENTATION_PLAN.md).
