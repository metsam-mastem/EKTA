# UCM Source and Standards Register

**Document ID:** EKTA-UCM-SOURCES-0001  
**Version:** 0.1.0  
**Status:** research register; references require version/date review before normative adoption

| Source | Intended use | Boundary |
|---|---|---|
| [JSON-LD 1.1](https://www.w3.org/TR/json-ld11/) | linked-data interchange | optional semantic serialization |
| [W3C PROV-O](https://www.w3.org/TR/prov-o/) | provenance concepts | map UCM source/activity/agent to PROV |
| [W3C SHACL](https://www.w3.org/TR/shacl/) | RDF graph validation | optional graph conformance |
| [W3C Web Annotation](https://www.w3.org/TR/annotation-model/) | source-anchored annotations | useful for document/media fragments |
| [RDF 1.1 Concepts](https://www.w3.org/TR/rdf11-concepts/) | graph data model | optional graph interchange |
| [OCFL 1.1](https://ocfl.io/1.1/spec/) | durable object storage/version history | archive adapter, not database |
| [SQLite](https://sqlite.org/) | embedded relational store | MVP storage choice |
| [SQLite FTS5](https://sqlite.org/fts5.html) | local full-text search | derived index |
| [Pydantic](https://docs.pydantic.dev/) | Python runtime validation | implementation option |
| [JSON Schema](https://json-schema.org/) | portable structural contract | normative schema format proposal |
| [Qdrant](https://qdrant.tech/documentation/) | vector retrieval | optional, not canonical store |
| [Apache Jena](https://jena.apache.org/documentation/) | RDF/SPARQL | optional graph adapter |
| [DuckDB](https://duckdb.org/docs/) | local analytics | optional analytical adapter |
| [OpenTelemetry](https://opentelemetry.io/docs/) | runtime observability | implementation telemetry, not memory semantics |

## EKTA-native integration sources

- `README.md`: project identity, architecture navigation and authority model.
- `docs/REPOSITORY_INTEGRATION_MAP.yml`: ownership boundaries, taxonomy and graph/search coverage.
- `taxonomy/relations.yml`: existing relation vocabulary.
- `runtime/ekta_runtime/graph.py`: existing typed concept graph implementation.
- `runtime/ekta_runtime/search.py`: existing repository search implementation.
- `docs/KNOWLEDGE_INTELLIGENCE/README.md`: RAG/MCP integration boundary.

## Source governance

External references are discovery pointers, not blanket permission to copy content or code. Record exact version, access date, license and relevant section when adopting a requirement. Keep third-party rights separate from EKTA-authored documentation and code.
