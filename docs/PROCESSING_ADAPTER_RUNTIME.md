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
- Input/output digests use canonical JSON serialization for objects and exact UTF-8 bytes for content hashing.
- The envelope carries engine ID/version, status, timestamps, input/output SHA-256, output payload and provenance. The actor is a caller-supplied label, not an authenticated principal; source references are opaque and are not independently verified.
- side_effects=false means no external or persistent writes are performed.
- Provenance events are returned to the caller; this increment does not persist them.

## Execution limits

Bundled adapters perform no external or persistent writes. Custom adapters are trusted, statically allow-listed Python code; the registry reports their declared `side_effects` value but does not sandbox or enforce purity. No worker scheduler, queue, subprocess, dynamic plugin loading, network call, provider call, database write, canonical-record mutation, vector database, hardware I/O, instrument control or physical actuation is enabled by the bundled adapters. The existing pipeline planner remains plan-only and separate from this bounded direct adapter API.

## Validation

Run: python -m pytest tests/test_processing.py tests/test_processing_adapters.py

A green focused test suite does not establish full repository CI, production readiness, durable provenance, isolation against hostile Python code, or authorization for side-effecting execution.
