# Compute Engine Atlas

Full-scope, offline-first processing engine research and controlled source acquisition. See the existing EKTA SOURCE registry and Processing Engine Architecture; this is an additive extension, not a parallel runtime.

## Running the downloader

1. Open the repository **Actions** tab.
2. Select **EKTA SOURCE controlled acquisition**.
3. Start with profile `core` and `dry_run=true` to resolve repository metadata and immutable commit SHAs without downloading.
4. Review the manifest and license signals. Then run the same profile with `dry_run=false`.
5. Select a domain profile (`creative`, `engineering`, `ai`, `simulation`, `hardware`) or `all`. Use `start_index=0` for the first batch. A run is capped at 20 repositories. For profile `all`, use `start_index` values 0, 20, 40, 60, 80 and 100 with `max_repos=20`; this partitions the 111 unique entries into non-overlapping batches (the last batch contains 11). For a single domain profile, start at 0 unless you intentionally want the next page.
6. Download the Actions artifact from the completed run. It contains tarballs, SHA-256 values, commit pins and a license-review queue. Artifacts expire after 7 days.

The workflow does not commit downloaded archives into Git. This is deliberate: source archives can rapidly inflate Git history and may not be redistributable. Keep durable copies in an external content-addressed cache; only promote a source into Git/submodules/LFS after license, security, size and integration review.

See [Validation Report](VALIDATION_REPORT.md) for what has actually been checked versus what remains NOT RUN.
