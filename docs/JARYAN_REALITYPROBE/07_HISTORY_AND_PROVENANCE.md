# Historical Decisions and Provenance

**Document ID:** EKTA-JRP-HIST-0001  
**Version:** 0.1.0  
**Status:** HISTORICAL RECORD; reconstructed from available conversation context

## Provenance policy

This file preserves prior discussion as historical design input. Chat history and assistant-generated drafts are not canonical implementation evidence. The checked-in specification and code are the current EKTA record; original chat artifacts remain separately attributed.

## 2026-10-04 — JARYAN AI Workbench architecture

Prior design material proposed a multi-tool engineering workflow:
- reasoning, engineering/build/test and independent review as distinct roles;
- Router → execute → verify → store;
- Verification Engine, MCP, context/knowledge system and GitHub as canonical project record;
- workflow PLAN → EXECUTE → TEST → VERIFY → REPORT;
- states CREATED / CHANGED / TESTED / PASSED / FAILED / NOT COMPLETED;
- invariant: never fabricate completed work; inspect before modifying; preserve provenance.

Status: historical proposal; not evidence that the full runtime was implemented.

## 2026-11-25 — JARYAN Autonomous Engineering Runtime

Prior design material proposed:
- lifecycle Discovery → Specification → Architecture → Planning → Implementation → Validation → Delivery;
- independent reviewer;
- TEIR loop: Test → Evaluate → Identify Deviation → Correct → Retest → Re-evaluate;
- statuses PASS / FAIL / NOT RUN / BLOCKED;
- evidence collection and controlled execution;
- read-only reviewer;
- proposed MCP operation `collect_evidence`;
- proposed reports under `reports/test-results/security/evidence/`;
- CLI concepts `test`, `review`, `audit`, `report`.

Status: proposals, not implementation evidence.

## 2026-12-18 — JARYAN RealityProbe initial ChatGPT extension

Prior conversation specified a ChatGPT-targeted, unusual but simple, modular, testable MVP. The resulting prior assistant record described:
- evidence-first claim falsification;
- extraction of claims and separation of evidence from hypotheses;
- contradictory evidence detection;
- initial states VERIFIED / CONTRADICTED / UNVERIFIED;
- Evidence Debt levels E0–E3;
- selection of the smallest decisive test;
- project-completion audit;
- read-only behavior.

A private plugin artifact was reported as created:
- plugin ID: `plugins_6b25bee46354819195d2d365d18bb3c4`;
- artifact name: `JARYAN_RealityProbe_0.1.0.zip`;
- manifest, Skill, examples and ZIP were reported PASS;
- operational test in the installed ChatGPT environment was NOT RUN;
- independent test execution and Git scanning were proposed for later.

This historical record does not independently verify the plugin artifact's current availability, contents, installation state or runtime behavior. The prior artifact is not silently treated as the same code as the EKTA reference MVP.

## 2026-12-19 — EKTA integration

This feature branch adds an EKTA engineering specification, historical provenance, machine-readable contract and a small local read-only reference implementation. The implementation status is limited to source presence until tests are executed in a controlled environment.

## User-originated requirements preserved

- RealityProbe must verify actual state rather than repeat agent claims.
- Distinguish declared, observed and verified state.
- No PASS without evidence.
- Keep the verifier independent from the producer.
- Preserve historical context and evidence debt.
- Local-first, modular and testable implementation.
- No merge or publication without explicit authorization.

## Known retrieval limitation

This historical consolidation reflects the prior conversation summaries available to this task. It is not a complete export of every message in every historical chat. Additional source artifacts can be appended with their exact provenance when recovered.


## 2026-12-11 — JARYAN AI Web & Repository Automation Runtime

A prior Library artifact, `JARYAN_AI_Web_Repository_Automation_Runtime_Spec_0.1.0.md`, defines an adjacent JARYAN runtime that inspects websites and repositories, records source URL, retrieval time, content hash, excerpt/capture reference, method and limitations, and keeps original evidence separate from model summaries. Its Git adapter is read-only by default; repository writes, commits, pushes, PR creation, merging, release and deployment require explicit approval.

This is a related runtime specification, not a prior RealityProbe implementation. RealityProbe specializes the claim/check/observation/verdict loop and may later integrate as its verification subsystem. The broader browser/repository automation runtime remains a separate JARYAN workstream.

## EKTA canonical traceability discovered during repository integration

The repository already contains `docs/TRACEABILITY_MODEL.md`, `schemas/claim.schema.json`, `schemas/evidence.schema.json`, `schemas/traceability-link.schema.json` and `tools/validate_traceability.py`. These are canonical authorities for durable EKTA claims, evidence events and traceability links.

An initial RealityProbe draft briefly introduced separate claim/evidence schemas. That draft was superseded on this feature branch: the old `realityprobe-evidence.schema.json` path is now a deprecated compatibility reference, and the active runtime observation contract is `realityprobe-observation.schema.json`. Runtime observations remain non-canonical until a governed promotion process maps them to EKTA's existing evidence contract and collision-checked identifier namespace.


## Target execution environment — Termux compatibility context

A prior user-provided device audit (2026-11-25) reported ARM64 Android/Termux with Python 3.13.13 and Git 2.54.0. The reference MVP intentionally uses the Python standard library and local Git commands to minimize installation and network requirements. This is a target compatibility profile only: no execution on the user's phone, no Termux installation and no device-level validation occurred during this repository change.
