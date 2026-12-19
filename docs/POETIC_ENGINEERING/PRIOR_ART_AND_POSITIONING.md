# Prior Art, Comparable Work and Originality Assessment
## پژوهش پیشینه و جایگاه نوآوری

**Document ID:** EKTA-PE-PRIOR-ART-0001  
**Review date:** 2026-12-19  
**Status:** Initial scoped literature and repository review; not a systematic review.

## 1. Executive conclusion
The underlying intellectual ingredients are established research areas: analogy and structure mapping, conceptual metaphor, conceptual integration/blending, design-by-analogy, computational metaphor analysis, semantic/knowledge-graph alignment, digital humanities and AI-assisted literary retrieval. There are also working tools for Persian poetry search and Persian knowledge graphs.

Therefore, the broad claim “nobody has connected literature and engineering before” is not defensible. The stronger and more plausible contribution is a specific integrated method and implementation: **creator-aware, source-first, function-first, structure-and-constraint-aware, provenance-preserving, bidirectional cross-domain mapping that connects literary works to canonical engineering knowledge and explicitly measures mismatch, uncertainty and practical value.**

This package does not claim global firstness or patent novelty. A formal systematic review and expert novelty assessment remain future work.

## 2. Closest research families
### A. Structure-mapping and analogical reasoning
Gentner's structure-mapping theory explains analogy through relational correspondences rather than surface resemblance. This strongly supports the user's insistence on understanding how an engineering system works before searching for a literary carrier.

### B. Conceptual Metaphor Theory
Lakoff and Johnson's work explains how abstract domains are understood through structured mappings from more concrete or familiar domains. This provides a linguistic/cognitive foundation, but it does not by itself provide a complete engineering evidence workflow.

### C. Conceptual Integration / Blending
Fauconnier and Turner describe how selected elements from multiple mental spaces can produce emergent meaning. This supports the possibility of a third conceptual space, while requiring careful distinction from simple similarity.

### D. Design by Analogy and computational analogy
Recent design research proposes computational pipelines that retrieve, map, transfer, evaluate and store analogies using LLMs and graph structures. This is close to the proposed engine's workflow and means the engine's novelty cannot be claimed merely because it uses LLMs and graphs.

### E. Computational metaphor analysis
Computational Humanities Research 2024 work “Science is Exploration: Computational Frontiers for Conceptual Metaphor Theory” explores LLM-supported metaphor identification under annotation guidelines. It is relevant to the literary extraction and annotation stage.

### F. Persian digital humanities
Ganjoor provides a Persian poetry corpus and data/API ecosystem; EKTA already has `docs/GANJOOR_KNOWLEDGE_ATLAS/` as a provenance-aware adapter design. A separate public Ganjoor MCP proof-of-concept explores meaning/theme/context search. FarsBase demonstrates Persian multi-source knowledge-graph integration. These solve important infrastructure problems, but do not by themselves establish the full creator-aware engineering-literary mapping method.

### G. Cross-domain idea discovery
Analogiq describes cross-disciplinary scientific idea retrieval using embeddings, structural text overlap and relational predicate matching. This is a close computational analogue for discovery, though its target use case is scientific research-problem matchmaking rather than Persian literary interpretation and creator-aware literary provenance.

## 3. What is already done elsewhere?
- Formal theories of analogy and metaphor: established.
- Conceptual blending as a theory of meaning construction: established.
- Computational detection/annotation of metaphor: active research.
- AI-assisted cross-domain design analogy: active research and prototypes.
- Semantic search across Persian poetry: existing prototypes and datasets.
- Persian multi-source knowledge graphs: existing projects.
- A single governed system that connects exact literary witnesses, creator dossiers, engineering function models, typed relational mappings, negative mappings, evidence, rights and reproducible evaluation: not established by the sources reviewed here. This is a scoped gap hypothesis, not proof of global novelty.

## 4. Proposed differentiation
The project's differentiators to test:
1. Engineering-first decomposition of function and mechanism before literary retrieval.
2. Creator and oeuvre context as a separate evidence layer, not a shortcut to authorial intent.
3. Literary source fidelity: edition, attribution, variants, exact passage locator and interpretive disagreement.
4. Relation-level and constraint-level mapping rather than keyword/embedding similarity alone.
5. First-class negative mappings and explicit non-equivalence.
6. Separate scores for source reliability, literary interpretation, engineering model quality, mapping strength and usefulness.
7. Four-way movement between engineering, literature, other knowledge domains and generated artifacts.
8. Federation into existing canonical EKTA registries rather than another isolated graph.
9. A benchmark dataset of expert-adjudicated mappings and non-mappings.

## 5. Novelty maturity
- Conceptual ingredients: NOT NOVEL individually.
- Combination of known methods: plausible integration contribution; needs comparative implementation.
- Exact user-originated framing: distinctive synthesis and project-specific method.
- Software implementation: not yet validated beyond deterministic scoring scaffold.
- Scientific novelty: NOT ESTABLISHED.
- Commercial differentiation: possible in educational, design-research, digital-humanities and engineering-communication products; requires user testing and market validation.

## 6. Key sources
See [REFERENCES.md](REFERENCES.md). Search results and abstracts are starting evidence, not a completed systematic review. Before publication, retrieve full texts, verify bibliographic metadata, code availability, licenses and evaluation details.
