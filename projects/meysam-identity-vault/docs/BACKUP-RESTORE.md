# MIV local network backup and restore

The local network storage adapter supports an atomic multi-store write. The backup module exports profiles, connections, follows, blocks, posts and event records as a versioned JSON bundle.

## Integrity model

- SHA-256 checksum detects accidental corruption or edits to the exported JSON payload.
- The checksum is not a digital signature or keyed MAC. It does not prove who created the backup.
- Backups are not encrypted. Store them in a protected location; do not upload private bundles to public repositories.
- Restore validates the format, schema version, record IDs, duplicate profile handles and checksum before writing.
- Restore uses one IndexedDB multi-store transaction; a storage or unique-index failure aborts the transaction.
- Existing records with matching IDs are replaced (merge/upsert behavior); unrelated existing records are retained. Restore does not delete data.

## Limits

The initial implementation caps each store at 5,000 records. A backup larger than that is rejected rather than silently truncated. Backup/restore requires WebCrypto and a browser secure context. The current schema version is 1; future schema migrations must be added before changing the backup version.

## Test coverage

Node tests cover export, restore, checksum tampering, duplicate-handle rejection and preservation of private visibility fields. Real browser IndexedDB transaction tests and device storage failure tests remain required.
