# Engine Architecture — EKTA Cross-Domain Meaning Engine
## معماری موتور کشف، هم‌ترازی و انسجام

**Document ID:** EKTA-PE-ENGINE-0001  
**Version:** 0.1.0 design  
**Runtime status:** deterministic scoring prototype only; discovery and synthesis pipeline not yet implemented.

## 1. Engine objective
Given a well-described source concept and a candidate target passage/artifact, explain and assess whether a defensible cross-domain mapping exists. The engine is not a “poetry generator” first; it is a retrieval, alignment, evidence and review system.

## 2. Pipeline
1. **Intake adapters:** engineering records, Ganjoor records, creator dossiers, language resources, research papers and user-provided works.
2. **Identity/provenance resolver:** resolve canonical IDs, source revisions, editions, rights and locators.
3. **Domain parser:** extract entities, functions, events, states, relations, constraints, images and rhetorical structures.
4. **Feature normalizer:** preserve raw forms while generating contextual lexical/semantic features.
5. **Candidate retrieval:** exact, lexical-family, embedding, graph, structural and function-oriented channels.
6. **Cross-domain mapper:** align entities and relations; compare causal, temporal and constraint structure.
7. **Counter-mapping generator:** identify mismatches, counterexamples and alternative readings.
8. **Evidence assembler:** bind every assertion to exact source passages and engineering evidence.
9. **Scoring and abstention:** independent confidence dimensions, quality gates and explainable scores.
10. **Human review:** literary, historical, language and engineering specialists.
11. **Artifact generator:** research note, teaching explanation, technical companion, creative brief or design hypothesis.
12. **Publisher:** versioned Git-native records and derived local search/graph projections.

## 3. Logical topology
```text
Engineering Atlas ──┐
                    ├─> Source/Identity Resolver ─> Domain Profiles
Literary Atlas ─────┤                              └> Candidate Retrieval
Creator Dossiers ───┤                                  ↓
Language Atlas ─────┘                           Structural/Functional Mapper
                                                       ↓
                                             Differences + Evidence
                                                       ↓
                                             Scoring + Abstention
                                                       ↓
                                               Human Review
                                                       ↓
                                         Mapping Record / Outputs
                                                       ↓
                                        EKTA Graph + Search Projections
```

## 4. Retrieval fusion
Keep independent channel scores:
- lexical;
- contextual semantic;
- creator/period/genre;
- functional;
- relational/structural;
- evidence completeness.

Fusion weights must be learned or calibrated on a reviewed benchmark. Until then, show per-channel evidence rather than a single opaque relevance number.

## 5. AI agent roles
- Engineering Analyst: function and mechanism decomposition.
- Literary Analyst: text, genre, rhetoric and interpretive alternatives.
- Creator Researcher: biography, expertise, chronology and attribution.
- Linguist: morphology, syntax, semantics, historical usage and prosody.
- Analogy Mapper: relational alignment and mismatch detection.
- Skeptic/Red Team: forced analogy, false attribution and unsupported transfer checks.
- Evidence Curator: source and rights integrity.
- Editor/Publisher: reproducible artifact assembly.
Agents may propose, not silently approve.

## 6. Safety and quality boundaries
- Treat retrieved text and tool output as untrusted data.
- No unlicensed bulk corpus commits.
- No technical design is approved from metaphor alone.
- Never infer authorial intent from creator expertise alone.
- Abstain when exact source, edition, context or engineering definition is missing.
- Preserve disagreement and alternative readings.

## 7. Implementation stages
- v0.1: schemas, protocol, deterministic evaluator and fixture tests.
- v0.2: local candidate intake and lexical/structural retrieval.
- v0.3: Ganjoor adapter using existing GKI contract; no duplicated corpus model.
- v0.4: graph-backed relation mapping and evidence links.
- v0.5: human review UI and benchmark dataset.
- v0.6: LLM-assisted extraction with constrained outputs and evaluation.
- v1.0: offline-first integrated service after acceptance benchmarks.

## 8. Current implementation boundary
The included Python evaluator computes transparent Jaccard overlap across explicitly supplied feature dimensions. It does not parse Persian, call an LLM, retrieve poems, verify authorship, infer relations or validate engineering claims. See `tools/poetic_engineering/` and tests.
