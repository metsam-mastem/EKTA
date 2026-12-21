# EKTA Music — Benchmark and Quality Assurance Protocol

**Document ID:** EKTA-MUSIC-BENCH-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED — baseline protocol for executable harness

## 1. Objective

Compare engines and workflows using repeatable tasks, fixed inputs, recorded hardware and explicit scoring. Do not rank models using a single cherry-picked generation.

## 2. Benchmark suites

| Suite | Test family | Metrics |
|---|---|---|
| B01 | Environment and reproducibility | install success, cold start, dependency integrity |
| B02 | Local/offline guarantees | zero network dependency, no cloud fallback, offline project operations |
| B03 | Resource footprint | peak RAM/VRAM, disk, CPU/GPU utilization |
| B04 | Generation performance | time-to-first-audio, total generation time, real-time factor |
| B05 | Audio integrity | sample rate, channels, clipping, silence, corrupt output |
| B06 | Musical structure | section order, duration, tempo consistency, loop boundary |
| B07 | Prompt adherence | blind human rubric for genre, mood, instrumentation, vocal policy |
| B08 | Vocal/lyric quality | intelligibility, lyric adherence, timing, language pronunciation |
| B09 | Separation | stem leakage, artifact severity, reconstruction error |
| B10 | Editing/DSP | deterministic output, loudness, true peak, transient and phase checks |
| B11 | MIDI | parse validity, note range, timing, tempo-map integrity |
| B12 | Project lifecycle | save/reopen, lineage, import/export, crash recovery |
| B13 | Security and licensing | secret scan, dependency scan, license gate, unsafe archive handling |
| B14 | Platform | PC, web-local and Android client contract tests |

## 3. Required test corpus

Create a small, rights-cleared, versioned corpus:
- Synthetic tones and impulses for DSP correctness.
- Public-domain or self-created short musical examples.
- User-recorded material only with explicit permission.
- MIDI fixtures covering tempo changes, polyphony and edge cases.
- Lyrics written for the test suite or public-domain text.
- Silence, clipped, noisy, mono, stereo, low sample-rate and malformed files.

Never add copyrighted commercial songs or unlicensed voice recordings to the repository benchmark corpus.

## 4. Measurement rules

Every run records:
- Benchmark ID and protocol revision.
- Git commit, OS, CPU, GPU, driver, RAM, VRAM and storage.
- Python/runtime/dependency versions.
- Model ID, checkpoint revision and SHA-256.
- Exact input fixture and configuration.
- Start/end timestamps, wall-clock time, peak memory and exit status.
- Output hashes and metric results.
- Human reviewer and rubric where subjective review is used.

Run at least three repeats for performance tests after one warm-up; report median and range. Separate cold-start from warm-run results.

## 5. Quality scoring

Prompt adherence and artistic quality are human-rated on a 1–5 anchored rubric. Technical metrics are reported separately. Do not collapse all results into one opaque score.

Suggested human dimensions:
- Brief adherence.
- Musical coherence.
- Arrangement development.
- Vocal intelligibility (when relevant).
- Production cleanliness.
- Distinctiveness and emotional fit.

Reviewers should be blinded to model identity where practical. Retain disagreement and comments rather than hiding them in an average.

## 6. Initial release gates

- No network access required for offline suite.
- No secrets in repository or logs.
- All artifact hashes verify.
- Project save/reopen and import/export pass.
- No invalid audio or MIDI output accepted silently.
- Model license state is explicit; unknown terms block commercial packaging.
- Performance is measured on named hardware; no generic "runs on any phone" claim.
- Failed tests remain visible and block the corresponding maturity label.

## 7. Test IDs

- EM-B01-001: local project creation without network.
- EM-B02-001: cloud fallback is disabled.
- EM-B03-001: missing model yields actionable error.
- EM-B04-001: model manifest checksum mismatch is rejected.
- EM-B05-001: audio probe identifies sample rate, channels and duration.
- EM-B06-001: malformed audio is rejected safely.
- EM-B07-001: DSP trim/fade operation is deterministic.
- EM-B08-001: MIDI round-trip preserves notes and tempo map.
- EM-B09-001: artifact lineage links derivative to parent.
- EM-B10-001: export manifest contains checksums.
- EM-B11-001: archive traversal attempt is rejected.
- EM-B12-001: benchmark run records hardware and model provenance.

## 8. Reporting template

Each report includes scope, environment, commit, test list, pass/fail/blocked/not-run counts, measurements, deviations, evidence paths, known limitations and reviewer sign-off.
