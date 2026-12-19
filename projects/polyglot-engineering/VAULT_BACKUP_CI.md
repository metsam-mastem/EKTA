# Vault Backup Integration Validation

The workflow's optional acquisition path now:
1. initializes a new temporary EKTA Offline Vault;
2. imports only manifest-listed documentation and source archive files;
3. verifies byte counts and SHA-256 before import;
4. runs the canonical vault verifier;
5. creates a portable vault backup for artifact transfer.

No downloaded archive is unpacked or executed. All imported license states remain LOCAL_ONLY and REVIEW_REQUIRED.
