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

1. Test: first GitHub Actions run executed eight Polyglot tests.
2. Evaluate: seven passed; Python smoke failed.
3. Identify deviation: source literals contained excess escaping after the file was serialized into Git.
4. Correct: source literal escaping was corrected in the feature branch; dynamic-library environment variables were preserved for host toolchains.
5. Retest: pending a new GitHub Actions run on the corrected commit.
6. Re-evaluate: pending new run logs and exact commit evidence.

## Offline acceptance matrix

The following are distinct targets and must not be inferred from a successful cloud CI run:

- Linux x86_64
- Linux ARM64
- Windows x86_64
- macOS ARM64
- Android/Termux ARM64

For each target, record toolchain versions, package lockfiles, cached/vendor artifact inventory, SHA-256, license review, disk footprint, build/test results with networking disabled and restore/recovery evidence.

## Current limitations

- The current GitHub Actions workflow validates the acquisition engine and the Python smoke path; it does not install all five language toolchains.
- Documentation acquisition and source snapshot acquisition are separate manual workflow inputs.
- Source archives are GitHub Actions artifacts, not permanent Git history.
- Package-manager dependency bundles require project-specific lockfiles and target platform selection.
- A download or archive hash does not establish license permission to redistribute.

## CI evidence capture update

The CI workflow now runs smoke probes for every toolchain available on the runner. Missing toolchains are reported as NOT_RUN; a detected runtime must pass and no runtime may report FAIL. The toolchain inventory is printed to the run log and retained as an Actions artifact. Documentation and source archive acquisition remain opt-in workflow inputs.

## One-time acquisition execution

The feature branch requests one GitHub Actions acquisition run for the curated official documentation profile and the 20 immutable source snapshots. The workflow commit-message markers make this a one-shot operation; ordinary future validation pushes do not repeat bulk acquisition. Limits: 100 MiB documentation, 2 GiB total source archives, 500 MiB per repository, sequential download, 30-day artifact retention.

CI trigger sequencing note: this documentation-only follow-up is separate from the one-shot acquisition request recorded in the preceding commit. The acquisition predicates match only the explicit marker commit; this follow-up does not request another acquisition.
