# Requirements and Acceptance Criteria

**Document ID:** EKTA-JRP-REQ-0001  
**Version:** 0.1.0  
**Status:** PROPOSED / MVP scope defined

## Functional requirements

| ID | Requirement | Acceptance evidence |
|---|---|---|
| JRP-F-001 | Accept a structured claim with stable ID and bounded scope | Valid manifest parses; invalid manifest is rejected |
| JRP-F-002 | Bind claim to subject, revision and environment | Verdict includes the supplied scope |
| JRP-F-003 | Collect filesystem observations without modifying target | Evidence records paths, types and SHA-256 digests |
| JRP-F-004 | Inspect Git state when target is a Git repository | Branch, HEAD and dirty-state observations recorded |
| JRP-F-005 | Distinguish check result from overall verdict | Verdict follows protocol mapping |
| JRP-F-006 | Preserve evidence provenance | Each evidence item includes method, timestamp, source and digest |
| JRP-F-007 | Emit machine-readable JSON | Stable output schema and deterministic field names |
| JRP-F-008 | Record limitations and unexecuted checks | NOT_RUN / BLOCKED / INCONCLUSIVE remain explicit |
| JRP-F-009 | Never infer success from missing evidence | Insufficient evidence cannot produce VERIFIED |
| JRP-F-010 | Keep MVP read-only | No write, install, network, shell-command or delete operation |

## Non-functional requirements

- Local-first; no network dependency in the MVP.
- Python standard library only for the reference MVP.
- Explicit target root; no implicit home-directory or whole-device scan.
- Bounded traversal and safe path handling.
- Evidence digest uses SHA-256; digest is integrity metadata, not proof of truth.
- Human-readable Markdown reports may be added without changing the JSON contract.
- Reproducibility requires pinning claim manifest, tool version, target revision and environment.

## Acceptance criteria

A 0.1.0 candidate is acceptable only when:
1. A valid claim manifest can be parsed, with every acceptance criterion mapped to a supported check/assertion pair.
2. Invalid or missing required fields are rejected.
3. Filesystem probe stays within the configured target root.
4. Git probe records available repository metadata or explicitly reports NOT_RUN.
5. No test is marked PASS unless it was actually executed and its criterion evaluated.
6. Evidence items contain source, method, timestamp and digest where applicable.
7. Overall verdict follows the defined aggregation rules.
8. Current CLI tests cover verified, failed, partial and unverified aggregation plus invalid manifest rejection; BLOCKED probe production and INCONCLUSIVE conflict resolution remain future acceptance work.
9. No target files are modified by probe execution.
10. Validation output and exact revision are recorded.

## Explicitly out of scope for 0.1.0

- Arbitrary command execution and plugin loading.
- Remote GitHub/GitLab access.
- LLM-based semantic claim adjudication.
- Cryptographic signing or tamper-proof external transparency log.
- Hardware probes and physical measurement.
- CI policy enforcement and release blocking.
- Multi-agent orchestration UI.

## Evidence debt

The E0–E3 scale below is a provisional RealityProbe operational scale. It is not part of EKTA's canonical Claim/Evidence schemas and must not be presented as a repository-wide canonical status model without a separate governance decision.

Evidence Debt records the gap between a claim's required proof and currently available evidence:

| Level | Meaning |
|---|---|
| E0 | No evidence requirement or claim not yet normalized |
| E1 | Evidence identified but not collected |
| E2 | Evidence collected but incomplete, stale or not independently checked |
| E3 | Required verification evidence absent, contradictory or invalid |

Debt level is a prioritization signal, not a confidence percentage. The mapping from claim type to required evidence must be explicit.


## 0.2.0 integration acceptance boundary

The 0.2.0 consolidation includes a local stdio MCP adapter and a ChatGPT skill source package. The MCP adapter must reject symlinked claim/target paths, enforce the claim-file size limit, require an explicit existing target directory and delegate only to the bounded read-only CLI. The ChatGPT skill must not claim local-device or MCP access unless a real local MCP client connection is configured and exercised. Live ChatGPT session acceptance remains a separate test.
