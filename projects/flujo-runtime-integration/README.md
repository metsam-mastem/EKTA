# FLUJO Runtime Integration

**Project ID:** `EKTA-PROJ-FLUJO-RUNTIME`  
**Version:** 0.1.0  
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

## Included implementation

- `tools/audit_archive.py`: standard-library ZIP integrity, path safety, duplicate-entry, symlink, size and SHA-256 auditor.
- `adapter/client.py`: loopback-first, read-only Python client for health, flow listing/detail, active runs, human tasks, approval inbox and flow model scope.
- `ROUTE_COMPATIBILITY.md`: route-to-adapter mapping grounded in the upstream API inventory and handlers.
- `tests/test_audit_archive.py` and `tests/test_client.py`: 12 synthetic tests for archive safety, URL restrictions, read-only requests, query encoding and JSON handling.
- `SOURCE_MANIFEST.json`: source identity, license, archive measurements and known provenance limitations.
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
6. No production integration, deployment or release is claimed by this 0.1.0 foundation.

## Evidence status

| Item | Status |
|---|---|
| ZIP readable and CRC test | PASS |
| Full member inventory and SHA-256 pass | PASS |
| Unsafe archive paths / duplicate entries / symlinks in supplied ZIP | PASS (none found) |
| Package metadata inspected | PASS |
| Available Node.js v22.16.0 satisfies upstream engine requirement | FAIL (below v22.23.4) |
| Full dependency installation | NOT RUN |
| Typecheck / lint / build / Jest / E2E | NOT RUN |
| Independent security review | NOT RUN |
| Read-only adapter unit tests (12 synthetic cases) | PASS |
| EKTA-to-FLUJO live API contract test | NOT RUN |
| Production deployment acceptance | BLOCKED |

See [audit report](AUDIT_REPORT.md), [architecture](ARCHITECTURE.md), [security assessment](SECURITY_ASSESSMENT.md) and [implementation plan](IMPLEMENTATION_PLAN.md).
