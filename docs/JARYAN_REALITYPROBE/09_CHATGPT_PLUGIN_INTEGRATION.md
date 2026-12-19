# ChatGPT Skill Integration

**Version:** 0.1.1  
**Status:** Plugin created and updated privately; live operational acceptance NOT_RUN.

## Purpose

The ChatGPT skill is a conversational verification interface for JARYAN RealityProbe. It extracts and normalizes claims, defines acceptance criteria, separates observations from assertions, assesses evidence gaps and recommends the smallest decisive probe.

## Release identity

- Plugin ID: `plugins_6b25bee46354819195d2d365d18bb3c4`
- Release ID: `splugrel_6b25ff2b23d481918fa3ca668885dabe`
- Version: `0.1.1`
- Visibility: PRIVATE
- Source: `integrations/chatgpt/realityprobe/`

## Relationship to the local reference implementation

The local CLI at `tools/realityprobe/` performs bounded, read-only filesystem metadata and Git observations and emits run-scoped JSON evidence. The ChatGPT skill does not automatically invoke that CLI, inspect local files, execute tests or fetch arbitrary source references. These are separate execution surfaces.

A local MCP adapter now exists at `tools/realityprobe/mcp_server.py` and exposes the bounded `assess_local_claim(claim_file, target_root)` tool over stdio. It delegates to the existing in-process CLI functions and preserves the local execution boundary. It is not automatically connected to the ChatGPT skill plugin; a local MCP-capable host and explicit client configuration are still required.

The adapter must preserve:
- explicit target scope and revision;
- run-scoped evidence IDs and provenance;
- READ_ONLY default;
- capability allowlists;
- approval gates for all mutations;
- no fabricated PASS or VERIFIED states.

## Status semantics

RealityProbe check statuses and claim verdicts are distinct. EKTA canonical Claim lifecycle statuses remain governed by `docs/TRACEABILITY_MODEL.md`. The provisional RealityProbe Evidence Debt scale is defined in `02_REQUIREMENTS_AND_ACCEPTANCE.md`; it is not part of EKTA's canonical Claim/Evidence schemas.

## Validation boundary

The plugin was updated through Plugin Creator and its manifest/skill files were read back for verification. A live ChatGPT user-session acceptance test was NOT_RUN. This does not establish production readiness or runtime integration.
