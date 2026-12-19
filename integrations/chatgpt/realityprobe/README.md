# JARYAN RealityProbe — ChatGPT Integration

**Version:** 0.1.1  
**Plugin ID:** `plugins_6b25bee46354819195d2d365d18bb3c4`  
**Release ID:** `splugrel_6b25ff2b23d481918fa3ca668885dabe`  
**Discoverability:** PRIVATE

This package contains the exact source for the private ChatGPT skill plugin. It is a conversational verification interface over the EKTA RealityProbe contracts.

## Install/use

Open the private plugin in ChatGPT: https://chatgpt.com/plugins/plugins_6b25bee46354819195d2d365d18bb3c4

Suggested requests:
- RealityProbe this project status report.
- Map each completion claim to its acceptance criterion and evidence.
- Separate claim verdicts from check statuses.
- Identify Evidence Debt and the minimum decisive probe.

## Contract compatibility

- Check statuses: PASS / FAIL / NOT_RUN / BLOCKED.
- Claim verdicts: VERIFIED / CONTRADICTED / PARTIAL / UNVERIFIED / INCONCLUSIVE / BLOCKED.
- Evidence Debt: E0–E3 as defined in `docs/JARYAN_REALITYPROBE/02_REQUIREMENTS_AND_ACCEPTANCE.md`.
- Canonical EKTA Claim/Evidence lifecycle statuses remain governed by `docs/TRACEABILITY_MODEL.md`; they are not replaced by RealityProbe verdicts.

## Execution boundary

This plugin is skill-based and read-only. It does not automatically invoke `tools/realityprobe/cli.py`, inspect local files or Git repositories, execute tests, fetch arbitrary URLs, or mutate EKTA. The local CLI and the ChatGPT skill are separate execution surfaces. Evidence must be supplied in the conversation or retrieved through separately available and authorized tools.

## Source layout

- `plugin.json`: plugin manifest.
- `SKILL.md`: complete skill behavior.
- `examples/`: illustrative input/output.
- `tests/acceptance.md`: behavioral acceptance criteria.

The private ChatGPT plugin release and this Git source are separate artifacts; updating one does not automatically update the other.
