# YEKSOO Repository Intelligence — Inventory and Coverage

**Document ID:** YEE-RI-0001 · **Version:** 0.1.0 · **Status:** IMPLEMENTATION SLICE — verification pending

## Purpose
Create a revision-bound, deterministic repository inventory that reveals the actual source tree and current search/graph coverage without duplicating EKTA's identifier audit or reading file contents.

## 0.1.0 implemented scope
- Reads a committed Git tree at an explicit revision (default `HEAD`).
- Records path, Git mode, object type/SHA, committed blob size, top-level root and path-based category.
- Classifies current generic search coverage as `indexed`, `separate_concept_index` or `not_indexed`.
- Classifies concept graph source paths separately from all other paths.
- Flags potentially sensitive paths using names only; it does not inspect file contents or assert that a secret exists.
- Emits deterministic JSON or Markdown to stdout; writes only when an explicit `--output` path is supplied.

## Non-overlap with existing tools
- `tools/audit_identifier_integrity.py` remains responsible for identifier declarations, duplicates and unresolved ID references.
- `tools/build_graph.py` remains responsible for exporting the current typed concept graph.
- `runtime/ekta_runtime/search.py` remains the current generic document search implementation.
- This inventory measures their documented source boundaries; it does not replace them or claim semantic dependency analysis.

## Usage
```bash
python tools/engineering_enablement_inventory.py --format markdown
python tools/engineering_enablement_inventory.py --revision HEAD --format json
python tools/engineering_enablement_inventory.py --format json --output build/repository-inventory.json
```

## Output contract
The report includes a full 40-character revision, generator version, scope, content-scan flag, tracked path count, category counts, root counts, search coverage counts, graph coverage counts, sensitive-path candidates and limitations. The per-file array contains metadata only.

## Safety and determinism
The inventory uses `git rev-parse` and `git ls-tree` against a committed tree. It does not enumerate untracked files, read file content, execute repository scripts, follow project adapters, alter files or access external services. File classifications are path/extension heuristics and must not be interpreted as legal, security or semantic conclusions.

## Deferred capabilities
Dependency graph extraction, semantic cross-reference resolution, license inventory, content provenance, ownership resolution, diff impact and historical trend analysis remain separate future capabilities with their own schemas, benchmarks and acceptance gates.
