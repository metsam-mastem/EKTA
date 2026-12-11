# Repository Search and Graph Coverage Contract

**Status:** PROPOSED  
**Updated:** 2026-12-11  
**Machine-readable companion:** [REPOSITORY_INTEGRATION_MAP.yml](REPOSITORY_INTEGRATION_MAP.yml)

## Search coverage

The generic document index is selective by implementation. The current `runtime/ekta_runtime/search.py` indexes Markdown, YAML, and JSON files in these roots:

`docs/`, `maps/`, `references/`, `research/`, `taxonomy/`, `schemas/`, `templates/`, `decision-lab/`, `workflows/`, and `encyclopedia/`.

It also indexes selected root documents: `README.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, `LICENSE-STATUS.md`, and `CHANGELOG.md`. Canonical records under `encyclopedia/concepts/` are excluded from this generic document index because they have a separate concept-loading/search path.

The generic index does not currently cover all project, architecture, runtime, integration, orchestration, UPDS, tools, tests, scripts, or examples content. Therefore, the UI and documentation must not describe it as repository-wide search.

## Graph coverage

The current typed graph builder reads canonical concept records from `encyclopedia/concepts/` and extracts typed relationships from their relationship sections. Specialist atlas documents and arbitrary project artifacts are not automatically graph nodes.

A graph export must be described as a concept graph over its actual source set, not as the complete EKTA ontology. Unresolved targets and invalid predicates must remain visible.

## Required coverage report

A future generated report should include:
- source revision (full Git SHA);
- generation timestamp and generator version;
- included roots and file extensions;
- explicit exclusions and reason;
- indexed document count and canonical concept count;
- graph node count, edge count, resolved edge count, unresolved edge count, invalid predicate count;
- dangling IDs, duplicate IDs, and missing provenance counts;
- coverage denominator and measurable acceptance threshold.

## Current registry baseline (2026-12-11)\n\nDirect counts from canonical registries: 26 territories, 28 operational domains, 10 layers, 30 knowledge types and 20 relationship predicates. These counts describe independent vocabularies, not a single additive hierarchy. The current generic search and concept graph remain selective projections. See [Data and Graph Integrity Audit](audits/EKTA_DATA_GRAPH_INTEGRITY_AUDIT_2026-12-11.md) for measured defects, limitations and the staged analytics architecture.\n\n## Current registry baseline (2026-12-11)

Direct counts from canonical registries: 26 territories, 28 operational domains, 10 layers, 30 knowledge types and 20 relationship predicates. These are independent vocabularies, not one additive hierarchy. Search and graph remain selective projections. See [Data and Graph Integrity Audit](audits/EKTA_DATA_GRAPH_INTEGRITY_AUDIT_2026-12-11.md) for the measured limits and staged analytics architecture.

## Expansion policy

Do not expand indexed roots blindly. Before adding a root, define:
- whether it contains generated, binary, private, or secret-bearing files;
- whether it has a canonical schema or stable identity;
- file-size and parsing limits;
- whether the content duplicates another canonical record;
- test fixtures and expected index counts;
- performance and privacy implications.

Search expansion and graph expansion are separate decisions. A file can be searchable without becoming a graph node; a graph node can have a source record that is not part of generic document search.
