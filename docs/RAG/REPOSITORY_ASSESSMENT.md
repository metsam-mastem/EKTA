# EKTA Repository Intelligence Assessment

**Status:** IMPLEMENTED — metadata assessment utility and scheduled/manual workflow.
**Input:** `docs/RAG/SOURCE_REGISTER.csv`.
**Output:** Timestamped JSON/CSV snapshots and a run manifest.

## What is measured

For each registered GitHub repository, the assessor captures the upstream API's reported repository size (KB), stars, forks, watchers, open issues, primary language, topics, archive/disabled state, created/updated/pushed timestamps, and license SPDX/name when GitHub exposes them.

It also preserves EKTA's own category, role, disposition and intended-use description from the source register. It does not infer a project's actual production usage from stars or forks.

## Evaluation dimensions

- **Footprint:** upstream GitHub repository size, in KB. This is GitHub's repository-size estimate, not a complete clone size; LFS objects, submodules, release assets and external dependencies may be excluded.
- **Maintenance:** recency of the latest push plus archived/disabled flags.
- **Ecosystem signal:** star-count band. Stars and forks are popularity/discovery signals only.
- **License clarity:** SPDX value returned by GitHub. A permissive SPDX label is not a legal compatibility decision; review license text, notices, dependencies, assets, model/data terms and intended distribution.
- **EKTA fit:** initial disposition-based triage signal, not proof of technical compatibility.
- **Triage score:** weighted 0–100 heuristic used only to prioritize human review. Category position is a relative ordering inside the source-register category, not an industry ranking.

## Score model

`triage_score = 20 × (0.30×fit + 0.25×maintenance + 0.15×ecosystem + 0.20×license + 0.10×footprint)`

Each input is a 0–5 band. Missing evidence is represented as zero or UNKNOWN, never silently treated as a pass. Scores must not be used as automatic merge, installation, security or procurement decisions.

## License review states

- `REVIEW_TERMS_AND_NOTICES`: SPDX is reported but full terms and notices still need review.
- `COMPATIBILITY_REVIEW_REQUIRED`: copyleft or source-available terms need context-specific compatibility review.
- `MANUAL_LICENSE_REVIEW_REQUIRED`: no usable SPDX signal or an unrecognized identifier.
- `UNKNOWN`: metadata fetch failed; no license conclusion is possible.

## Run

```bash
GITHUB_TOKEN=... python tools/repository_harvester/assess.py
```

The token is optional for public repositories but improves API limits. Never commit it. Use `--limit 5` for a small smoke run. Each run creates a new timestamped output directory and does not overwrite previous snapshots.

## Explicit non-goals

This tool does not clone, mirror, install, build or execute upstream code; does not fetch LFS, submodules, release assets or dependency trees; does not verify source integrity or security; and does not declare any candidate approved. Those require a separate pinned-revision, license-aware, isolated acquisition and verification stage.

## Next gates

1. Run the assessor against all register entries and inspect failures.
2. Review exact license files and all non-code assets for shortlisted projects.
3. Pin candidate revisions and inspect dependency manifests/SBOM in an isolated environment.
4. Benchmark capabilities, resource usage and offline behavior against EKTA acceptance criteria.
5. Only then create a source acquisition manifest and mirror approved repositories.
