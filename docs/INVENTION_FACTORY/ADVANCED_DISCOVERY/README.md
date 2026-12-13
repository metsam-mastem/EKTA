# EKTA Advanced Discovery & Opportunity Radar

**Subsystem:** Invention Factory / Discovery Observatory  
**Version:** 0.1.0  
**Status:** IMPLEMENTED — deterministic local triage utility; no AI discovery or market validation implied.

## Purpose

Convert explicitly described invention and product opportunities into a reproducible, explainable triage list. The first implementation is deliberately deterministic and local. It does not call an LLM, access the network, modify canonical records, infer semantic graph edges, or claim market demand.

## Implemented capability: Opportunity Radar

The utility accepts a versioned JSON intake file and ranks candidate opportunities using five user-supplied ratings:

| Factor | Weight | Meaning |
|---|---:|---|
| Impact | 30% | Expected magnitude of the addressed problem |
| Feasibility | 25% | Current technical plausibility |
| Reuse potential | 20% | Reuse across products, domains or projects |
| Confidence | 15% | Strength of the submitter's current basis |
| Novelty | 10% | Submitter's novelty hypothesis; not a prior-art conclusion |

Explicit penalties are applied for weak evidence, unresolved or incompatible licenses, long prototype lead time and higher cost bands. The output exposes each component and a next action. An incompatible license or blocked evidence state gates the candidate as BLOCKED. DISCOVERED and NOT_RUN candidates require evidence review.

All ratings are estimates. The output is a prioritization aid, not a probability, feasibility certificate, safety review, novelty determination or investment recommendation.

## Run locally

From the repository root:

```bash
python -m runtime.ekta_runtime.opportunity_radar data/inventions/opportunities.example.json
```

When the package is installed in the configured Python environment:

```bash
python -m ekta_runtime.opportunity_radar data/inventions/opportunities.example.json --limit 10 --output /tmp/ekta-opportunities-ranked.json
```

Input contract: [opportunity-intake.schema.json](../../../schemas/opportunity-intake.schema.json). Example input: [opportunities.example.json](../../../data/inventions/opportunities.example.json).

## Output semantics

- `HEURISTIC_NOT_EVIDENCE`: every score is a transparent heuristic.
- `TRIAGE_CANDIDATE`: eligible for a bounded feasibility experiment; not approved for implementation.
- `EVIDENCE_REVIEW_REQUIRED`: source and claim review is the next gate.
- `BLOCKED`: license or evidence condition blocks action.

## Extension points

The next modules should remain separate and feed candidate records into this intake contract:

1. **Cross-Domain Bridge Miner:** proposes candidate connections from shared components, methods, constraints and evidence. It must not publish graph edges automatically.
2. **Constraint Collision Detector:** finds incompatible requirements, units, interfaces, assumptions and operating envelopes across designs.
3. **Reverse-Engineering Workbench:** links visual observations, markings, measurements, datasheets, candidate identities and test evidence.
4. **Counterfactual Design Explorer:** compares "what changes if" scenarios against explicit constraints and model assumptions.
5. **Experiment Compiler:** turns a reviewed hypothesis into a test matrix, instrumentation plan, acceptance criteria and evidence schema.
6. **Knowledge Debt Radar:** detects stale sources, unsupported claims, unresolved graph edges, missing tests and orphaned assets.
7. **Technology-to-Product Mapper:** connects capability, unmet need, target user, bill of materials, unit economics and validation milestones.

These are proposed extensions, not implemented capabilities. They must reuse EKTA's canonical identities, evidence model, relation registry and approval boundaries.

## Governance

- Intake candidates are not canonical concepts or invention records.
- Never mint EKTA canonical IDs from this utility.
- Preserve source references and license state.
- Never convert similarity into a semantic relationship.
- No autonomous writes, external publication, purchases, hardware actuation or PR merge.
- Keep output reproducible from the same input and version.
- Any future LLM-assisted discovery must emit source spans, uncertainty and candidate status, then enter human review.

## Verification

Run:

```bash
python -m unittest tests.test_opportunity_radar -v
```

This test suite checks deterministic ranking, validation, license gating, evidence gating, duplicate-ID rejection and output limits. Repository-wide CI and integration validation must be evaluated separately.
