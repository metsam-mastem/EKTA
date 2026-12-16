# Source-Level Bug and Defect Register

Inspection target: `source-baseline/lovable/` at commit `7622166eef6bdf29aa52bf3fa0650a227fb6b008`.

These are source-inspection findings. Runtime reproduction and regression tests have NOT RUN.

| ID | Severity | Component | Observed condition | Required correction |
|---|---|---|---|---|
| BUG-001 | HIGH | `src/lib/graph.ts` | `findPath` treats every relation as bidirectional by walking source→target and target→source without checking predicate directionality. | Implement typed traversal modes and predicate direction semantics. |
| BUG-002 | HIGH | `src/routes/graph.tsx` | Start/end path selectors are disabled and fixed to `source` and `artifact`. | Make start and destination selectable; preserve URL state and validate route existence. |
| BUG-003 | HIGH | `src/components/KnowledgeGraph.tsx` | Edges are rendered as plain lines without arrowheads or relation labels; direction is not visually communicated. | Add directional markers, accessible relation labels and a textual relation-list fallback. |
| BUG-004 | HIGH | `src/lib/atlas-context.tsx` | Review state is parsed from LocalStorage and type-cast without runtime validation. On parse failure, only the atlas key is removed. | Validate review records, version storage, recover each key independently and preserve recoverable data. |
| BUG-005 | MEDIUM | `src/routes/flashcards.tsx` | Card order is initialized from the current deck once; subsequent imported deck changes may leave stale IDs/order state. | Reconcile order with deck identity and current card IDs; test import while study view is mounted. |
| BUG-006 | HIGH | `src/routes/__root.tsx` | Document language is `en` although the product is Persian-first RTL. Root metadata still contains generic Lovable text and attribution placeholders. | Set correct language/direction policy and replace generic metadata with PARSEH metadata. |
| BUG-007 | LOW | `src/routes/sources.tsx` | Success copy uses the incorrect word «عکس‌الحال» for export. | Replace with «نسخهٔ پشتیبان» or «خروجی». |
| GAP-001 | FEATURE GAP | Learning | No FSRS scheduler is present in the recovered application baseline. | Add a tested scheduler adapter and versioned review-state migration. |
| GAP-002 | FEATURE GAP | Persistence | Canonical data and user review state rely on LocalStorage; no IndexedDB repository or schema migration layer is present in the inspected context. | Introduce repository interfaces and IndexedDB for structured records. |

## Priority order
1. Correct relation direction and pathfinding.
2. Make graph start/end selectable and expose edge direction.
3. Harden import and persistence.
4. Correct RTL document metadata and accessibility.
5. Repair flashcard state reconciliation.
6. Implement FSRS and IndexedDB only after migration tests exist.
7. Clean copy and metadata.

## Verification status
- Source inspection: COMPLETE for listed files.
- Runtime reproduction: NOT RUN.
- Regression tests: NOT RUN.
- Fixes: NOT IMPLEMENTED in this snapshot.
