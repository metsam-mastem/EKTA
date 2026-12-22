# WWH Review Handoff Adapter

**Status:** IMPLEMENTED — local review-packet preparation and optional read-only reference resolution  
**Authority:** The WWH working-case schema remains a draft contract. This adapter does not write to canonical EKTA registries.

## Purpose

Convert a validated What-Why-How working case into a deterministic, source-hashed review packet. The packet is a handoff boundary between the local Studio and existing EKTA authorities:

- Knowledge Intelligence: retrieval and interpretation services, when implemented and authorized.
- Existing source/evidence authorities: provenance and evidence review.
- Delivery Control Plane: delivery planning and acceptance evidence.

The adapter does not create another knowledge graph, evidence registry, delivery registry, or lifecycle.

## Basic command

```bash
python -m tools.what_why_how.prepare_review_packet examples/what-why-how/ekta-platform.case.json --source-revision <git-commit>
```

Optional output:

```bash
python -m tools.what_why_how.prepare_review_packet path/to/case.json --output build/review/packet.json
```

## Resolve existing authority references

The adapter can attach explicit, caller-supplied references to the packet. It never guesses IDs from free-form case text.

```bash
python -m tools.what_why_how.prepare_review_packet examples/what-why-how/ekta-platform.case.json \
  --source-revision <git-commit> \
  --resolve-reference evidence:EV-123 \
  --resolve-reference source:SRC-456 \
  --root .
```

Supported types are `source`, `evidence`, and `repository_resource`. Repeat `--resolve-reference` for each ID. The resolver returns:

- `RESOLVED`: exactly one matching authority record, with source path, SHA-256, revision and locator.
- `NOT_FOUND`: no matching ID.
- `AMBIGUOUS`: multiple matches; no first-match selection.

If any supplied reference is missing or ambiguous, the packet records `reference_resolution.status=BLOCKED`, sets `disposition=REVIEW_BLOCKED`, and the CLI exits with code 2. A fully resolved reference set is marked `PASS`, but this is only an identity/provenance check—not verification of the evidence claim.

## Determinism and safety

The packet ID is derived from the exact input file bytes. Repeated preparation from identical bytes and source revision yields the same packet. The source SHA-256 is an integrity identifier, not proof of authorship or truth.

- Input is validated with the existing WWH validator.
- Source case is never modified.
- No canonical IDs are allocated.
- No evidence is marked verified.
- Review gates remain `NOT_RUN`; reference resolution does not pass substantive review gates.
- No network, external service, model, or runtime is called.
- The packet explicitly declares `canonical_write_performed=false` and `automatic_promotion=false`.
- Without `--resolve-reference`, the legacy packet shape and `REVIEW_PENDING` disposition are preserved.

## Next integration boundary

A later, separately authorized write adapter may submit reviewed decisions through existing subsystem APIs. Until those service interfaces and policy gates are implemented and tested, the review packet remains a portable file artifact only.
