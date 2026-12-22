# EKTA Offline Vault Manager v1

Document ID: EKTA-OFFLINE-VAULT-0001  
Status: IMPLEMENTATION CANDIDATE

## Purpose

The vault is a local, content-addressed artifact registry and immutable store. It is not a second package manager and does not replace provider-specific acquisition or verification tools.

- Offline wheelhouse remains responsible for package dependency resolution and wheel verification.
- AI Foundry remains responsible for model catalog, immutable upstream revision, model-specific license review, acquisition approval and model-bundle verification.
- VIA remains responsible for source-specific revision pinning and Dropbox content_hash verification.
- Offline Vault stores verified bytes, provenance and lifecycle metadata, and supplies common backup/restore.

## Layout

~~~text
vault/
  vault.json
  records/<artifact-id>.json
  objects/<tree-sha256>/<relative-files...>
  staging/<temporary-import>/
~~~

The object key is a deterministic SHA-256 over a sorted manifest of relative path, size and per-file SHA-256. Artifact identity is a separate SHA-256 over kind, source locator/revision and object hash. Identical byte trees can be deduplicated while distinct source provenance remains separately recorded.

## Lifecycle and license boundary

- VERIFIED_LOCAL_ONLY means bytes match the stored manifest.
- license.review_status is fixed to REVIEW_REQUIRED in v1; the record cannot be promoted by editing JSON.
- license.distribution is fixed to LOCAL_ONLY in v1; the license identifier participates in artifact identity.
- Integrity verification does not grant redistribution rights.
- There is no approve, publish, upload or delete command in v1. A future review workflow must add an attributable review record rather than editing this field.

## CLI

~~~bash
python tools/offline_vault.py init --vault ./EKTA-Vault

python tools/offline_vault.py import \
  --vault ./EKTA-Vault \
  --source ./dist/ekta-wheelhouse \
  --kind wheelhouse \
  --provider local-build \
  --source-ref ekta-runtime-core-wheelhouse \
  --revision build-001 \
  --license-id UNKNOWN

python tools/offline_vault.py verify --vault ./EKTA-Vault
python tools/offline_vault.py list --vault ./EKTA-Vault
python tools/offline_vault.py backup --vault ./EKTA-Vault --output ./backups/ekta-vault.tar
python tools/offline_vault.py restore --backup ./backups/ekta-vault.tar --target ./EKTA-Vault-Restored
~~~

## Safety and integrity

- Source symlinks, special files, traversal paths and over-limit imports are rejected.
- Imports are staged, copied, re-hashed and compared with the source inventory before promotion.
- Object storage is content-addressed and existing objects/records are never silently overwritten.
- verify recomputes every file hash and tree identity.
- Backup is created only from a verified vault and records a per-file hash inventory.
- Restore manually extracts only regular files with safe relative paths, rejects symlinks/hardlinks/devices, verifies sizes and hashes, validates the restored vault, then renames it into a new non-existing target.
- Restore never overwrites an existing vault. A non-empty staging directory makes verification and backup fail closed.
- URL user-info, query strings and fragments are rejected from source references; callers must use opaque non-secret source locators.

## Reuse and integration

V1 provides generic byte-tree integrity. Before import, run the source-specific verifier:
- python tools/offline_bundle.py verify --wheelhouse <path>
- python tools/ai_foundry/model_fetch.py verify-bundle --root <path>
- VIA manifest.json must already be VERIFIED.

The vault does not duplicate those domain-specific semantics. Future versions may add explicit in-process validator adapters after each provider contract is stable.

## Limitations

- No cloud sync, OAuth, live provider scan, model download, automatic license approval, garbage collection or remote publishing.
- Backup is an uncompressed tar for predictable CPU use; compression is an optional later layer.
- Restore requires a new destination directory.
- V1 is a local CLI, not yet exposed in Workbench.
