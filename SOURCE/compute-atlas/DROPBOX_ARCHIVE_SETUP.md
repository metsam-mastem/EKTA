# Dropbox durable archive configuration

## Purpose

The GitHub Actions Dropbox workflow transfers verified source-acquisition bundles to the user's Dropbox account. GitHub Actions remains the acquisition/build worker; Dropbox is the durable archive destination. The workflow does not place source archives in EKTA Git history.

## One-time account authorization

Create a Dropbox API app in the Dropbox developer console with scoped access and enable the `files.content.write` permission. Use OAuth 2.0 authorization with offline access so a refresh token is issued. Do not paste credentials into chat, commit them to EKTA, or place them in workflow YAML.

Add these repository Actions secrets in EKTA settings:

| Secret | Value |
|---|---|
| `DROPBOX_APP_KEY` | Dropbox app key |
| `DROPBOX_APP_SECRET` | Dropbox app secret |
| `DROPBOX_REFRESH_TOKEN` | OAuth refresh token with offline access |

The workflow exchanges the refresh token for a short-lived access token at runtime. The access token is not persisted.

## Workflow behavior

- Workflow: `.github/workflows/source-acquisition-dropbox.yml`
- Uploader: `SOURCE/scripts/dropbox_uploader.py`
- Default mode is dry-run; source acquisition is explicitly bounded by repository count and byte caps.
- Large files use Dropbox upload sessions with 64 MiB chunks (below the 150 MiB per-request limit).
- The uploader computes standard SHA-256 and Dropbox's block-based content_hash, then compares the returned Dropbox content_hash before writing a successful receipt.
- Uploads are stored under `/EKTA/source-acquisitions/<run-id>/`.
- A 30-day Actions artifact retains the manifest, checksum and upload receipt as run evidence.

## Security boundary

Only the three named secrets are required. The Dropbox token is never written to the repository, archive, manifest or receipt. The workflow uses the Dropbox content-write scope only. Hardware flashing tools, arbitrary executables, model weights and datasets are not included in this source-only acquisition workflow.

## Operational limitation

The connected Dropbox app session in ChatGPT is separate from GitHub Actions. The GitHub Actions runner cannot reuse that session. Therefore the one-time OAuth app/secret configuration must be authorized in the GitHub repository settings; it cannot be performed through the current GitHub connector.
