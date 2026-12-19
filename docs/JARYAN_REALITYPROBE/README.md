# JARYAN RealityProbe

**Document ID:** EKTA-JRP-0001  
**Version:** 0.2.0  
**Status:** CONSOLIDATED IMPLEMENTATION; CI VALIDATION PENDING  
**Owner:** JARYAN product stream; EKTA stores engineering specifications, contracts and reference implementation  
**Created:** 2026-12-19

## Purpose

JARYAN RealityProbe is an evidence-first verification extension. It converts assertions about software, agents, systems and research into bounded, testable propositions; collects run-scoped observations; compares expected and observed states; and issues a scoped verdict.

Its governing rule is: **a claim is not verified because an agent, document, dashboard or commit says it is complete.** Verification requires an identified subject, revision, environment, acceptance criterion, method, result and inspectable observations.

## Product boundary

RealityProbe is a verifier and observation coordinator, not:
- a general-purpose test framework replacement;
- a security scanner or formal proof engine;
- a guarantee of absolute truth;
- an autonomous permission to modify a target system;
- a replacement for EKTA's canonical Claim, Evidence or Traceability model.

EKTA remains the canonical knowledge repository. RealityProbe's product identity and runtime may evolve independently in JARYAN; this EKTA package records shared contracts and a reference MVP without merging the JARYAN and EKTA product identities.

## Navigation

- [Requirements and acceptance](02_REQUIREMENTS_AND_ACCEPTANCE.md)
- [Architecture and component contracts](03_ARCHITECTURE.md)
- [Assessment request, observations and canonical traceability](04_DATA_MODEL.md)
- [Verification protocol and verdict semantics](05_VERIFICATION_PROTOCOL.md)
- [Security and trust model](06_SECURITY_MODEL.md)
- [Historical decision and provenance record](07_HISTORY_AND_PROVENANCE.md)
- [Implementation and validation status](08_IMPLEMENTATION_STATUS.md)
- [ChatGPT Skill Integration](09_CHATGPT_PLUGIN_INTEGRATION.md)
- [EKTA traceability integration contract](09_EKTA_TRACEABILITY_INTEGRATION.md)
- [Source register](SOURCE_REGISTER.md)
- [Source register](SOURCE_REGISTER.md)
- [Reference MVP](../../tools/realityprobe/README.md)
- [ChatGPT plugin source](../../integrations/chatgpt/realityprobe/README.md)

## Core workflow

`CLAIM → NORMALIZE → SCOPE → COLLECT → INSPECT → TEST → EVALUATE → VERDICT → RECORD → RETEST`

The verification loop follows EKTA's TEIR sequence:

`TEST → EVALUATE → IDENTIFY DEVIATION → CORRECT → RETEST → RE-EVALUATE`

Correction is a separate authorized operation. The default probe mode is read-only.

## Status vocabulary

A check status is not a claim verdict; a verdict is not a project-wide release status. Use the existing EKTA claim/evidence status semantics in `docs/TRACEABILITY_MODEL.md`. See [verification protocol](05_VERIFICATION_PROTOCOL.md).

## Initial MVP boundary

The 0.1.0 local CLI performs bounded filesystem and Git observations. The 0.2.0 consolidation adds a local stdio MCP adapter and a ChatGPT skill source package. These are separate execution surfaces: the skill does not automatically access local files or invoke the MCP adapter. No canonical EKTA Claim or Evidence records are created. Arbitrary command execution, remote repository scanning, LLM-based verification and hardware inspection are outside the current MVP.

## Integration

- Canonical claims: `schemas/claim.schema.json`.
- Canonical evidence events: `schemas/evidence.schema.json`.
- Canonical traceability links: `schemas/traceability-link.schema.json`.
- Governing semantics: `docs/TRACEABILITY_MODEL.md`.
- Canonical validator: `tools/validate_traceability.py`.
- RealityProbe observations are run-scoped; promotion to canonical evidence is a separate, governed operation.
- JARYAN Workbench / Agent Engine may submit assessment requests and consume verdicts through adapters.
- GitOps supplies repository and revision context.
- Agent outputs are untrusted claims until independently evaluated.

## Governance

All target mutations, installations, publication, deployment, merge or destructive probes require explicit authorization. Feature work remains on a dedicated branch and is not merged by this change.
