# VIDE — Visual Intelligence & Design Engineering

Version: 0.2.0  
Scope: Universal design and media domains  
Execution: Hybrid (local-first + optional remote providers)

VIDE converts permitted references and user-provided assets into traceable, structured design knowledge. Its primary objective is to extract reusable principles, design systems and evidence-backed rules—not to build an uncontrolled media dump.

## Crawler fabric

VIDE uses a multi-engine architecture:

- **Crawl4AI:** primary web extraction engine; Markdown, structured extraction, deep crawling, URL discovery and multimodal asset metadata.
- **Crawlee for Python:** bounded browser/HTTP crawling worker with persistent request queue, retries, same-host traversal and Playwright support.
- **Firecrawl:** retained compatibility adapter and fallback for single-page scrape; no upstream source is vendored.

See [Crawler Fabric](CRAWLER_FABRIC.md).

EKTA's existing Content Intelligence Engine (CIE) already defines Crawl4AI as its default URL parser route. VIDE consumes CIE/SOURCE records and reuses the existing source, evidence, runtime and orchestration authorities. It does not create a second canonical source registry, scheduler, job ledger or knowledge graph.

## Current implementation

- Local CLI: source registration, Firecrawl-compatible map/scrape, SQLite evidence and notes, deterministic text features.
- Crawler gateway: Crawl4AI primary, Firecrawl single-page fallback, explicit domain allowlist and non-retryable denial handling.
- Crawlee worker: optional Python Playwright worker with bounded page/depth limits, robots.txt respect, same-hostname traversal and no stealth/proxy/session reuse.
- Deployment template: loopback-only Crawl4AI Docker Compose profile with authentication and container hardening.
- Tests: source and crawler policy contracts.

## Not yet production-verified

- Live Crawl4AI/Crawlee service deployment and browser binaries.
- DNS-pinned egress enforcement and redirect revalidation at network layer.
- Persistent job dispatch through EKTA's canonical execution authority.
- Image/video/audio perception models, OCR, embeddings and design-rule compiler.
- Provider OAuth/API connectors for Pinterest, Dribbble, Freepik/Magnific, Figma, Adobe and Unsplash.
- Figma/Adobe write-back, production UI and distributed workers.

A registry entry, adapter or deployment template is not proof of an operational integration. Each item must pass its own tests and runtime evidence gate.

## Quick start

Core CLI (standard library only):

```bash
python systems/VIDE/runtime/vide.py --db .vide/vide.sqlite init
python systems/VIDE/runtime/vide.py --db .vide/vide.sqlite add-url https://example.com
```

Optional crawler engines:

```bash
python -m pip install -r systems/VIDE/requirements-crawlers.txt
playwright install chromium
```

Start Crawl4AI locally (configure the secret first):

```bash
cp systems/VIDE/deployment/crawl4ai.env.example systems/VIDE/deployment/crawl4ai.env
# Replace the example secret; never commit crawl4ai.env.
docker compose -f systems/VIDE/deployment/crawl4ai-compose.yml up -d
```

Run the Crawlee worker:

```bash
python systems/VIDE/runtime/crawlee_worker.py https://example.com --mode http --max-pages 20 --max-depth 1\n# Use a browser only for JavaScript-rendered pages:\npython systems/VIDE/runtime/crawlee_worker.py https://example.com --mode browser --max-pages 20 --max-depth 1
```

## Source access

Use official APIs, authorized exports, user-provided files or permitted public pages. Respect source terms, robots directives, rate limits, privacy, copyright and license restrictions. No authentication bypass, paywall/DRM circumvention, CAPTCHA defeat, private-account scraping or anti-bot evasion. Do not train models on third-party assets without documented rights.

## Repository integration

VIDE is an additive capability under `systems/VIDE/`. It must bind to EKTA's existing SOURCE, CIE, ICI, processing engine, Plugin Orchestration, evidence/provenance, asset registry and runtime interfaces. No duplicate control plane is permitted.

## Status vocabulary

PASS / FAIL / NOT RUN / BLOCKED only. Current branch validation is pending CI.
