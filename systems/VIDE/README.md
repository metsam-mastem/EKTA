# VIDE — Visual Intelligence & Design Engineering

Version: 0.1.0  
Scope: Universal design and media domains  
Execution: Hybrid (local-first + optional remote providers)

VIDE is an EKTA capability for converting permitted web references and user-supplied assets into traceable, structured design knowledge. It is not a bulk image downloader and does not train foundation models on third-party assets.

## v0.1 implementation boundary

- Functional: URL registration, Firecrawl-compatible scrape/map adapter, normalized JSONL evidence records, deterministic text feature extraction, SQLite note store, CLI, unit tests.
- Extension interfaces: image/video/audio perception, embedding, LLM synthesis, design-rule extraction, evaluation and generation.
- Not claimed implemented: production visual model inference, video frame extraction, provider OAuth/API connectors, autonomous model training, distributed queue workers, UI, Figma write-back.
- Remote sources must be accessed through official APIs or permitted public pages. Respect source terms, robots directives, rate limits, privacy, copyright and credentials. Never bypass login, DRM, paywalls or access controls.

## Quick start

```bash
python systems/VIDE/runtime/vide.py --help
python systems/VIDE/runtime/vide.py init --db .vide/vide.sqlite
python systems/VIDE/runtime/vide.py add-url https://example.com --db .vide/vide.sqlite
```

For Firecrawl-compatible scrape/map, set `FIRECRAWL_API_URL` (default: `http://localhost:3002`) and optionally `FIRECRAWL_API_KEY`. Example:

```bash
python systems/VIDE/runtime/vide.py scrape https://example.com --db .vide/vide.sqlite
```

Cloud endpoints and API keys are opt-in. Local-only metadata and note operations do not require a key.

## Repository integration

VIDE is additive and isolated under `systems/VIDE/`. It is designed to connect through EKTA's existing runtime, orchestration, asset/resource registry, evidence/provenance and delivery authorities. It must not create parallel canonical registries.

## Status vocabulary

- PASS: test or operation completed with evidence.
- FAIL: executed and failed.
- NOT RUN: not executed.
- BLOCKED: cannot proceed due to missing access, configuration or approval.

Current status: initial scaffold; local unit tests are provided but have not yet been executed in GitHub Actions.
