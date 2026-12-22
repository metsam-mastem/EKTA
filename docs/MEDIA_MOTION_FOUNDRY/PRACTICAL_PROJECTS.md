# Media Foundry — Practical Validation Projects

All projects are proposed acceptance fixtures. They become VALIDATED only after artifacts, logs, exact tool/model versions and review evidence are committed or linked.

## Project 01 — Living Still / Image-to-Motion
**Goal:** turn one user-owned illustration or portrait into a controlled 5–8 second shot.
- Inputs: one image, optional authorized driver video/audio, motion brief.
- Routes: (A) layer separation + depth/parallax + keyframes; (B) 2D rig; (C) local image-to-video model.
- Outputs: source-preserving project, image sequence/video, prompt and seed record, masks/depth, QC report.
- Tests: subject identity consistency, edge artifacts, temporal flicker, crop, frame rate, no unauthorized face/voice use.
- Fallback: deterministic parallax and keyframed transforms when generative model cannot run.

## Project 02 — 2D Character Micro-Animation
**Goal:** produce a character turnaround, expression sheet and 3-second idle/walk loop.
- Tools: Krita + OpenToonz or Synfig; optional Blender Grease Pencil.
- Outputs: layered source, model sheet, X-sheet/timing notes, PNG sequence, encoded preview.
- Tests: silhouette consistency, frame timing, loop seam, palette and export dimensions.

## Project 03 — Motion Identity Package
**Goal:** produce logo reveal, kinetic title, lower-third and end card.
- Tools: Inkscape + Blender or Kdenlive + FFmpeg.
- Outputs: editable SVG/native project, styleframes, easing/timing spec, transparent and opaque exports.
- Tests: legibility at target sizes, safe areas, frame-rate correctness, alpha handling and brand consistency.

## Project 04 — Short Film Vertical Slice
**Goal:** create a 30–60 second short from an original script.
- Stages: brief, script, breakdown, storyboard, shot list, 3–5 shots, edit, sound, title, captions, color, QC.
- Tools: Blender/Kdenlive, Krita/OpenToonz, Audacity/Ardour, FFmpeg; AI optional.
- Outputs: final master, native project files, script, storyboard, cue sheet, captions, rights register, provenance manifest.
- Tests: no missing media, audio sync, codec probe, caption timing, rights completeness and archive restore.

## Project 05 — VFX / Compositing Test
**Goal:** composite foreground, keyed/masked element, background and a tracked camera move.
- Tools: Blender compositor or Natron.
- Outputs: layered source, masks, tracking data, EXR/PNG sequence, final composite.
- Tests: edge quality, color management, frame alignment and reproducibility.

## Project 06 — Audio Story / Soundscape
**Goal:** create a 30-second soundscape with dialogue, ambience, Foley and music stems.
- Tools: Audacity / Ardour / Pure Data; local ASR/TTS only with rights and consent.
- Outputs: WAV master, stems, cue sheet, subtitle draft and loudness report.
- Tests: clipping, peak/loudness target, sync, channel layout and source licensing.

## Project 07 — Fully Offline Rebuild
**Goal:** reproduce a selected project from the offline bundle on a clean machine.
- Outputs: install log, checksum report, test render, dependency inventory and restore report.
- Tests: no network dependency after provisioning; identical source hashes; documented acceptable render variance.
