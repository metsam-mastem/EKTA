# UCM Runtime v0.1 — First Executable Slice

**Status:** IMPLEMENTATION PROPOSAL IN PR; execution evidence pending.  
**Scope:** deterministic local ingestion, raw preservation, canonical envelope, SQLite/FTS5, idempotency, JSONL export and non-destructive cleanup planning.

## Runtime entry point

Run from the repository root:

```bash
PYTHONPATH=runtime python -m ekta_runtime.ucm --root . ingest ./notes/example.md
PYTHONPATH=runtime python -m ekta_runtime.ucm --root . search "example"
PYTHONPATH=runtime python -m ekta_runtime.ucm --root . cleanup-plan
PYTHONPATH=runtime python -m ekta_runtime.ucm --root . export --output ./exports/memory.jsonl
```

The runtime stores its private database under `data/ucm/ucm.sqlite3` and content-addressed raw payloads under `data/ucm/raw/`. These paths are runtime data and MUST NOT be committed to the public source repository.

## Implemented behavior in this change

- SHA-256 content addressing and raw-byte preservation.
- Stable source/memory identifiers derived from source URI + digest.
- Idempotent repeated ingestion for the same source identity and bytes.
- Separate source identities for identical bytes acquired from distinct URIs.
- Canonical UCM envelope with source provenance and integrity digest.
- SQLite FTS5 full-text index for extracted UTF-8 text.
- Optional validation against the repository UCM JSON Schema.
- TTL-aware derived cache read/write helpers and approval-gated expiry with audit records.
- Binary files are preserved without pretending they were semantically decoded.
- JSONL export of canonical memory records.
- Cleanup planning is dry-run only; no source or canonical memory deletion.

## Deliberate limitations

- No PDF/OCR/ASR/video parser in this slice.
- No semantic entity resolution, automatic merge or contradiction adjudication.
- No direct access to other processes' RAM, CPU cache or private application caches.
- Cache expiry is explicit and restricted to derived cache rows; source and canonical memory deletion is not implemented.
- JSON Schema validation is available when the repository schema path is supplied; broader conformance fixtures remain pending.
- No vector database, graph write adapter, API or dashboard.
- File-system watcher and database CDC are deferred.

## Verification command

```bash
python -m pytest tests/test_ucm_runtime.py -q
```

Do not mark this slice VERIFIED until the command has run successfully on the exact PR head and the repository CI has completed.
