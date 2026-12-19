# Canonical Data Model
## مدل داده برای آثار، مفاهیم و نگاشت‌ها

**Model ID:** EKTA-PE-DATA-0001  
**Version:** 0.1.0

## 1. Identity policy
Use existing EKTA canonical source, claim, evidence, concept and artifact identities wherever available. This atlas introduces only mapping-specific record types and IDs after identity-governance approval. IDs in examples are illustrative, not issued canonical identities.

## 2. Entity families
- Creator / author
- Work / edition / witness
- Passage / stanza / line / verse
- Literary concept / image / device / narrative role
- Engineering concept / system / component / mechanism / function
- Domain profile / feature / relation / constraint
- Mapping hypothesis / interpretation / blend
- Evidence / claim / review / disagreement
- Rights statement / source snapshot / transformation

## 3. Mapping record (logical contract)
```json
{
  "mapping_id": "EXAMPLE-NOT-ISSUED",
  "status": "CANDIDATE",
  "mapping_level": "M3_FUNCTIONAL_STRUCTURAL",
  "direction": "ENGINEERING_TO_LITERATURE",
  "source": {
    "entity_id": "canonical-engineering-id",
    "domain": "engineering",
    "revision": "immutable-revision",
    "locator": "section-or-record"
  },
  "target": {
    "entity_id": "literary-work-or-passage-id",
    "domain": "literature",
    "edition_id": "edition-id",
    "locator": "page/poem/line"
  },
  "creator_context": {
    "creator_id": "creator-id",
    "attribution_status": "UNVERIFIED",
    "context_claim_ids": []
  },
  "correspondences": [
    {
      "dimension": "function",
      "source_feature": "preserve traceable history",
      "target_feature": "object bears an implied past",
      "relation": "FUNCTIONAL_ANALOGY",
      "evidence_ids": []
    }
  ],
  "differences": ["physical object history is not identical to digital provenance"],
  "assumptions": [],
  "counterexamples": [],
  "interpretations": [],
  "rights_status": "REVIEW_REQUIRED",
  "score_profile": "EKTA-PE-SCORE-0001",
  "score": null,
  "confidence": "LOW",
  "reviewers": [],
  "provenance": [],
  "created_at": "ISO-8601",
  "revision": 1
}
```

## 4. Typed relation vocabulary
Mapping-specific relation labels are local proposal terms until approved in EKTA's canonical predicate governance. Do not write them into `taxonomy/relations.yml` without review.
- `LEXICALLY_RESEMBLES`
- `IMAGISTICALLY_ECHOES`
- `SEMANTICALLY_PARALLELS`
- `FUNCTIONALLY_ANALOGOUS_TO`
- `STRUCTURALLY_CORRESPONDS_TO`
- `RELATIONALLY_MAPS_TO`
- `CONSTRAINT_MISMATCH_WITH`
- `CONTRASTS_WITH`
- `INSPIRED_A_HYPOTHESIS_FOR`
- `INTERPRETED_IN_CONTEXT_OF`

## 5. Provenance graph
A mapping is a claim-bearing artifact. Its edges must point to source, target, exact locators, evidence, interpretation author, review and revision. Derived search indexes and embeddings are disposable projections.
