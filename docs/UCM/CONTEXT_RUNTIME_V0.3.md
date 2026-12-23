# UCM Context Runtime v0.3

**Document ID:** EKTA-UCM-RUNTIME-CTX-0001  
**Version:** 0.3.0  
**Status:** IMPLEMENTED — exact-revision verification evidence is recorded in PR #441

## Scope

This increment adds a deterministic context assembly adapter over the existing UCM SQLite/FTS5 records. It does not introduce another memory store or a parallel context ontology. DARBAST remains the authority for Context Frame and Meta-Context semantics; UCM Context Runtime applies a narrow retrieval policy to canonical UCM records.

## Implemented behavior

- Memory ingestion accepts an explicit scope extension: `project`, `global`, or legacy `unscoped`.
- Project-scoped records require a non-empty `project_id`.
- Unsupported scope fields and contradictory visibility/project combinations are rejected.
- Project context retrieval requires a project ID and returns only exact project matches.
- Global records are excluded unless `include_global=True`.
- Tenant-tagged records require an exact tenant match; absence of a tenant selector excludes tenant-tagged records.
- Legacy/unscoped records are excluded from project context.
- Retrieval is bounded by record count and character budget. Records are skipped whole; canonical content is not truncated or mutated.
- A deterministic context digest and manifest report selected memory/source IDs, exclusions, budget skips and trust classification.
- Returned content is explicitly marked as untrusted source data, not executable instructions.

## CLI

From the repository root:

```bash
PYTHONPATH=runtime python -m ekta_runtime.ucm --root . context "deployment decision" --project-id EKTA
PYTHONPATH=runtime python -m ekta_runtime.ucm --root . context "deployment decision" --project-id EKTA --include-global --max-records 12 --max-chars 8000
```

The runtime database and raw source files remain under the local `data/ucm/` directory and must not be committed to the public repository.

## API contract

Python entry point:

```python
from ekta_runtime.ucm_context import build_context

bundle = build_context(
    db,
    "deployment decision",
    project_id="EKTA",
    tenant_id=None,
    include_global=False,
    max_records=20,
    max_chars=12000,
)
```

The context bundle includes `records` and an auditable `manifest`. It intentionally omits raw filesystem payload paths and returns only selected text and provenance identifiers.

## Security model and limitations

- Scope filtering is fail-closed. Similarity does not grant authorization.
- This increment enforces project and optional tenant boundaries encoded in UCM scope metadata. It is not a replacement for authenticated user/role authorization; API callers must authenticate and authorize before calling it.
- Global inclusion is an explicit caller decision and must be separately authorized by the integration layer.
- Legacy records without scope metadata are not eligible for project context until explicitly re-ingested or migrated under a reviewed policy.
- FTS5 is lexical retrieval, not semantic/vector retrieval. Relevance evaluation and hybrid ranking remain separate work.
- The current implementation does not yet resolve DARBAST Context Frame references against canonical registries.
- No automatic truth adjudication, memory merge, source deletion or cross-project inference is performed.

## Verification

Focused tests are defined in `tests/test_ucm_context_runtime.py`. The dedicated GitHub Actions workflow runs the existing UCM regression suite plus the new context tests on pull requests and pushes to main. Do not mark the runtime verified until the exact PR-head workflow succeeds.
