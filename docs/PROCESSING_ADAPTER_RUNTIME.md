# EKTA Processing Adapter Runtime

**Version:** 0.1.0  
**Status:** IMPLEMENTED — bounded local execution slice  
**Authority:** runtime/ekta_runtime/processing_adapters.py

## Scope

This increment extends the existing processing-engine registry and plan-only DAG planner with an explicit in-process adapter boundary, result envelopes and provenance events. It does not replace the canonical catalog, planner, subsystem runtimes or repository authorization controls.

## Implemented adapters

| Engine | Adapter | Operation | Boundary |
|---|---|---|---|
| EKTA-ENG-NORMALIZE | TextNormalizationAdapter | NFKC, Persian/Arabic glyph and whitespace normalization | Pure in-process transformation |
| EKTA-ENG-PROVENANCE | ProvenanceHashAdapter | SHA-256 and byte-length calculation | Pure in-process transformation |

Adapters are explicitly instantiated and allow-listed. Catalog declarations never trigger dynamic imports or code execution. A declared engine without a registered adapter remains non-executable.

## Result and provenance contracts

- schemas/processing-result.schema.json defines the result envelope and embedded provenance event.
- Input digests use canonical JSON serialization with tagged Base64 encoding for nested byte values; content hashes use exact bytes (UTF-8 for strings). Output digests remain finite JSON only.
- The envelope carries engine ID/version, status, timestamps, input/output SHA-256, output payload and provenance. The actor is a caller-supplied label, not an authenticated principal; source references are opaque and are not independently verified. A payload source_ref and explicit source_ref argument must agree; the provenance event is the single output location for the effective reference.
- Bundled adapters declare side_effects=false and are reviewed/tested as pure transformations. Custom adapters must explicitly declare a boolean side_effects value; side-effecting adapters are rejected for read_only engines. The metadata is descriptive and is not sandbox enforcement.
- Provenance events are returned to the caller; this increment does not persist them.

## Execution limits

Bundled adapters perform no external or persistent writes. Custom adapters are trusted, statically allow-listed Python code; each must explicitly declare a boolean `side_effects` value. The schema accepts true or false, and the registry reports the declaration but does not sandbox or enforce purity. An undeclared value is rejected. No worker scheduler, queue, subprocess, dynamic plugin loading, network call, provider call, database write, canonical-record mutation, vector database, hardware I/O, instrument control or physical actuation is enabled by the bundled adapters. The existing pipeline planner remains plan-only and separate from this bounded direct adapter API.

## Validation

Run: python -m pytest tests/test_processing.py tests/test_processing_adapters.py

A green focused test suite does not establish full repository CI, production readiness, durable provenance, isolation against hostile Python code, or authorization for side-effecting execution.
