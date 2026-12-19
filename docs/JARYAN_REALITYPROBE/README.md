# JARYAN RealityProbe

**Document ID:** EKTA-JRP-0001  
**Version:** 0.1.0  
**Status:** IMPLEMENTED (documentation and local MVP source added on feature branch); runtime validation NOT RUN  
**Owner:** JARYAN product stream; EKTA stores the engineering specification, evidence contracts, and reference implementation  
**Created:** 2026-12-19

## Purpose

JARYAN RealityProbe is an evidence-first verification extension. It converts claims about software, agents, systems, research, and (through future adapters) hardware into bounded, testable propositions; gathers provenance-bearing evidence; compares expected and observed states; and issues a scoped verdict.

Its governing rule is: **a claim is not verified because an agent, document, dashboard, or commit says it is complete.** Verification requires an identified subject, revision, environment, acceptance criterion, method, result, and inspectable evidence.

## Product boundary

RealityProbe is a verifier and evidence coordinator, not:
- a general-purpose test framework replacement;
- a security scanner or formal proof engine;
- a guarantee of absolute truth;
- an autonomous permission to modify a target system;
- a substitute for EKTA's canonical taxonomy, graph, source registry, or governance.

EKTA remains the canonical knowledge repository. RealityProbe's product identity and runtime may evolve independently in JARYAN; this EKTA package records shared contracts and a reference MVP without merging the JARYAN and EKTA product identities.

## Navigation

- [Requirements and acceptance](02_REQUIREMENTS_AND_ACCEPTANCE.md)
- [Architecture and component contracts](03_ARCHITECTURE.md)
- [Assessment request, observations and canonical traceability](04_DATA_MODEL.md)
- [Verification protocol and verdict semantics](05_VERIFICATION_PROTOCOL.md)
- [Security and trust model](06_SECURITY_MODEL.md)
- [Historical decision and provenance record](07_HISTORY_AND_PROVENANCE.md)
- [Implementation and validation status](08_IMPLEMENTATION_STATUS.md)
- [Source register](SOURCE_REGISTER.md)
- [Reference MVP](../../tools/realityprobe/README.md)

## Core workflow

`CLAIM → NORMALIZE → SCOPE → COLLECT → INSPECT → TEST → EVALUATE → VERDICT → RECORD → RETEST`

The verification loop follows EKTA's TEIR sequence:

`TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE`

Correction is a separate authorized operation. The default probe mode is read-only.

## Status vocabulary

Use the repository evidence statuses and RealityProbe verdicts distinctly. A check status is not a claim verdict; a verdict is not a project-wide release status. See [verification protocol](05_VERIFICATION_PROTOCOL.md).

## Initial MVP boundary

The 0.1.0 reference implementation accepts a run-scoped assessment request, performs bounded filesystem and Git observations, records observation digests, and emits a JSON verdict. It does not create canonical EKTA Claim or Evidence records. It does not execute arbitrary user-supplied commands, scan remote repositories, call an LLM, inspect hardware, or claim production readiness.

## Integration

- EKTA taxonomy, schemas, source/provenance conventions and typed graph remain canonical.
- JARYAN Workbench / Agent Engine may submit claims and consume verdicts through adapters.
- GitOps supplies repository and revision context.
- CI can later run the same bounded probes as a quality gate.
- Agent outputs are untrusted claims until independently evaluated.

## Governance

All target mutations, installations, publication, deployment, merge, or destructive probes require explicit authorization. Feature work remains on a dedicated branch and is not merged by this change.
