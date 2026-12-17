# SOURCE Acquisition Policy

- Trigger: manual `workflow_dispatch` only; no scheduled or push-triggered bulk download.
- Limits: max 20 repositories/run; default 10; sequential downloads; default total 2 GiB and per-repository 500 MiB.
- Resolve moving default branch to immutable commit SHA before downloading.
- Honor `Retry-After`, `X-RateLimit-Reset` and exponential backoff; stop on persistent 403/429.
- Use built-in `GITHUB_TOKEN` with `contents: read`; public repositories need no PAT.
- No Git writes, release creation, issue creation, stars/forks or bulk commits.
- Archives are temporary Actions artifacts (7-day retention), not a permanent source mirror. Export approved archives to a user-controlled external cache.
- Do not commit raw archives, model weights, datasets or build products to normal Git history.
- GitHub's declared SPDX license is preliminary only. Missing/custom/compound licenses remain UNVERIFIED. Third-party components may have distinct terms.
- FFmpeg build flags can activate GPL components; KiCad contains GPL-3.0-or-later code and third-party exceptions; FreeCAD source and documentation have different terms.
- Model weights, tokenizer, datasets, fonts, media, logos and hosted APIs require separate review. Preserve LICENSE/COPYING/NOTICE/AUTHORS before source vendoring.
- Only allowlisted public repositories; treat metadata and archive contents as untrusted. Never extract, install, build, import or execute during acquisition.
- ARM64 Android/Termux differs from x86_64 Linux/Windows; CUDA, ROCm, oneAPI, Metal, Vulkan and Android NNAPI/QNN are separate backend profiles.
- An archive alone is not offline-ready. Require pinned dependencies, runtime, models/data, licenses, configuration and a successful no-network workload test.
- Record successes, skips and failures. Do not retry whole batches blindly. Oversized sources are explicitly skipped.
