# WWH Review Handoff Adapter

**Status:** IMPLEMENTED — local review-packet preparation only  
**Authority:** The WWH working-case schema remains a draft contract. This adapter does not write to canonical EKTA registries.

## Purpose

Convert a validated What-Why-How working case into a deterministic, source-hashed review packet. The packet is a handoff boundary between the local Studio and existing EKTA authorities:

- Knowledge Intelligence: retrieval and interpretation services, when implemented and authorized.
- Existing source/evidence authorities: provenance and evidence review.
- Delivery Control Plane: delivery planning and acceptance evidence.

The adapter does not create another knowledge graph, evidence registry, delivery registry, or lifecycle.

## Command

```bash
python -m tools.what_why_how.prepare_review_packet examples/what-why-how/ekta-platform.case.json --source-revision <git-commit>
```

Optional output:

```bash
python -m tools.what_why_how.prepare_review_packet path/to/case.json --output build/review/packet.json
```

The packet ID is derived from the exact input file bytes. Repeated preparation from identical bytes and source revision yields the same packet. The source SHA-256 is an integrity identifier, not proof of authorship or truth.

## Safety and semantics

- Input is validated with the existing WWH validator.
- Source case is never modified.
- No canonical IDs are allocated.
- No evidence is marked verified.
- Review gates start at `NOT_RUN`; they cannot be inferred as passed from populated text.
- No network, external service, model, or runtime is called.
- The packet explicitly declares `canonical_write_performed=false` and `automatic_promotion=false`.

## Next integration boundary

A future read-only adapter may resolve existing source/evidence references and attach their current revisions. A later, separately authorized write adapter may submit reviewed decisions through the existing subsystem APIs. Until those service interfaces and policy gates are implemented and tested, the review packet remains a portable file artifact only.
