# YEKSOO Repository Intelligence — Inventory and Coverage
**Document ID:** YEE-RI-0001 · **Version:** 0.1.0 · **Status:** PARTIAL IMPLEMENTATION

## Purpose
Create a revision-bound, deterministic repository inventory that reveals the actual source tree and current search/graph coverage without duplicating EKTA's identifier audit or reading file contents.

## 0.1.0 implemented scope
- Reads a committed Git tree at an explicit revision (default `HEAD`).
- Records path, Git mode, object type/SHA, committed blob size, top-level root and path-based category.
- Classifies current generic search coverage as `indexed`, `separate_concept_index` or `not_indexed`.
- Classifies current concept graph source paths separately from all other paths.
- Flags potentially sensitive paths using names only; it does not inspect content or assert that a secret exists.
- Emits deterministic JSON or Markdown to stdout; writes only when an explicit `--output` path is supplied.
- JSON output is governed by `schemas/repository-inventory.schema.json`.

## Non-overlap with existing tools
- `tools/audit_identifier_integrity.py` remains responsible for identifier declarations, duplicates and unresolved ID references.
- `tools/build_graph.py` remains responsible for exporting the current typed concept graph.
- `runtime/ekta_runtime/search.py` remains the current generic document search implementation.
- This inventory measures documented source boundaries; it does not replace those tools or claim semantic dependency analysis.

## Usage
```bash
python tools/engineering_enablement_inventory.py --format markdown
python tools/engineering_enablement_inventory.py --revision HEAD --format json
python tools/engineering_enablement_inventory.py --format json --output build/repository-inventory.json
```

## Verified branch snapshot
The following is a measured CI snapshot from feature branch revision `793f80dd37322447313a8a3a72c836795256ba15`, workflow run `48420446167` (2026-12-10). It includes the enablement package files and is not a claim about a different mainline revision.

| Measure | Result |
|---|---:|
| Tracked Git paths | 491 |
| Documentation files | 341 |
| Structured data files | 60 |
| Source-code files | 51 |
| Test files | 32 |
| Generic search indexed paths | 292 |
| Separate concept-index paths | 35 |
| Outside generic search | 164 |
| Current concept-graph source paths | 35 |
| Outside current concept graph | 456 |
| Sensitive-path candidates (path-only) | 0 |

The same CI run executed the current graph exporter: 35 nodes, 29 edges and 2 resolved edges. This is a separate graph-build result, not a semantic validation of every relation. The complete core suite reported 221 tests passed; the VES suite reported 19 tests passed.

## Output contract
The report includes a full 40-character revision, generator version, scope, content-scan flag, tracked path count, category counts, root counts, search coverage counts, graph coverage counts, sensitive-path candidates and limitations. The per-file array contains metadata only.

## Safety and determinism
The inventory uses `git rev-parse` and `git ls-tree` against a committed tree. It does not enumerate untracked files, read file content, execute repository scripts, follow project adapters, alter files or access external services. File classifications are path/extension heuristics and must not be interpreted as legal, security or semantic conclusions.

## Deferred capabilities
Dependency graph extraction, semantic cross-reference resolution, license inventory, content provenance, ownership resolution, diff impact and historical trend analysis remain separate future capabilities with their own schemas, benchmarks and acceptance gates.
