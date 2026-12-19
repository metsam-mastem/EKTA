# Polyglot Validation Plan

## Test layers

| Layer | Command / evidence | Acceptance |
|---|---|---|
| Catalog integrity | Validate five language toolchains, exact host allowlist, unique IDs and pinned repository commits | PASS only with machine-readable validation output |
| Acquisition policy | Unit tests for HTTPS-only URLs, exact host allowlist, redirect validation, byte caps, atomic staging and SHA-256 mismatch | All tests pass |
| Probe behavior | Fixed Python/Go/Rust/R/PHP smoke programs | PASS per available runtime; missing runtimes remain NOT_RUN |
| Source acquisition | Existing SOURCE/scripts/source_fetcher.py tests and pinned-revision dry run | All tests pass; no extraction or execution |
| Offline dependency closure | Native package-manager lock + cache/vendor checks | PASS only on a clean network-disabled environment |
| Device acceptance | Repeat tests on target OS/architecture | Separate evidence per platform |

## TEIR record

1. Test: initial CI exposed an escaping defect in the Python smoke source.
2. Evaluate: the smoke probe failed because the generated source contained literal backslash-n text.
3. Identify deviation: source serialization added excess escaping; a later acquisition run also exposed an invalid JSON manifest suffix.
4. Correct: fixed the smoke source, preserved dynamic-library paths, corrected manifest newline serialization, added a JSON parsing regression test, and pinned R setup in CI.
5. Retest: PASS on Actions Run #50551351409: 9 Polyglot tests, 8 existing source-fetcher tests, and five language smoke probes.
6. Re-evaluate: 29/29 documentation snapshots and 17/20 source archives acquired; all 46 downloaded payloads passed SHA-256 verification. Three oversized repositories were skipped; offline acceptance remains NOT RUN.

## Offline acceptance matrix

The following are distinct targets and must not be inferred from a successful cloud CI run:

- Linux x86_64
- Linux ARM64
- Windows x86_64
- macOS ARM64
- Android/Termux ARM64

For each target, record toolchain versions, package lockfiles, cached/vendor artifact inventory, SHA-256, license review, disk footprint, build/test results with networking disabled and restore/recovery evidence.

## Current limitations

- GitHub Actions provisions all five toolchains for smoke testing; this validates the cloud Linux runner only, not the user's target device.
- Documentation acquisition and source snapshot acquisition are separate manual workflow inputs.
- Source archives are GitHub Actions artifacts, not permanent Git history.
- Package-manager dependency bundles require project-specific lockfiles and target platform selection.
- A download or archive hash does not establish license permission to redistribute.

## CI evidence capture update

The CI workflow now runs smoke probes for every toolchain available on the runner. Missing toolchains are reported as NOT_RUN; a detected runtime must pass and no runtime may report FAIL. The toolchain inventory is printed to the run log and retained as an Actions artifact. Documentation and source archive acquisition remain opt-in workflow inputs.

## One-time acquisition execution

The feature branch requests one GitHub Actions acquisition run for the curated official documentation profile and the 20 immutable source snapshots. The workflow commit-message markers make this a one-shot operation; ordinary future validation pushes do not repeat bulk acquisition. Limits: 100 MiB documentation, 2 GiB total source archives, 500 MiB per repository, sequential download, 30-day artifact retention.

CI trigger sequencing note: this documentation-only follow-up is separate from the one-shot acquisition request recorded in the preceding commit. The acquisition predicates match only the explicit marker commit; this follow-up does not request another acquisition.

## Final CI and acquisition evidence

- Validation run: https://github.com/metsam-mastem/EKTA/actions/runs/50551351409 — PASS.
- Acquisition run: https://github.com/metsam-mastem/EKTA/actions/runs/50550897096 — documentation and source acquisition completed; the first JSON report required a formatting repair.
- Repaired bundle SHA-256: e92bfdd5786f8d56c42c66a7f27e2be9afca13f3ffe87eeb529cf48c78cb39d5.
- Documentation: 29/29 downloaded, 29/29 SHA-256 verified.
- GitHub repositories: 17/20 downloaded, 17/17 SHA-256 verified; php-src, cpython and ggplot2 skipped by the configured size ceiling.
- Redistribution license review for source snapshots remains REQUIRED.
- Offline readiness on Linux ARM64, Android/Termux, Windows and macOS remains NOT RUN.

## Offline Vault integration tests

The Polyglot Vault Import Adapter adds regression coverage for path traversal rejection, documentation hash verification, source-archive hash verification, and preservation of the REVIEW_REQUIRED license state. The adapter requires an already initialized, verified Offline Vault and never extracts source archives.

The Offline Vault adapter now has a real-vault round-trip test using the repository's existing vault API. The acquisition workflow's optional full path creates and verifies a vault backup after importing documentation and source archives.

## Final acquisition and vault backup evidence

- Full acquisition and vault workflow: https://github.com/metsam-mastem/EKTA/actions/runs/50552113815 — PASS.
- 29/29 documentation snapshots and 17/20 source snapshots acquired; three repositories skipped by the configured size ceiling; no source acquisition failures.
- Offline Vault imported 46 records (29 documentation + 17 source archives), verified the vault, and created a portable backup.
- Independent backup audit verified all 93 file entries against the backup manifest's exact sizes and SHA-256 values.
- Vault backup SHA-256: `170b4a9aecf83ec2606e638ea10bb34c70449faca20a0f6aa6d28afb4cc136a6`.
- Source archive license review remains REQUIRED; imported records are LOCAL_ONLY.
- Device-specific offline build acceptance remains NOT RUN.

## Repository-wide validation

- EKTA repository workflow: https://github.com/metsam-mastem/EKTA/actions/runs/50552622207 — PASS.
- The tracked identifier audit initially found the catalog ID only under a reference-style catalog_id key. The catalog now declares the canonical id field; the repository-wide identifier audit passes on the validated revision.
