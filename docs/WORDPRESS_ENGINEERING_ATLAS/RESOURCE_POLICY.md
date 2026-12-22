# WPEA Resource Acquisition and Retention Policy

## Resource classes

| Class | Examples | Default handling |
|---|---|---|
| A — Documentation | Handbooks, API references, standards | Link, index, selectively archive snapshots where terms permit |
| B — Source code | WordPress core, Gutenberg, WP-CLI, WooCommerce | Pin upstream repository/tag; avoid duplicate full mirrors |
| C — Installable distributions | WordPress ZIP, WP-CLI PHAR, plugin/theme ZIP | Download on demand to ignored local cache |
| D — Dependencies | Composer packages, npm packages | Lockfiles and package manager caches; never vendor indiscriminately |
| E — Generated runtime state | DB, uploads, logs, backups | Outside Git; encrypt and apply retention limits |
| F — Commercial/third-party assets | Premium themes/plugins, paid extensions | Do not download or redistribute without valid entitlement and license review |

## Required artifact metadata

Every acquired artifact should record: stable resource ID, upstream project, exact version/tag, source URL, retrieval time (UTC), file name, byte size, SHA-256, declared license, license evidence URL, signature/checksum source if available, scan result, compatibility scope and storage location.

## Storage layout

- Git: authored documentation, source manifests, schemas, tests and small reproducible scripts.
- Local cache: `artifacts/cache/wordpress/` (ignored by Git).
- Large immutable assets: approved object storage or release assets only after licensing and quota review.
- Secrets and production data: secret manager / encrypted backup store; never Git.

## Integrity and safety

- HTTPS only; reject redirects to non-HTTPS.
- Stream to a temporary file, compute SHA-256, then atomically rename.
- Validate expected file type and ZIP structure; do not extract automatically.
- If an expected checksum or signature is unavailable, record that integrity is transport-verified only, not publisher-checksum-verified.
- Run malware and static analysis before executing PHP.
- Review archive paths before extraction to prevent path traversal.
- Re-download only when version or hash differs; do not overwrite a known-good artifact silently.
- Keep a manifest and acquisition log; preserve previous versions unless retention policy authorizes cleanup.
