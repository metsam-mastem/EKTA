# Public Site Content Inventory

**Snapshot:** 2026-12-23  
**Primary language:** Persian (fa-IR)  
**Other advertised locales:** en, de, tr, nl, it, es, ar, fr  
**Evidence sources:** `llms.txt`, public page extraction and the MCP documentation.

## Studio pages

| Route | Observed content | Offline treatment |
|---|---|---|
| `/` | Studio positioning, four service areas, project highlights, client references, contact CTA | Independently authored summary and navigation |
| `/services` | Software development, AI, product design, website design | Service taxonomy and concise summaries |
| `/products` | Vitoo, intelligent call center, Iranian plate recognition | Product cards with source links; third-party destinations remain external |
| `/clients` | Public client/brand names | Text-only reference list; no logo mirroring without permission |
| `/contact` | Contact and project inquiry entry point | Offline notice and external official form link |

## Studio content observed on homepage

- Software development: web, mobile and enterprise systems.
- AI: agents, process automation and business-specific language-model solutions.
- Product design: research, UX and interface design from prototype to production.
- Website design: interactive and graphical websites.
- Vitoo: fitness/nutrition coaching workflow connecting athlete, club and coach.
- Intelligent call center: automated answering, routing and conversation analysis.
- Plate recognition: computer vision, Persian plate OCR and RTSP camera stream processing.
- Publicly named client references include Digikala, Sanaye Tohfeh, eickes, FANKAM, Hoorand, CliFar, MatLynx and Resona.

The list above is an extracted factual inventory, not permission to redistribute brand marks, client logos, screenshots or complete marketing copy.

## Blog and discovery routes

- `/blog`: paginated article catalog; public page count reported as 302.
- `/blog/category/{slug}`: category archives.
- `/blog/{slug}`: article detail pages.
- `/search?q=`: site-wide search.
- `/blog/rss.xml`: blog feed.
- MCP documentation separately reports 310 articles. Exact reconciliation is pending runtime enumeration.

## Course routes

- `/learn/ai-engineering`: overview, release version, roadmap, video and learning resources.
- `/learn/ai-engineering/{phase}`: 20 phase landing pages.
- `/learn/ai-engineering/{phase}/{lesson}`: lesson pages.
- `/learn/ai-engineering/glossary`
- `/learn/ai-engineering/interviews`
- `/learn/ai-engineering/cheatsheets`
- `/learn/ai-engineering/manuals`
- `/learn/ai-engineering/paths`
- `/learn/ai-engineering/changelog`
- `/learn/ai-engineering/rss.xml`

## MCP discovery

- `/mcp/docs`
- `/mcp/server-card`
- `/.well-known/ai-catalog.json`
- `/llms.txt`

## Media and licensing

The homepage exposes brand SVGs and Open Graph imagery. These are inventoried as source references only. The offline PWA currently uses its own CSS and typography fallback and does not embed NextAdmin logos, client logos or project screenshots. The upstream curriculum submodule has a separately verified MIT license; unrelated NextAdmin website content remains license-gated.
