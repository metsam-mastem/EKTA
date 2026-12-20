# UCAP Vertical Slice — AI Animation Studio for Everyone

**Slice ID:** EKTA-UCAP-VS-001  
**Status:** PROPOSED — acceptance contract  
**Target:** Browser/PWA first; local-first, cloud-optional

## User story

A first-time creator with no programming experience asks: “Create a 15-second animation of a small robot walking through a forest and finding a flower.”

The creator can complete the task through guided choices or plain-language revisions, inspect the result and export it without needing to understand source code, codecs or animation terminology.

## Scope

Included:
- text prompt intake and guided style/output choices;
- structured brief and scene/shot breakdown;
- capability resolution against existing EKTA registries;
- cost/resource and locality disclosure;
- stage plan and progress reporting;
- project manifest and asset provenance;
- preview and bounded conversational revisions;
- media integrity and duration checks;
- export MP4 and native/editable project where the selected engine supports it.

Excluded from the first slice:
- unrestricted text-to-video generation;
- arbitrary generated-code execution;
- automatic public publishing;
- payments or paid-provider fallback without explicit approval;
- voice/likeness cloning;
- full multi-engine timeline editor;
- user account or social/community features.

## Execution stages

| Stage | Input | Output | Gate |
|---|---|---|---|
| Intake | User goal and optional reference assets | Typed task request | Schema and upload checks |
| Brief | Task request | Style, duration, audience, constraints | User can edit; assumptions visible |
| Plan | Brief | Scene list, assets and timing | Required fields resolved |
| Resolve | Plan and target profile | Canonical capabilities and adapters | IDs resolve; unknowns marked |
| Preflight | Adapters, hardware, locality and budget | Feasibility and cost estimate | Hard constraints pass; approval obtained |
| Generate | Approved plan | Scene assets and project manifest | Isolated execution and provenance |
| Preview | Project | Reviewable preview | User can accept or request revision |
| Revise | User correction | Minimal structured patch | Preserve accepted assets; bounded retries |
| Verify | Final project | Validation report | Duration, media integrity, rights and export checks |
| Deliver | Verified output | MP4 + editable project where supported | Artifact references and checksums recorded |

## Acceptance criteria

1. A user can start from an example or plain-language request.
2. No programming knowledge is required for the guided path.
3. The workflow asks no non-blocking questions before producing a first draft.
4. Every stage and its state are visible in plain language.
5. Remote processing is disclosed and disabled unless the applicable policy and user consent permit it.
6. Cost and resource estimates are shown before costly execution and marked as estimates.
7. User can cancel; completed work is retained and partial state is reported.
8. A revision changes only the intended scene/asset where technically possible.
9. Exported media passes independent probe/integrity checks.
10. Editable project and source lineage are retained where supported.
11. Keyboard, touch, screen-reader, captions and reduced-motion paths are tested.
12. The system never labels a mocked or placeholder render as generated output.

## Measurement plan

Record, with consent and privacy minimization:
- time to first preview;
- task completion and export success;
- number of blocking questions and revision turns;
- user intervention required;
- output quality rubric and user satisfaction;
- local/remote resource use and actual provider cost;
- accessibility task completion by relevant assistive-technology cohorts.

No target values are asserted before baseline measurement. User testing, accessibility audit, cost benchmark and real generation remain NOT RUN.

## Initial implementation sequence

1. Read and reuse `docs/MEDIA_MOTION_FOUNDRY/` contracts, CLI and tests.
2. Implement a read-only intent-to-plan adapter using a pinned schema and fixture.
3. Resolve references against canonical capability registries; no model-generated executable commands.
4. Add a Studio guided intake and preview surface.
5. Connect only one verified renderer adapter; preserve local-only mode.
6. Run fixture tests, adapter tests, real local render and usability tests as separate evidence gates.
