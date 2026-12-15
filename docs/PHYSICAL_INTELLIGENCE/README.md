# EKTA Physical Intelligence — Visual Discovery & Physical Product Intelligence

**ID:** EKTA-PI-CHARTER-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTED — architecture and deterministic query-planning vertical slice; visual models and live search adapters are NOT IMPLEMENTED  
**Owner:** EKTA; electronics identity decisions remain under EID  
**Integration:** HES, EID, Source Intelligence, Knowledge Intelligence, Engineering Fabric and EKTA Runtime

## Mission

Turn photographs and observations of real physical objects into reproducible, evidence-bounded investigations: identify the object, discover authoritative sources, resolve model/variant, understand construction, recover design knowledge, and produce a traceable engineering case.

This is not a single image classifier and not a promise to outperform Google Lens on every object. It is an orchestrated workflow that combines visual evidence, OCR alternatives, exact text/code search, visual similarity, component/context reasoning, primary-source retrieval, contradiction analysis and human review.

## Canonical ownership

- **Electronics components, boards and equipment:** EID remains canonical for identity, marking, package, datasheet and evidence decisions.
- **Hardware lifecycle, circuit/PCB/firmware/simulation/measurement:** HES owns engineering workflow and adapters.
- **External source records and provenance:** reuse EKTA SOURCE and existing source/evidence conventions.
- **Knowledge graph and search:** reuse canonical EKTA IDs and graph/index services.
- **Cross-domain physical objects:** this program defines an orchestration and case workflow only. It does not create a second master taxonomy or duplicate canonical product registries.

## User journey

1. Capture the object and preserve original files/hashes.
2. Normalize orientation, crop, scale and image quality; retain all transformations.
3. Extract literal markings, logos, geometry, dimensions, interfaces and context as observations with alternatives.
4. Generate independent search lanes: exact codes, OCR variants, manufacturer/logo, visual similarity, geometry, functional clues, board topology and known model families.
5. Search primary manufacturer sources, standards, academic literature, distributors and open-hardware repositories.
6. Build a candidate matrix with supporting and contradicting evidence.
7. Verify exact model, suffix, revision, package, ratings and document applicability.
8. For electronics, hand off to EID/HES for component identity, PCB connectivity, schematic reconstruction and safe validation.
9. Publish a versioned case, evidence ledger, source links, knowledge graph edges and reproducible artifacts.

## Evidence policy

Use EKTA's evidence classes and EID's decision vocabulary. Separate:
- direct observation from OCR/model interpretation;
- search result from source document;
- source claim from independently reproduced fact;
- identity from authenticity, condition and application suitability;
- simulated behavior from measured physical behavior.

No model-generated percentage is a calibrated probability. Candidate ranking is prioritization, not proof. Critical contradictions (wrong package, pin count, pinout, model suffix or incompatible dimensions) block VERIFIED status. Preserve rejected candidates and uncertainty.

## Runtime strategy

**Local-first core:** case records, image manifests, OCR outputs, query planning, ranking, source snapshots permitted by license, and indexes remain usable from a local clone. Network search is an optional replaceable adapter. No cloud API key is required for offline intake, manual observations, query planning or case export.

**Hybrid discovery:** when network access is enabled, run exact text, code, image and domain-specific search adapters independently; cache metadata and hashes, not unlicensed source payloads. Keep provider adapters replaceable.

**Human-gated publishing:** no automatic promotion of identity, electrical ratings, safety, authenticity or design correctness. Physical actuation, energizing, flashing and destructive tests remain outside the initial runtime.

## Implemented vertical slice

The dependency-free Python utility at `tools/physical_intelligence/discovery.py`:
- normalizes observed marking strings while preserving originals;
- generates query variants for exact, OCR-confusable, product-context and source-domain searches;
- ranks supplied candidates using transparent evidence dimensions and explicit contradictions;
- returns a bounded status, not a fabricated probability;
- emits JSON suitable for a later adapter or EID case handoff.

Run:
```bash
python tools/physical_intelligence/discovery.py --input docs/PHYSICAL_INTELLIGENCE/CASE_STUDIES/AU1210-V3/intake.json
python -m unittest tests.test_physical_intelligence -v
```

This first slice does not perform OCR, image embeddings, internet crawling, image search, PDF extraction, PCB trace extraction or electrical simulation. Those are adapter work packages, not hidden capabilities.

## Navigation

- [Architecture and system boundaries](ARCHITECTURE.md)
- [Operating workflow and evidence gates](WORKFLOW.md)
- [Runtime and adapter strategy](RUNTIME_AND_ADAPTERS.md)
- [Open-source and research landscape](SOURCE_REGISTER.md)
- [Benchmark and evaluation plan](BENCHMARKS.md)
- [AU1210 V3 case study](CASE_STUDIES/AU1210-V3/README.md)
- [AU1210 V3 intake fixture](CASE_STUDIES/AU1210-V3/intake.json)

## Release gates

A production claim requires measured results on a labelled benchmark, exact source provenance, reproducible adapter versions, license/security review, offline tests, false-positive/abstention reporting and human adjudication. Until then this is an engineering prototype, not a commercial-grade validated identification service.


## Source media and provenance vault

- [Asset vault policy](ASSETS/README.md)
- [Immutable asset manifest](ASSETS/asset-manifest.json)
- [Asset provenance and open-source tool register](ASSETS/PROVENANCE.md)
- [SHA-256 asset verifier](ASSETS/verify_manifest.py)

Binary preservation status is tracked per asset. The manifest is not proof that binaries are already committed; use metadata-only validation for repository CI and strict verification before marking originals archived.
