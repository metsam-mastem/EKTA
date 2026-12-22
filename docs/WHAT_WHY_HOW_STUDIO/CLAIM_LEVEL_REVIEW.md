# Claim-level review report

The case contract supports optional `proof.claim_records[]` entries with stable `claim_id` and a concise `statement`. Authority references may include `claim_id` to associate an existing source/evidence/resource pointer with one structured claim. The validator rejects duplicate claim IDs and references to unknown claims.

## Generate

First prepare the ordinary review packet:

```bash
python -m tools.what_why_how.prepare_review_packet path/to/case.json --root .
```

Then generate JSON and Markdown:

```bash
python -m tools.what_why_how.claim_review path/to/case.review-packet.json \
  --output path/to/claim-review.json --markdown path/to/claim-review.md
```

Optional human decisions are supplied separately, never inferred:

```json
{
  "decisions": [
    {
      "claim_id": "CL-001",
      "status": "NEEDS_MORE_EVIDENCE",
      "reviewer": "reviewer-id",
      "reviewed_at": "2026-12-22",
      "rationale": "The cited record does not yet demonstrate the acceptance criterion."
    }
  ]
}
```

Decision statuses: `NOT_REVIEWED`, `ACCEPTED`, `REJECTED`, `NEEDS_MORE_EVIDENCE`.

## Interpretation and safety

- Resolver status proves identity and provenance only.
- Author-declared relations (`supports`, `contradicts`, `context`) remain unverified assertions.
- Reviewer decisions are explicit inputs, not model-generated conclusions.
- Claims without linked references are reported as `NO_REFERENCE`.
- References without a valid claim association are listed as unassigned.
- The report never marks claim truth as verified, writes canonical records, or promotes a case.
