# Sonic Production Workflow

**Revision:** 0.1.0  
**Status:** PROPOSED — manual-operable procedure

## 1. Intake brief

Capture the following before generation:

- Objective and target audience.
- Placement: brand identity, video, game, app/device, ambient experience or standalone release.
- Target duration and delivery format.
- Mood, genre family, energy, tempo range and instrumentation.
- Vocal policy, language and supplied lyrics (if any).
- Structural events: intro, build, drop, verse, chorus, transition, outro or loop.
- Explicit exclusions and accessibility constraints.
- Intended commercial use, territory, distribution channel and deadline.
- Budget ceiling and whether paid generation is authorized.

Do not generate until the minimum brief is clear.

## 2. Convert brief into creative direction

Write a short direction containing:
1. One-sentence creative objective.
2. Emotional trajectory over time.
3. Sound palette and arrangement.
4. Structural plan.
5. Negative constraints (what must not appear).
6. Acceptance criteria.

Keep musical descriptors concrete. “Futuristic” alone is not sufficient; specify synthesis style, texture, rhythm, space, dynamics and arrangement.

## 3. Prepare the generation request

Use one of two modes:

- **Prompt mode:** best for a fast initial draft with a coherent natural-language description.
- **Composition-plan mode:** best when section order, lyrics, style changes and duration need more explicit control.

For ElevenLabs, use a current explicit model identifier such as `music_v2_5`. Do not rely on an implicit default because the official API reference currently documents `music_v1` as the default while its deprecation is scheduled for 2027-01-31.

For Audio Reference, use only a track that may lawfully be uploaded. It guides characteristics; it does not promise a faithful remix.

## 4. Paid-generation control

Before each external generation:
- Check the current provider/plugin balance and plan eligibility.
- Estimate the number of variants required.
- Set a maximum attempt count.
- Require explicit approval for a paid call.
- Do not automatically retry after insufficient credits or provider failure.

A generation request blocked by insufficient credits is `BLOCKED`, not `GENERATED`.

## 5. Review the output

### Creative review

Score each item from 1–5 and add a short evidence note:

| Criterion | Review question |
|---|---|
| Brief adherence | Does the result satisfy the actual brief? |
| Distinctiveness | Is the sonic identity recognizable rather than generic? |
| Emotional arc | Does the energy and mood evolve as intended? |
| Arrangement | Are sections balanced and transitions coherent? |
| Vocal/lyric quality | Are words intelligible and appropriate, if present? |
| Placement fit | Does it work in the target product or media context? |

### Technical audio review

Check:
- Duration and file integrity.
- Clipping, distortion, clicks and unwanted artifacts.
- Loudness consistency and headroom for the target delivery.
- Mono compatibility where relevant.
- Loop seam and transition continuity for interactive assets.
- Dialogue or effects masking for video/game use.
- Correct sample rate, channels and export format.

No universal loudness target is imposed here; select delivery targets by platform and production specification.

## 6. Revise

Classify defects before revising:
- Creative-direction mismatch → revise brief/prompt.
- Section-local defect → use section editing/inpainting if supported.
- Technical artifact → re-generate or process in a DAW with recorded settings.
- Rights uncertainty → stop release pending review.

Preserve each generation as a separate version. Never overwrite the original generated master.

## 7. Rights and release gate

Before public, client or commercial distribution:
- Review current provider terms and applicable plan rights.
- Confirm lyrics, references, samples and supplied materials are authorized.
- Record any required attribution or restrictions.
- Check client contract, territory, exclusivity and deliverable terms.
- Record the reviewer and decision.

Provider marketing language such as “commercial use” does not replace checking the exact terms applicable to the account, plan, asset and use.

## 8. Export and archive

Deliver:
- Approved master.
- Required delivery encodings.
- Prompt and composition plan.
- Provider/model metadata.
- Asset checksum and version.
- Review record and rights decision.
- Short usage note and known limitations.

## 9. Evidence handoff

For each asset, record status as one of:
- `PASS`: acceptance criteria met with evidence.
- `FAIL`: reviewed and failed one or more criteria.
- `NOT_RUN`: review not performed.
- `BLOCKED`: review or production prevented by a named constraint.

A generated audio file alone is not evidence that the whole production workflow passed.
