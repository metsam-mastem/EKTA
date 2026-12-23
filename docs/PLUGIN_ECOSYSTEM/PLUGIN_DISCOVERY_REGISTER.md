# Plugin Discovery Register — 2026-12-23

**Status:** Directory discovery snapshot with subsequent connection confirmations.  
**Source:** ChatGPT Plugin Directory search results in the current user session.  
**Rule:** Do not infer free tier, no-account use, API-key requirements, data residency, or security certification from a short listing description.

## A. Confirmed connected plugins

| Plugin | Capability family | Current state | EKTA use |
|---|---|---|---|
| Superpowers | Agentic software engineering skills | CONNECTED | Planning, TDD, debugging, collaboration |
| Plugin Creator | Plugin authoring | CONNECTED | Build private EKTA-specific ChatGPT plugins; inspect/edit owned plugin packages |
| VillageSQL Skills | Database extension engineering | CONNECTED | Database extension and PostgreSQL migration guidance |
| Redis | Data infrastructure skills | CONNECTED | Modeling, search, caching, security, observability and agent memory |
| GitHub | Source control / repository operations | CONNECTED | Canonical EKTA repository |
| OpenAI Developers | AI platform engineering | CONNECTED | API and agent architecture references |
| Dropbox | File storage | CONNECTED | Optional file transfer; not canonical over Git |
| Gmail | Email | CONNECTED | Optional correspondence workflows |
| Google Calendar | Scheduling | CONNECTED | Optional planning |
| HeyGen | Video/avatar/voice | Connected tools available | Media production; provider terms apply |
| Suno | Music generation | Connected tools available | Music production; provider terms apply |

Connection means the plugin tools are exposed in this ChatGPT environment. It does not imply free usage, offline operation, unrestricted permissions, or absence of third-party processing.

## B. Newly connected plugins — capability notes

### Plugin Creator
- Use: create, inspect and update private or eligible workspace plugins.
- Relevance: high; may allow EKTA to own small reusable ChatGPT-native tool packages.
- Guardrails: archive inputs and plugin sources are untrusted; inspect code and manifests before modifying; create private plugins unless explicit broader sharing is requested; preserve version and current release ID for updates.
- No automatic public publishing or workspace sharing.

### VillageSQL Skills
- Use: skill guidance for building VillageSQL extensions and porting PostgreSQL extensions.
- Relevance: medium; specialized rather than an everyday EKTA core dependency.
- Guardrails: treat output as engineering guidance; compile and test extensions against pinned server/runtime versions.

### Redis
- Use: database modeling, search, caching, connection management, clustering, security and observability.
- Relevance: high for EKTA's optional derived indexes, local/remote cache and agent-memory architecture.
- Guardrails: Redis advice is not a mandate to replace Git-native canonical records or existing graph/vector registries. Redis remains an adapter/derived runtime component, subject to local-first/offline constraints.

## C. Additional approval candidates

The following candidates were discovered but are not yet connected. Their directory listings do not all establish account-free use. Review authentication, permissions, pricing and data flow before suggesting.

### Skill-oriented / potentially lower-account-friction
- Context7 — current library documentation and code examples; app/account requirements not confirmed.

### Software engineering and delivery
- Replit — app build/change/publish; account requirement explicitly stated.
- Linear — issue/project/initiative management; workspace account expected.
- Atlassian — Jira, Confluence, Bitbucket and Loom; workspace authorization expected.
- Vercel — app and agent deployment; account/workspace expected.
- Firebase — cloud project and backend management.
- Supabase — hosted database/project administration.
- Neon — managed Postgres/backend.
- Railway — hosted app deployment.
- Azure Cosmos DB — managed database services.
- MongoDB Atlas — cloud cluster management.

### Knowledge, research and data
- Notion — workspace knowledge and task management.
- Scite — scientific literature and citation context.
- Firecrawl — web search and extraction.
- Granola, Fireflies, Zoom, Plaud — meeting and recording context.
- Airtable — operational data and records.
- Data, MotherDuck, Snowflake, Power BI, AWS Data Analytics, BigQuery, Mixpanel, ThoughtSpot — analytics and data systems.
- Google Drive, Box, SharePoint — external file repositories.

### Planning and operations
- Asana, Todoist, Trello, monday.com, TickTick — project/task systems.
- Calendly — scheduling.
- TinyFish — web workflows and browser automation.
- Attio, Close, Salesforce, Clay, Outreach, Klaviyo, ActiveCampaign, Metricool, Windsor.ai — CRM, marketing and sales systems.

### Design, media and creative production
- Figma, Canva, tldraw, Product Design, MagicPath — design and prototyping.
- Magnific, fal, Runway, Higgsfield, Descript, Creative Claw — image/video/audio production.
- Webflow, Wix, WordPress — web publishing.
- Replit/Floot/Lovable — app generation and deployment.

## D. Exclusion rules

Do not put a candidate in the account-free batch if its directory listing explicitly states:
- sign in with a provider account;
- connect a provider account;
- create/select a cloud workspace;
- supply an API key or billing account;
- authorize external data access.

If the listing is silent, mark AUTH_UNKNOWN, not AUTH_FREE.

## E. Plugin candidate scoring

Use a 0–5 scale for each dimension:
- In-chat installability
- Skill-only / no provider dependency
- No external account stated
- EKTA capability value
- Android/ChatGPT mobile usability
- Permission minimization
- Offline/local relevance

A candidate may be suggested for user review without being declared approved for production. Installation and connection must remain separate states.
