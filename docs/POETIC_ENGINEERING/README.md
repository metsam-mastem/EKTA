# EKTA Poetic Engineering & Cross-Domain Meaning Engine
## اطلس مهندسی شاعرانه و موتور هم‌ترازی دانش

**Atlas ID (proposed):** EKTA-ATL-000009  
**Version:** 0.1.0  
**Lifecycle:** PROPOSED / DOCUMENTED FOUNDATION  
**Implementation:** deterministic mapping evaluator v0.1 is included in this branch; semantic discovery, corpus-scale ingestion, UI and production runtime are NOT IMPLEMENTED.  
**Canonical home:** `docs/POETIC_ENGINEERING/`  
**Parent:** Universal Knowledge Atlas (UKA) and Atlas of Atlases (AoA)

## Mission
Build a provenance-first, evidence-aware method and toolchain for discovering, evaluating, explaining and preserving meaningful relationships between engineering/scientific knowledge and literary/artistic works. The first field test is Persian classical poetry; the architecture is domain-general.

The project is not “putting poems on technical documents”. It formalizes a disciplined cycle:
**understand the source domain → decompose its function and structure → search for a suitable carrier in another domain → map relations and constraints → validate → explain the new insight without erasing either source.**

## Start here
- [Founding charter](CHARTER.md)
- [User-originated proposal and conversation record](USER_PROPOSAL_AND_CONVERSATION_RECORD.md)
- [Method and operating protocol](METHOD.md)
- [Prior art and novelty assessment](PRIOR_ART_AND_POSITIONING.md)
- [Creator, authorship and provenance protocol](CREATOR_AND_PROVENANCE.md)
- [Scoring and quality model](SCORING_AND_QUALITY.md)
- [Canonical data model](DATA_MODEL.md)
- [Engine architecture](ENGINE_DESIGN.md)
- [Experiment 001 — Khayyam attribution / ring / provenance](experiments/EXPERIMENT-001-KHAYYAM-RING.md)
- [Roadmap and acceptance gates](ROADMAP.md)
- [Research register](REFERENCES.md)

## Architecture boundary — reuse, do not duplicate
This atlas is a specialist cross-domain bridge. It MUST reuse:
- `docs/GANJOOR_KNOWLEDGE_ATLAS/` for Ganjoor source acquisition, source snapshots, textual preservation and rights controls;
- `docs/LANGUAGE_SYSTEMS_ATLAS/` for linguistic and communication foundations;
- `docs/SEMANTIC_INTEGRATION/` for semantic identity, relations, provenance and validation boundaries;
- `docs/KNOWLEDGE_INTELLIGENCE/` for retrieval/RAG/MCP integration;
- `docs/ATLAS_OF_ATLASES/` and `registry/atlases.json` for atlas registration and federation;
- existing canonical taxonomy, concept, source, claim, evidence and traceability schemas.

It must not create a parallel global concept registry, source registry, graph store, taxonomy or corpus authority. It owns only its mapping methodology, cross-domain mapping records, evaluator, experiment protocols and specialist interfaces.

## Founding insight
The user’s central proposal is a source-first and function-first method. First determine what an engineering concept does, why it exists, how it behaves, what relations and constraints govern it; then find literary works whose images, metaphors, narratives or conceptual structures can illuminate that function. The creator’s knowledge, biography, intellectual milieu and other works matter as interpretive context, but never override textual evidence or prove authorial intent by themselves.

The user’s example: the couplet attributed to Khayyam beginning “این حلقه که بر گردن او می‌بینی ...” may be explored through material transformation, object provenance, lifecycle, memory and hidden history. The repository records it as **user-supplied / attribution unverified**, not as a verified Khayyam text.

## What the engine is intended to do
1. Intake canonical engineering records, literary passages, works, creators and source artifacts.
2. Build structured profiles of purpose, function, mechanism, structure, behavior, constraints, context and affective/aesthetic features.
3. Retrieve candidate cross-domain carriers by lexical, semantic, structural and functional evidence.
4. Map source and target entities and their relations.
5. expose similarities, differences, non-equivalences, missing evidence and alternative readings.
6. Score each mapping transparently; never treat a score as proof.
7. Generate multiple outputs: technical explanation, literary interpretation, teaching analogy, design hypothesis or creative work.
8. Preserve source, version, rights, reviewer, rationale and all revisions.

## Status vocabulary
`REQUESTED`, `PROPOSED`, `DOCUMENTED`, `RESEARCHED`, `IMPLEMENTED`, `VALIDATED`, `BLOCKED`, `UNKNOWN`. Content maturity, software maturity, data maturity and validation maturity are separate.

## Non-goals
- Claiming hidden engineering intent in historical poems without evidence.
- Treating poetic metaphor as a scientific model or technical specification.
- Replacing engineering standards, formal proofs, tests or measurements.
- Bulk-republishing Ganjoor or other copyrighted corpus material without rights review.
- Scoring literary worth, cultural importance or human creativity with a single number.
- Treating LLM-generated similarity as verified interpretation.

## Initial milestone
A documented method, source register, data contract, reproducible evaluator and one carefully qualified case study. No production-grade AI engine is claimed by this increment.
