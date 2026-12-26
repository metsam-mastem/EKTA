# WWH Review Handoff Adapter

**Status:** IMPLEMENTED — local review-packet preparation and explicit case-level authority references  
**Authority:** The WWH working-case schema remains a draft contract. This adapter does not write to canonical EKTA registries.

## Purpose

Convert a validated What-Why-How working case into a deterministic, source-hashed review packet. The packet is a handoff boundary to existing EKTA authorities; it does not create another knowledge graph, evidence registry, delivery registry, or lifecycle.

## Declare references in the case

A case may include an optional `authority_references` array. Each entry has a stable local `reference_id`, an existing authority `record_type`, its `canonical_id`, a human-readable `purpose`, and a relation:

```json
{
  "authority_references": [
    {
      "reference_id": "claim-evidence-1",
      "record_type": "evidence",
      "canonical_id": "EV-123",
      "purpose": "Supports the main engineering claim",
      "relation": "supports"
    }
  ]
}
```

Supported record types are `source`, `evidence`, and `repository_resource`. Supported relations are `supports`, `contradicts`, and `context`. Reference IDs must be unique within the case. The relation describes the author's intended relationship; it is not automatically verified.

## Prepare a review packet

```bash
python -m tools.what_why_how.prepare_review_packet examples/what-why-how/ekta-platform.case.json \
  --source-revision <git-commit> --root .
```

Optional command-line references remain available:

```bash
python -m tools.what_why_how.prepare_review_packet path/to/case.json \
  --resolve-reference evidence:EV-123 \
  --resolve-reference source:SRC-456 --root .
```

Case-declared and CLI-supplied references are both resolved. Each result includes source path, SHA-256, source revision and record locator when uniquely resolved.

- `RESOLVED`: exactly one matching authority record.
- `NOT_FOUND`: no matching ID.
- `AMBIGUOUS`: multiple matches; no first-match selection.

If any reference is missing or ambiguous, the packet is marked `REVIEW_BLOCKED` and the CLI exits with code 2. A `PASS` means only that every supplied ID resolved uniquely; it does not establish claim truth, evidence quality, freshness, license compatibility or security.

## Determinism and safety

- Input is validated with the existing WWH validator.
- The source case is never modified.
- No canonical IDs are allocated and no canonical registries are written.
- No evidence is marked verified.
- Review gates remain `NOT_RUN`; reference resolution does not pass substantive review gates.
- No network, external service, model or runtime is called.
- The packet explicitly declares `canonical_write_performed=false` and `automatic_promotion=false`.
- Cases without `authority_references` preserve the prior behavior.

## Next integration boundary

The next step is a claim-level review report that combines the case's declared relation and resolved provenance with explicit reviewer decisions. It must keep author intent, resolver identity, and reviewer verification as three separate facts.
