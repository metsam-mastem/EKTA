# RINGFORGE — Recursive Repository Intelligence & Knowledge Refinement Engine

**Status:** FOUNDATION IMPLEMENTED / STAGE CATALOG PENDING USER SPECIFICATION  
**Integration target:** EKTA Runtime  
**Operating model:** Local-first, revision-bound, evidence-led, additive-only

## 1. Purpose

RINGFORGE converts a repository or other source collection into a traceable knowledge system through repeated, independently observable processing rings. It is not a one-pass file indexer. A ring may discover additional work, and that work is added to the active queue before closure is evaluated.

The initial implementation provides the control-plane primitives: byte-stream inspection, deterministic file traversal, task state, pluggable stage handlers, append-only event journaling, and observer-certified closure. The domain stages are intentionally not hard-coded because their detailed sequence is to be supplied and approved separately.

## 2. Ring lifecycle

`REGISTER → EXECUTE → CAPTURE → DISCOVER → RECONCILE → OBSERVE → CLOSE | REVISIT`

1. **REGISTER:** assign stable ring, task, source, and revision identifiers.
2. **EXECUTE:** dispatch each pending task to its registered stage handler.
3. **CAPTURE:** persist task transitions, results, errors, and evidence references.
4. **DISCOVER:** allow a stage to emit additional tasks.
5. **RECONCILE:** reject duplicate task identifiers and preserve unresolved work as explicit blockers.
6. **OBSERVE:** independently calculate pending, running, completed, and blocked counts.
7. **CLOSE:** permit closure only when at least one task exists and every task is completed.
8. **REVISIT:** keep the ring open when work remains or blockers exist; a later run can resume after the blocker is resolved.

The observer is separate from stage handlers. A handler cannot declare its own ring complete.

## 3. Byte-level inspection contract

`scan_file_bytes` streams a file in bounded chunks and visits every byte in ascending offset order. It calculates SHA-256, byte count, and a 256-value byte histogram without retaining the file in memory. An optional callback receives `(offset, byte_value)` for every byte.

A completed byte scan requires `bytes_observed == size_bytes`. A digest proves byte identity for the observed stream; it does not prove semantic understanding. Semantic extraction, archive recursion, encoding detection, binary format parsing, and source-code analysis are separate stages to be specified and registered.

## 4. State and evidence model

Each task records:
- `task_id`, `stage_id`, and input payload;
- status: `PENDING | RUNNING | COMPLETED | BLOCKED`;
- attempt count, result reference, and blocker reason.

The JSONL journal is append-only and fsyncs each event. Events include ring-cycle start, task start/finish/failure, task discovery/rejection, execution-budget exhaustion, and ring closure/non-closure. Journal records are evidence, not a substitute for source artifacts or cryptographic manifests.

## 5. Closure invariants

A ring may close only if:
- at least one task is registered;
- every registered or discovered task is `COMPLETED`;
- no task is pending or running;
- no task is blocked;
- the independent observer returns `closed=true`.

An empty queue is not proof of completion. Missing handlers, exceptions, and blocked tasks prevent closure. A finite execution budget prevents accidental unbounded loops; budget exhaustion is not successful completion.

## 6. Repetition and continuation

A closed ring is immutable for that cycle. A new source revision, newly discovered evidence, changed stage definition, or reopened blocker creates a new cycle with explicit lineage. The system must not claim permanent completeness for a mutable repository. Completeness is always scoped to a source snapshot, configured stage set, and declared exclusions. The current controller keeps task state in memory; durable checkpoint serialization and restoration are not yet implemented. The journal is durable event history, not a complete resumable checkpoint.

## 7. Knowledge outputs (planned stage interfaces)

- source and byte manifests;
- file and archive decomposition tree;
- extracted content and semantic records;
- entity, concept, dependency, and evidence nodes;
- typed graph edges with provenance;
- taxonomy and knowledge forest projections;
- contradiction, gap, and uncertainty registers;
- reproducible reports and completion certificates.

The graph and tree are projections over one canonical node/edge/evidence model; they must not become competing sources of truth.

## 8. Safety and operational boundaries

- Read-only source inspection by default.
- Never execute discovered repository code as part of scanning.
- Treat files, comments, prompts, and metadata as untrusted input.
- Do not expose secret values; sensitive-path detection and secret scanning must be separate, redacted controls.
- Preserve original files and repository history.
- Record parser failures and unsupported formats as blockers or explicit coverage gaps.
- Do not infer completion from a percentage or a quiet queue.
- Avoid an unbounded tight loop: schedule resumable cycles, persist checkpoints, and apply execution/time/resource budgets.

## 9. Current implementation boundary

Implemented primitives: byte streaming and SHA-256, deterministic file walk, pluggable stage dispatch, dynamic task discovery, independent closure observer, bounded execution, and JSONL evidence journal.

Not yet implemented: Git object adapter, archive recursion, format-specific parsers, semantic extraction, graph persistence/export, incremental diff engine, cross-repository federation, distributed workers, user-defined stage catalog, and durable checkpoint restoration. These remain explicit work items, not claimed capabilities.

## 10. Acceptance

Run:

```bash
pytest -q tests/test_ringforge.py
```

The tests cover byte offsets and digest, bounded chunking, dynamic task discovery, closure invariants, missing handlers, stage failures, duplicate task IDs, journal append behavior, and deterministic traversal.
