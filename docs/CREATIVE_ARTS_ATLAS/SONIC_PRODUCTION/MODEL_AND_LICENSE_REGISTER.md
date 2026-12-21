# EKTA Music — Open Model and Source License Register

**Document ID:** EKTA-MUSIC-MODELS-0001  
**Revision:** 0.1.0  
**Status:** RESEARCH BASELINE — candidate, not pre-approved

## 1. Admission policy

This register is a candidate list, not a statement that all projects are safe for commercial redistribution. Before a model is enabled, verify the exact repository revision, model card, weight license, training-data statement, runtime dependencies, platform support and current restrictions.

Separate the following:
1. Source-code license.
2. Model-weight license.
3. Dataset license and provenance.
4. Runtime dependency licenses.
5. Output-use terms and any attribution requirements.

A permissive code license does not make model weights permissive.

## 2. Candidate engines

| Candidate | Role | Initial disposition | Key caveat |
|---|---|---|---|
| ACE-Step / ACE-Step 1.5 | Text/lyrics-to-music generation | Priority research candidate | Verify exact code and checkpoint terms independently |
| AudioCraft / MusicGen | Text-conditioned music generation and audio research | Research / non-commercial checkpoint path | MusicGen weights have been published under CC-BY-NC 4.0; do not treat as commercial-ready |
| Stable Audio Tools | Conditional audio generation and training toolkit | Research candidate | Check each checkpoint's own license and model card |
| Demucs | Music source separation | Priority DSP/model candidate | Verify implementation and pretrained weight terms |
| FFmpeg | Decode, encode, filter and media processing | Core utility candidate | Build configuration and codec patents may matter by jurisdiction |
| librosa | Audio analysis and feature extraction | Core utility candidate | Check dependency tree and performance |
| pretty_midi / mido | MIDI reading and writing | Core utility candidates | Confirm license and compatibility |
| FluidSynth | Software synthesis | Optional synthesis backend | SoundFont license is separate from synthesizer license |

## 3. Source-of-truth links

- ACE-Step: https://github.com/ACE-Step/ACE-Step
- ACE-Step 1.5: https://github.com/ACE-Step/ACE-Step-1.5
- AudioCraft: https://github.com/facebookresearch/audiocraft
- MusicGen model card: https://huggingface.co/facebook/musicgen-medium
- Stable Audio Tools: https://github.com/Stability-AI/stable-audio-tools
- Demucs: https://github.com/facebookresearch/demucs
- FFmpeg: https://ffmpeg.org/
- librosa: https://github.com/librosa/librosa
- pretty_midi: https://github.com/craffel/pretty-midi
- mido: https://github.com/mido/mido
- FluidSynth: https://github.com/FluidSynth/fluidsynth

## 4. Model admission record

Each candidate must have a machine-readable record with:
- `model_id`, `publisher`, `repository_url`, immutable revision/commit.
- `weights_uri`, exact filenames, byte sizes and SHA-256.
- `code_license_spdx`, `weights_license_spdx`, `dataset_license_status`.
- `commercial_use`: `allowed`, `prohibited`, `conditional`, `unknown`.
- `redistribution`, `derivative_training`, `attribution`, `geographic_or_field_restrictions`.
- Python/runtime requirements, supported OS, accelerator, VRAM/RAM and disk estimate.
- Safety/consent notes, known limitations, evaluation evidence and review date.
- Decision: `APPROVED_LOCAL`, `RESEARCH_ONLY`, `BLOCKED` or `REJECTED`.

## 5. Download and integrity policy

- Never download model weights in CI by default.
- Use an explicit acquisition manifest with pinned revision and expected hashes.
- Download into a staging directory; verify size and checksum before promotion.
- Store license text and model card snapshot alongside the model manifest.
- Avoid Git LFS for very large weights unless there is a specific repository policy and cost review.
- Keep source code, small fixtures and manifests in Git; keep large weights in external local model storage or a separately managed artifact store.
- Do not use a model with missing or ambiguous terms in a commercial distribution build.

## 6. Model routing policy

The router considers: task capability, model readiness, license state, memory estimate, accelerator compatibility, latency target and quality benchmark.

A model that is not installed or not approved is not selected. No cloud fallback exists in the configured baseline.

## 7. Review checklist

- [ ] Repository and exact revision verified.
- [ ] Code license recorded.
- [ ] Weight license recorded from the actual checkpoint.
- [ ] Dataset and output terms reviewed.
- [ ] Dependencies scanned.
- [ ] Runtime requirements measured.
- [ ] Hashes verified.
- [ ] Offline load tested.
- [ ] Quality benchmark completed.
- [ ] Commercial distribution decision documented.

## 8. Known research risks

- Model repositories can change after initial review.
- A repository may host checkpoints with different terms.
- Model output quality is not equivalent to rights clearance.
- GPU memory claims from model authors are not a substitute for EKTA measurements.
- Training-data transparency is often incomplete.
- Some pipelines require downloading multiple encoders, tokenizers or auxiliary models; count all payloads, not only the main checkpoint.
