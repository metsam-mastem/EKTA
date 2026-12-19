# Implementation and Validation Status

**Document ID:** EKTA-JRP-STATUS-0002  
**Version:** 0.2.0  
**Status:** IMPLEMENTATION CONSOLIDATED; AGGREGATE HASH BUDGET IMPLEMENTED; LATEST CI NOT VERIFIED  
**Updated:** 2026-12-19

## Consolidation scope

The integration branch is based on the current EKTA `main` and selectively consolidates the prior RealityProbe workstreams. It does not merge unrelated commits from either historical feature branch.

Included:
- subsystem specification, requirements, architecture, verification and security contracts;
- canonical EKTA traceability integration contract;
- run-scoped assessment request, observation and report schemas;
- bounded read-only Python CLI and CLI tests;
- local stdio MCP adapter and MCP contract tests;
- ChatGPT skill source, plugin manifest, examples and acceptance checklist;
- repository navigation and project registry entries;
- optional MCP dependency group and focused CI validation steps.

## Branch provenance

- Consolidation branch: `feat/jaryan-realityprobe-v0.2.0`
- Base: current `main` at branch creation.
- Historical source branches: `feat/jaryan-realityprobe-v0.1.0` and `feat/jaryan-realityprobe-chatgpt-v0.1.1`.
- Only RealityProbe-scoped files and explicit navigation/build/CI integration changes were transferred.
- Neither historical branch was merged wholesale.
- No changes were made to `main`; no PR was opened or merged.

## Validation matrix

| Item | Status | Evidence / limitation |
|---|---|---|
| Base branch selection | PASS | New branch created from current `main` |
| CLI source | IMPLEMENTED | `tools/realityprobe/cli.py`; aggregate hash budget set to 128 MiB per assessment |
| CLI unit tests | NOT VERIFIED (latest revision) | Four aggregate-hash budget tests added, including inventory-level aggregate enforcement; latest CI run pending |
| MCP stdio adapter | IMPLEMENTED | `tools/realityprobe/mcp_server.py` |
| MCP contract tests | PASS (initial CI revision) | Focused workflow step 12 succeeded before the two symlink-parent regression tests were added |
| JSON Schema contracts | PASS (initial CI revision) | Focused workflow step 10 succeeded on the initial consolidated revision |
| ChatGPT skill source | IMPORTED / REVIEW PENDING | Static skill and manifest files transferred; live session acceptance NOT RUN |
| Optional dependency | CONFIGURED / POLICY FIX COMMITTED | Added `realityprobe-mcp` to `pyproject.toml` and `config/offline/dependency-policy.json` after CI exposed a policy mismatch |
| Focused CI steps | PASS | Exact latest-commit workflow run `50445173366`; steps 9–12 succeeded |
| Termux device validation | NOT RUN | No command executed on user's Android device |
| Security review | NOT RUN | Threat model is documentation, not independent review |
| Canonical evidence promotion | NOT IMPLEMENTED | Explicitly outside MVP; canonical EKTA schemas remain authoritative |
| PR / merge / release | NOT AUTHORIZED / NOT DONE | Owner approval required |

## CI findings and corrective action

Workflow run `50444926725` completed the focused RealityProbe steps successfully: MCP adapter import, four schema meta-validation checks, CLI unit tests and MCP contract tests. The full repository unittest step then ran 679 tests and failed one existing offline-readiness assertion because the new optional `realityprobe-mcp` dependency group had not yet been added to `config/offline/dependency-policy.json`. The policy inventory was corrected in commit `fc5b7a9207b12a2b1ced6707df8692bbf02e1bb5`. Two additional MCP symlink-parent regression tests were added afterward. A separate workflow run `50445029045` was observed pending for an earlier revision, before the dependency-policy correction. A new push-triggered workflow run for exact branch head `81a6169aafe1b5dc4b0bc617480357c7e6c29887` completed successfully as run `50445173366` (run number 6701). Its sole job `docs-and-runtime` completed with conclusion `success`. RealityProbe steps 9–12 all succeeded; repository unit/runtime tests (step 41) and pytest integration/adapter tests (step 42) also succeeded. The earlier failure is therefore corrected and retested on exact commit `81a6169`. The cancelled run `50445077033` for `fc5b7a9` is historical and does not supersede this successful run. Subsequent commits changed the report schema and its MCP contract test (`1644aa3`, `903585b`) and added aggregate hash-budget enforcement and tests (`1ec122b`, `3d6a11e`). Workflow run `50449042398` (run 6818) was created for commit `36b523b` and was pending at the time of this update. The run has not yet produced a verifiable job result; therefore the successful baseline CI does not cover the report-contract or aggregate-budget changes.

## Static review findings

A post-CI source review identified a contract gap: `mcp_server.assess_claim_file()` adds a top-level `adapter` object to the CLI report, while the report schema had `additionalProperties: false` and did not declare `adapter`. This mismatch has been corrected in commit `1644aa3` by adding a strict adapter object schema. Commit `903585b` adds an instance-level MCP report validation test using the report and observation schemas. These corrections are committed but NOT VERIFIED by CI because no workflow run was returned for `903585b`. Keep report-schema conformance at NOT VERIFIED until that test passes.

The path guard rejects symlink components before resolving both explicit paths, and the MCP regression tests cover symlinked claim files, claim parents, and target parents. A residual time-of-check/time-of-use race remains possible if an attacker can mutate path components concurrently; the current implementation is a bounded local helper, not a hardened filesystem sandbox. This limitation must remain explicit until descriptor-relative operations or equivalent race-resistant handling are implemented and tested. The filesystem inventory enforces a 5,000-entry cap, a 32 MiB per-file hash cap, and a 128 MiB aggregate hash budget per assessment. Commit `1ec122b` adds bounded streaming hashing and reports skipped digests with `SKIPPED_TOTAL_BUDGET`; commit `3d6a11e` adds tests for exact-fit, over-budget and zero-budget cases; commit `36b523b` adds an inventory-level test proving the aggregate cap applies across multiple files. The new implementation bounds hashed bytes, but a full filesystem adversarial review and CI execution are still pending. The sentinel read may consume one additional byte for truncation detection, but that byte is not hashed and does not increase the aggregate hashed-byte counter.

## Release gates

Do not mark RealityProbe production-ready until:
1. exact-commit CI passes (PASS on `81a6169`; all later commits require validation);
2. CLI, MCP and schema tests pass on a clean checkout;
3. path confinement, symlink, large-file and Git repository edge cases are covered;
4. MCP transport is confirmed local stdio only in the intended host;
5. dependency and supply-chain review is completed;
6. independent security review is recorded;
7. Termux compatibility is tested on the actual target device;
8. ChatGPT skill behavior is accepted in a real user session;
9. any evidence promotion is implemented through canonical EKTA schemas and identifier governance.

## Next increments

1. Inspect exact CI run and repair only evidenced failures.
2. Add adversarial path and Git fixture tests.
3. Add a report-schema contract test using the canonical observation schema.
4. Add deterministic fixture mode and machine-readable exit-code contract.
5. Define an explicit MCP client configuration for supported local hosts.
6. Implement a separate, review-gated EKTA evidence-promotion adapter.
7. Perform device-level Termux validation and security review.
