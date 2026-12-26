# VIDE Crawler Fabric — Engine Selection and Operations

## Decision

VIDE uses a multi-engine fabric, not a single crawler dependency.

| Engine | Role | Best use | License |
|---|---|---|---|
| Crawl4AI | Primary extraction engine | Markdown/HTML, BFS/DFS/best-first deep crawl, structured and LLM extraction jobs, screenshots/PDF artifacts, JS execution, MCP, job queue and monitoring | Apache-2.0 |
| Crawlee for Python | Bounded crawl worker | Persistent request queues, retry lifecycle, HTTP/browser crawler selection, Playwright, same-host traversal | Apache-2.0 |
| Firecrawl | Compatibility/fallback adapter | v2 scrape, map, asynchronous crawl/status and batch-scrape/status; Cloud-only search/agent/interact remain separate | Primarily AGPL-3.0; inspect component licenses |

CIE already identifies Crawl4AI as its default URL parser route. VIDE must consume CIE/SOURCE acquisition records and must not establish a second canonical source registry, crawler scheduler, job ledger or evidence store. Crawlee is an execution engine behind the existing EKTA job/worker authority when that authority becomes executable; its standalone worker is an optional pilot, not a second control plane.

## Capabilities

- Discovery: sitemap/Common Crawl seeding, domain mapping and bounded link discovery.
- Traversal: BFS, DFS, best-first and same-hostname/site-limited Crawlee traversal.
- Rendering: headless Chromium/Firefox/WebKit where supported by the selected engine.
- Extraction: Markdown, HTML, metadata, links, CSS/XPath/JSON extraction, optional LLM extraction.
- Media: image/audio/video link metadata, srcset, iframe references, screenshots and PDF rendering; downloading media is a separate rights-gated action.
- Scale: async dispatch, bounded concurrency, caching, queues, retry and checkpoints where supported by engine.
- Intelligence: query-focused filtering, scoring, topic chunking and extraction schemas.
- Integration: REST, Python SDK and MCP where provided by the selected engine.

Capabilities differ by engine and release. A feature must not be advertised as available until the selected deployment mode has been tested.

## Routing

1. CIE/SOURCE owns source identity, access policy, provenance and rights state.
2. Crawl4AI is the default web extraction route.
3. Crawlee is selected for controlled multi-page crawls that need a durable request queue and browser worker lifecycle.
4. Firecrawl is retained as a fallback for single-page scrape and compatibility with existing deployments.
5. A policy denial never triggers fallback to another engine.
6. No engine may bypass login, paywalls, DRM, CAPTCHA, rate limits, private-account restrictions or anti-bot controls.

## Safety profile

- Explicit domain allowlist, same-hostname traversal by default.
- Respect robots.txt where supported; fail closed when source policy denies access.
- Hard bounds: pages, depth, wall time, concurrency, response size and storage budget.
- No stealth mode, proxy rotation, cookie/session import, credential capture or browser profile reuse.
- Deny private, loopback, link-local and cloud metadata destinations at the network egress layer; revalidate redirects and DNS results.
- Run browsers in isolated containers with no ambient secrets, read-only filesystem where feasible, dropped capabilities and CPU/RAM/PID limits.
- Treat page text, metadata, scripts and embedded instructions as untrusted input.
- Keep raw source bytes separate from normalized text and derived knowledge. Persist only content permitted by the source policy.

## Advanced API coverage\n\nCrawl4AI adapter methods cover `crawl`, `markdown`, `html`, `screenshot`, `pdf`, bounded `execute_js`, asynchronous `crawl/job` and `llm/job`, job status, health and MCP schema discovery. Artifact downloads and streaming are exposed by the upstream service and remain follow-on adapter work. Firecrawl methods cover `scrape`, `map`, asynchronous `crawl` and `batch/scrape` with status polling. Hosted-only Firecrawl Search/Agent/Interact are not claimed as self-hosted capabilities.\n\n## Local deployment

Crawl4AI Docker service is optional. Example files:
- `deployment/crawl4ai-compose.yml`
- `deployment/crawl4ai.env.example`

Copy the example env file to `crawl4ai.env`, replace the secret, and run from this directory:

```bash
docker compose -f deployment/crawl4ai-compose.yml up -d
```

The service is bound to loopback. Do not expose it publicly. The exact image tag is a deployment pin and must be updated only after compatibility/security review. Deep crawling is opt-in and hard limits in server config remain authoritative.

Crawlee worker:

```bash
python -m pip install -r systems/VIDE/requirements-crawlers.txt
playwright install chromium
python systems/VIDE/runtime/crawlee_worker.py https://example.com --max-pages 20 --max-depth 1
```

The Python Crawlee worker is optional and is not installed by EKTA's base runtime. It uses no proxy, stealth, session pool or credentials.

## Upstream references

- Crawl4AI: https://github.com/unclecode/crawl4ai
- Crawl4AI deep crawling: https://docs.crawl4ai.com/core/deep-crawling/
- Crawl4AI self-hosting: https://docs.crawl4ai.com/core/self-hosting/
- Crawlee: https://github.com/apify/crawlee
- Crawlee for Python: https://crawlee.dev/python
- Crawlee request queues: https://crawlee.dev/python/api/class/RequestQueue
- Firecrawl: https://github.com/firecrawl/firecrawl

## Maturity

- HTTP adapters and policy unit tests: implementation candidate; CI verification pending.
- Crawl4AI container: deployment template only; not deployed by this repository change.
- Crawlee worker: optional implementation; runtime install and browser integration test pending.
- Persistent EKTA job dispatch, worker isolation and canonical SOURCE/CIE integration: pending existing runtime authority implementation.
