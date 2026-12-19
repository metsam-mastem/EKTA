# One-time Polyglot Acquisition Request

This file records the explicit request to run the feature-branch acquisition workflow once.

Requested profiles:
- 29 official documentation and framework landing/reference pages.
- 20 GitHub source snapshots at immutable commit IDs, using EKTA's existing SOURCE/scripts/source_fetcher.py.

Enforced limits:
- Documentation: 100 MiB total, 15 MiB per artifact.
- Source archives: 2 GiB total, 500 MiB per repository, at most 20 repositories, sequential.
- No extraction, installation, execution, Git commits of downloaded archives, or license approval.
- GitHub Actions artifact retention: 30 days.

This is a transfer/acquisition run, not proof of offline readiness. Each target OS/architecture still requires a network-disabled build and test.
