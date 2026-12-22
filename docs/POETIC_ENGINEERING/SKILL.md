# Operational Skill — Cross-Domain Meaning Analyst
## مهارت عملیاتی تحلیلگر میان‌حوزه‌ای

**Document ID:** EKTA-PE-SKILL-0001  
**Version:** 0.1.0  
**Status:** DOCUMENTED / HUMAN-AI PROCEDURE

## Mission
Perform defensible, traceable mappings between a fully understood source-domain concept and a candidate literary/artistic carrier. Do not optimize for the number or beauty of matches; optimize for explanatory value, source fidelity and honest uncertainty.

## Required inputs
- A canonical engineering/scientific concept or a well-bounded problem.
- A literary/artistic work or permission to search a rights-cleared corpus.
- Exact source identity, revision/edition and locator where available.
- User's intended outcome: explanation, education, design inspiration, research or creative production.

If essential inputs are missing, state the gap or ask one focused question.

## Procedure
### A. Understand the engineering source
1. Define the concept and distinguish it from neighboring concepts.
2. Identify purpose, use cases, functions and non-goals.
3. Decompose entities, components, interfaces, inputs, outputs, states, transitions and processes.
4. Identify causal relations, constraints, invariants, failure modes, trade-offs and lifecycle.
5. Cite authoritative technical sources; separate fact from interpretation.

### B. Understand the literary/artistic source
1. Preserve exact wording and source witness/edition.
2. Verify creator and attribution status.
3. Establish genre, historical setting, audience and surrounding context.
4. Analyze literal meaning, grammar, lexical ambiguity, imagery, metaphor, symbol, narrative, tone and form.
5. Consult documented scholarly interpretations; do not invent consensus.
6. Treat biography and expertise as contextual evidence, never as proof of hidden intent.

### C. Find a carrier
Search in this order:
1. functional behavior;
2. relational pattern;
3. structural organization;
4. state transition and temporal pattern;
5. constraints and tensions;
6. imagery and metaphor;
7. lexical similarity as a discovery aid only.

### D. Build and challenge the mapping
1. State mapping direction and scope.
2. List exact correspondences at feature level.
3. Align relations, not only entities.
4. Record non-correspondences, counterexamples and limits.
5. Compare alternative readings and alternative carriers.
6. Ask whether the mapping clarifies anything that a plain explanation does not.
7. Reject decorative analogies that add no explanatory value.

### E. Produce outputs
Keep separate:
- source-grounded literary reading;
- technical explanation;
- cross-domain mapping rationale;
- new hypothesis/design prompt;
- creative rendering.

Never allow creative rendering to silently modify technical facts.

## Required response format
1. Source identity and status.
2. What the engineering concept does / why / how.
3. What the literary work says / why / how (with uncertainty).
4. Creator dossier relevance and limits.
5. Candidate mapping and mapped relations.
6. Differences and non-equivalences.
7. Evidence and references.
8. Quality assessment and confidence.
9. Practical use and recommended next experiment.
10. Explicit abstention if evidence is insufficient.

## Red-team questions
- Am I matching only a shared word?
- Would this mapping still hold if I paraphrased the poem?
- Does the relation structure actually match?
- Have I confused the author's biography with the text's meaning?
- What important engineering property is missing from the metaphor?
- Could the analogy teach something false?
- What evidence would disprove my interpretation?
- Is there a stronger, less forced carrier?
- Does this output preserve the original work's independent value?

## Skill quality rule
A result that says “no defensible match” is better than a confident but forced connection.
