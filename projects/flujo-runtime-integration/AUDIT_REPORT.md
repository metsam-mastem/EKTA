# FLUJO Source Audit Report

**Assessment date:** 2026-12-23  
**Input:** user-supplied `FLUJO-main.zip`  
**Assessment type:** full archive-member read, integrity and structural inventory, selected source/document inspection.  
**Important:** this is not a claim that every executable code path has been dynamically tested.

## 1. Archive integrity and byte coverage

| Measurement | Result |
|---|---:|
| ZIP entries, including directories | 6,496 |
| Regular files | 5,656 |
| Uncompressed bytes | 209,688,512 |
| Compressed archive bytes | 169,715,670 |
| ZIP CRC test | PASS |
| Full member read and SHA-256 | PASS |
| Unsafe absolute / parent-traversal paths | 0 |
| Duplicate ZIP member names | 0 |
| Symlink entries | 0 |
| Archive SHA-256 | `5dac6c891f910ef047de2bd636539b6c99e45a89e092e0541228f37eef070b0f` |
| Ordered content digest | `8eb2d89546aef1d5e6e434b9e8dfa41548000c5fed2ec768fef7c8f1fa899d40` |

Every regular ZIP member was read and hashed. The content digest combines each member path and its SHA-256 in archive order. This proves byte readability and establishes a reproducible fingerprint; it does not prove that the source code is correct.

## 2. File-type distribution

| Extension | Count |
|---|---:|
| TypeScript | 3,423 |
| TSX | 670 |
| Markdown | 597 |
| MJS | 508 |
| CJS | 105 |
| JSON | 87 |
| PNG | 75 |
| YAML | 27 |
| JavaScript | 16 |
| Other / media / configuration | 148 |

The project is predominantly a TypeScript/Next.js application with substantial Node.js tooling, tests, documentation and desktop packaging.

## 3. Source identity and build constraints

The supplied `package.json` identifies:

- npm package: `flujo-ai`
- version: `3.51.3`
- repository: `https://github.com/mario-andreschak/FLUJO`
- declared Node range: `^22.23.4 || ^24.22.1`
- Next.js dependency: `16.5.3`
- 54 runtime dependencies and 36 development dependencies.

The root scripts include build, typecheck, lint, test, CI, formal checks, security-response checks, route checks, repository hygiene, MCP build/conformance, and multiple acceptance journeys. The presence of scripts is not evidence that they pass.

## 4. Architecture and capability assessment

The README and project-status documents describe these capability groups:

- multi-provider model connections and interactive chat;
- visual and natural-language agent/flow construction;
- flow nodes, branching, loops, subflows, tool routing and model fallback;
- MCP tools, resources, prompts and interactive Apps;
- schedules, triggers, automations and background execution;
- human approval and human-task steps;
- personas, roles and persistent goals (experimental);
- desktop packaging and command-line/runtime launchers;
- evaluation harness and release evidence workflows.

This is a substantial reusable runtime candidate for EKTA's execution and orchestration layers. It should be integrated as a bounded subsystem through adapters rather than copied as EKTA's knowledge core.

## 5. Confirmed limitations and defect/risk register

The following are source-documented limitations, not speculative bug reports:

| ID | Finding | Severity | Evidence / impact | Required treatment |
|---|---|---|---|---|
| FLUJO-R-001 | FLUJO is not a multi-user system | Critical for team/public exposure | `SECURITY.md` and `docs/project-status.md` state one owner per installation; workspace boundaries are not multi-user authorization | Keep single-owner/private deployment only; do not represent workspaces as tenant isolation |
| FLUJO-R-002 | Private encryption passphrase protection is off unless enabled | High | `SECURITY.md` states the public default encryption password is compatibility protection and does not keep credentials private from someone obtaining data files | Require private passphrase profile and verify migration before importing secrets |
| FLUJO-R-003 | MCP container isolation is off unless enabled | Critical for untrusted MCP | `SECURITY.md` says local MCP servers and installers can execute with host filesystem, environment and network privileges | Never install unreviewed MCP code; require isolated profile and explicit host consent |
| FLUJO-R-004 | Network/Public startup must not be exposed without owner login | Critical | Security policy explicitly warns against public exposure without owner login | Bind to loopback; enforce owner policy before any network exposure |
| FLUJO-R-005 | Independent external security review is absent | High | `SECURITY.md` says no independent security review exists and a threat-model review remains missing | Treat security acceptance as BLOCKED until review evidence exists |
| FLUJO-R-006 | Experimental features lack long-run evidence | Medium/High | `docs/project-status.md` marks Personas/Roles/Goals and Meetings/Waves experimental; no long real-model runs are recorded | Exclude from unattended/mission-critical flows until endurance evidence exists |
| FLUJO-R-007 | Release acceptance requires artifact-bound evidence | High | `docs/project-status.md` says source checks/package version alone do not accept a distributed artifact | Record source commit, artifact digest, OS/install path and acceptance suite per release |
| FLUJO-R-008 | Source archive commit identity is not established | Medium | ZIP has no verified Git commit identity in the inspected archive metadata | Do not claim exact source revision; reacquire a tagged or commit-pinned source archive |

### Actual software bugs

No reproducible runtime bug is declared in this report because the supplied archive was not installed, configured with provider credentials, built, or exercised through its full test and acceptance suites. Reporting an unexecuted hypothesis as a confirmed bug would be misleading.

The source does include a large regression-test corpus and explicit historical fixes in `CHANGELOG.md`. These should be converted into a baseline test run after dependency installation. A future bug report must include file/line, reproduction, expected/actual behavior and a failing test.

## 6. Packaging and maintenance observations

- The largest file is an approximately 84 MB walkthrough video. Several other large media assets are bundled.
- The README screenshot caption says the walkthrough images show FLUJO 3.46.2, while the package metadata reports 3.51.3. This is a documentation freshness mismatch, not proof of a runtime defect.
- The ZIP is structurally safe to inspect, but archive safety does not make its scripts or dependencies safe to execute.
- The archive's exact Git revision is not proven. The observed upstream `main` head is recorded separately in `SOURCE_MANIFEST.json`.

## 7. Feasibility for EKTA

**Technical feasibility: HIGH**, with a constrained integration boundary.

Recommended reuse:
1. FLUJO as an optional agent/flow execution runtime.
2. MCP connectivity as a tool adapter surface.
3. Human approval and task-waiting patterns as reference implementations.
4. Model routing/fallback and flow evaluation as execution capabilities.
5. Desktop/CLI launch and packaging as deployment references.

Do not delegate to FLUJO:
- EKTA canonical taxonomy, encyclopedia or evidence provenance;
- EKTA identity and authorization policy;
- canonical long-term memory or registry ownership;
- final approval of high-impact operations;
- claims of multi-tenant isolation.

## 8. Execution environment constraint

The available build container reports Node.js `v22.16.0`, while the supplied FLUJO package requires `^22.23.4 || ^24.22.1`. The available runtime is below the declared engine floor. Therefore dependency installation and FLUJO build/test commands were not attempted in this environment; doing so would not provide a valid acceptance result. A compatible Node runtime is required before Phase 1.

## 9. Verification status

| Verification | Status |
|---|---|
| Archive CRC and full member read | PASS |
| Archive path/duplicate/symlink scan | PASS |
| Source metadata and selected documentation review | PASS |
| npm dependency installation | NOT RUN |
| TypeScript typecheck | NOT RUN |
| ESLint | NOT RUN |
| Next.js build | NOT RUN |
| Jest / Node tests | NOT RUN |
| MCP conformance / process-boundary tests | NOT RUN |
| Desktop package acceptance | NOT RUN |
| Independent security review | NOT RUN |
| EKTA adapter integration test | NOT RUN |

**Conclusion:** suitable for staged integration as an external, private-by-default execution subsystem. Not accepted as a production-safe, multi-user or publicly exposed runtime.


## 10. Upstream release freshness and runtime compatibility (2026-12-23)

The current upstream GitHub release endpoint returned **v3.51.3**, published 2026-12-22. The release tag resolves directly to commit `a6c057dd3beb56169df1c88d88d5576fa9aab1d1`. The current upstream `main` head observed separately is `32d197ca3efb1c0589344ad91146e0363d97e7ac`; neither value proves the uploaded ZIP was generated from that tag.

The upstream `package.json` and lockfile both report `3.51.3` and declare Node `^22.23.4 || ^24.22.1`. The earlier environment observation `v22.16.0` is therefore incompatible. Current official Node releases observed are 22.24.0 and 24.24.0 (both satisfy the declared range), and 26.15.1 (LTS but excluded by the current FLUJO engine range). Node 26.15.1 contains the fix for CVE-2026-143945; Node 22/24 are not affected by that issue. For this FLUJO release, Node 24.24.0 is the preferred runtime and Node 22.24.0 is the secondary lane.

The upstream landing page displayed 3.50.3 while the release and package metadata showed 3.51.3. This is a public documentation freshness mismatch. It is not evidence that the source package is stale.

## 11. Version catalogue and artifact acquisition

- GitHub Releases API snapshot: 53 published releases indexed in `RELEASE_CATALOG.json`.
- `VERSION_COMPATIBILITY.md` records supported runtime lines, OS artifact choices, rollback and exact-version acquisition.
- `scripts/acquire-release.mjs` selects an exact version/platform asset, requires a published SHA-256 digest, streams the download to a temporary file, verifies the digest and atomically renames the verified artifact.
- `tests/acquire-release.test.mjs` adds deterministic version parsing and artifact-selection tests.

**Execution status:** downloader implementation is committed to the feature branch, but its real network download and test suite have **NOT RUN** in this environment. No desktop installer or runtime binary is claimed as downloaded or installed. Historical binaries are intentionally acquired on demand; mirroring all versions/platforms would duplicate many gigabytes and is not required for reproducible compatibility testing.


## 12. Dedicated integration CI evidence

GitHub Actions workflow `.github/workflows/flujo-integration.yml` completed successfully for commit `59d046612d9a3b4899791be4c7771848733adc76`:

- Run: [51198113063](https://github.com/metsam-mastem/EKTA/actions/runs/51198113063)
- Node.js syntax check: PASS
- Release version / platform asset-selection tests: PASS (3 tests)
- Python archive auditor and read-only adapter tests: PASS (12 tests)
- Release catalogue / source manifest JSON consistency: PASS

This verifies the checked-in integration foundation and deterministic selection logic. It does **not** verify an actual binary download, installer execution, FLUJO runtime startup, dependency installation, production API behavior or security acceptance; those remain NOT RUN/BLOCKED.
