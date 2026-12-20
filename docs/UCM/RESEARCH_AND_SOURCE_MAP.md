# UCM Research and Source Map

Document ID: EKTA-UCM-RESEARCH-0002  
Version: 0.2.0  
Status: curated discovery register; adoption requires version/license review

## Standards and specifications
| Resource | Application | Official source |
|---|---|---|
| W3C PROV-O | Provenance entities, activities and agents | https://www.w3.org/TR/prov-o/ |
| W3C RDF 1.1 | Graph data model | https://www.w3.org/TR/rdf11-concepts/ |
| JSON-LD 1.1 | Linked-data serialization | https://www.w3.org/TR/json-ld11/ |
| W3C SKOS | Concept schemes and semantic relations | https://www.w3.org/TR/skos-reference/ |
| W3C Web Annotation | Anchored annotations | https://www.w3.org/TR/annotation-model/ |
| W3C SHACL | RDF graph constraints | https://www.w3.org/TR/shacl/ |
| JSON Schema | Portable record validation | https://json-schema.org/ |
| SQLite FTS5 | Embedded full-text indexing | https://sqlite.org/fts5.html |
| OCFL | Versioned digital object preservation | https://ocfl.io/ |
| OpenTelemetry | Runtime traces and metrics | https://opentelemetry.io/docs/ |

## Open-source implementation candidates
| Project | Candidate responsibility | Repository |
|---|---|---|
| Graphiti | Temporal knowledge graph and episodes | https://github.com/getzep/graphiti |
| Letta | Stateful agent memory and context management | https://github.com/letta-ai/letta |
| Mem0 | Memory extraction and retrieval framework | https://github.com/mem0ai/mem0 |
| Microsoft GraphRAG | Corpus-to-graph retrieval pipeline | https://github.com/microsoft/graphrag |
| LangGraph | Stateful agent workflow orchestration | https://github.com/langchain-ai/langgraph |
| Cognee | Knowledge/memory pipeline | https://github.com/topoteretes/cognee |
| Qdrant | Optional vector retrieval | https://github.com/qdrant/qdrant |
| DuckDB | Local analytical workloads | https://github.com/duckdb/duckdb |

## Evaluation dimensions
Every candidate must be checked for license and third-party dependency licenses; offline and air-gapped operation; Android/ARM64 feasibility; storage model and data exportability; temporal validity and provenance support; deletion, retention and backup semantics; resource consumption and operational complexity; API stability, maintenance activity and security posture; and adapter integration without replacing EKTA canonical records.

## Selection rule
No candidate becomes a mandatory UCM dependency based only on feature similarity or popularity. The default v0.x implementation remains SQLite + filesystem + deterministic local processing. Optional engines require a documented ADR and conformance tests.

## Rights and content rule
This register links to external projects and standards; it does not copy their source code or documentation. Respect each source's license and attribution requirements. Conversation archives and personal data require separate authorization and privacy classification.