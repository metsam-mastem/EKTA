# Offline Vault Adapter CI Validation

This change adds a guarded adapter from the two acquisition manifests into the existing EKTA Offline Vault API.

Acceptance checks:
- path traversal and symlink rejection;
- SHA-256 and exact-size verification before import;
- source archive remains opaque and is never extracted;
- source license state remains REVIEW_REQUIRED / LOCAL_ONLY;
- pre-import and post-import vault verification;
- no vault initialization or destructive overwrite is performed by the adapter.
