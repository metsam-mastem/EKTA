# ChatGPT Plugin Integration Record

- Product: JARYAN RealityProbe
- Plugin version: 0.1.1
- Plugin ID: `plugins_6b25bee46354819195d2d365d18bb3c4`
- Plugin release: `splugrel_6b25ff2b23d481918fa3ca668885dabe`
- Scope: USER / PRIVATE
- Source path: `integrations/chatgpt/realityprobe/`
- Canonical engineering specification: `docs/JARYAN_REALITYPROBE/`
- Local reference implementation: `tools/realityprobe/`
- Check status vocabulary: PASS / FAIL / NOT_RUN / BLOCKED
- Claim verdict vocabulary: VERIFIED / CONTRADICTED / PARTIAL / UNVERIFIED / INCONCLUSIVE / BLOCKED
- Evidence Debt: E0–E3 per the JARYAN RealityProbe requirements.
- Plugin operational acceptance: NOT_RUN.
- Local CLI test suite: NOT_RUN against this integration branch; prior branch record still governs until rerun.
- MCP integration: NOT IMPLEMENTED.
- Repository writes from plugin: NOT ALLOWED.
- Merge to main: NOT AUTHORIZED / NOT PERFORMED.

The ChatGPT skill is a read-only conversational interface. It does not automatically call the local CLI or access repository files. A future adapter must use explicit capability grants, provenance-preserving evidence records and approval-gated actions.
