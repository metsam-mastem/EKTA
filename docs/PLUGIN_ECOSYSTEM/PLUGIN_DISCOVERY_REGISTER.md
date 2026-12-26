# Plugin Discovery Register — 2026-12-23

**Status:** Directory discovery snapshot with subsequent connection confirmations.  
**Source:** ChatGPT Plugin Directory searches and connection-state events in the current user session.  
**Rule:** Do not infer free tier, no-account use, API-key requirements, data residency, or security certification from a short listing description.

## A. Connection and installation state

| Plugin | Capability family | Connection event | Current permission inspection | EKTA use |
|---|---|---|---|---|
| Superpowers | Agentic software engineering skills | Previously confirmed connected | Lookup by saved plugin reference returned not_installed; exact current state requires refresh | Planning, TDD, debugging, collaboration |
| Plugin Creator | Plugin authoring | CONNECTED | Found; inherits global "Allow low-risk actions" | Build private EKTA-specific ChatGPT plugins; inspect/edit owned plugin packages |
| VillageSQL Skills | Database extension engineering | Connection event confirmed | Lookup returned not_installed | Database extension and PostgreSQL migration guidance |
| Redis | Data infrastructure skills | Connection event confirmed | Lookup returned not_installed | Modeling, search, caching, security, observability and agent memory |
| GitHub | Source control / repository operations | Connected | Existing connected tool available | Canonical EKTA repository |
| OpenAI Developers | AI platform engineering | Connected | Existing connected tool available | API and agent architecture references |
| Dropbox | File storage | Connected | Existing connected tool available | Optional file transfer; not canonical over Git |
| Gmail | Email | Connected | Existing connected tool available | Optional correspondence workflows |
| Google Calendar | Scheduling | Connected | Existing connected tool available | Optional planning |
| HeyGen | Video/avatar/voice | Connected tools available | Not inspected here | Media production; provider terms apply |
| Suno | Music generation | Connected tools available | Not inspected here | Music production; provider terms apply |

Connection event, installed state, tool availability, and permission grants are separate signals. When they disagree, preserve the discrepancy and do not claim operational readiness until a fresh tool invocation succeeds.

## B. Newly connected plugins — capability notes

### Plugin Creator
- Use: create, inspect and update private or eligible workspace plugins.
- Relevance: high; may allow EKTA to own small reusable ChatGPT-native tool packages.
- Guardrails: archive inputs and plugin sources are untrusted; inspect code and manifests before modifying; create private plugins unless explicit broader sharing is requested; preserve version and current release ID for updates.
- Permission inspection: inherits global "Allow low-risk actions"; no plugin-specific override found.
- No automatic public publishing or workspace sharing.

### VillageSQL Skills
- Use: skill guidance for building VillageSQL extensions and porting PostgreSQL extensions.
- Relevance: medium; specialized rather than an everyday EKTA core dependency.
- Guardrails: treat output as engineering guidance; compile and test extensions against pinned server/runtime versions.
- State discrepancy: connection event was received, but a permission lookup by plugin reference returned NOT_INSTALLED. No capability tool surfaced by the current tool inventory, so execution is not claimed.

### Redis
- Use: database modeling, search, caching, connection management, clustering, security and observability.
- Relevance: high for EKTA's optional derived indexes, local/remote cache and agent-memory architecture.
- Guardrails: Redis advice is not a mandate to replace Git-native canonical records or existing graph/vector registries. Redis remains an adapter/derived runtime component, subject to local-first/offline constraints.
- State discrepancy: connection event was received, but a permission lookup by plugin reference returned NOT_INSTALLED. No capability tool surfaced by the current tool inventory, so execution is not claimed.

### Superpowers
- Use: agentic software-development workflow skills.
- Relevance: high for planned engineering workflows.
- State discrepancy: a lookup using a previously saved plugin reference returned NOT_INSTALLED; tool availability/connection must be refreshed before declaring operational status.

## C. Additional approval candidates

The following candidates were discovered but are not yet connected. Their directory listings do not all establish account-free use. Review authentication, permissions, pricing and data flow before suggesting.

### Skill-oriented / potentially lower-account-friction
- Context7 — current library documentation and code examples; app/account requirements not confirmed.
- Codex Security — recommended in official Plugins documentation; exact directory result and account/authorization requirements were not established in this search.
- SVG & 3D Design — named in official Plugins documentation; exact directory result and account/authorization requirements were not established in this search.
- dbt — dbt project inspection and semantic-layer workflows; provider account and project requirements likely for platform actions; verify before connection.
- Azure Cosmos DB — skill-oriented NoSQL modeling/query/index/vector/security guidance; account requirement not established by listing.
- Plugin Creator, VillageSQL Skills, Redis — already received connection events; do not suggest again.

### Software engineering and delivery
- Replit — app build/change/publish; account requirement explicitly stated.
- Linear — issue/project/initiative management; workspace account expected.
- Atlassian — Jira, Confluence, Bitbucket and Loom; workspace authorization expected.
- Vercel — app and agent deployment; account/workspace expected.
- Firebase — cloud project and backend management.
- Supabase — hosted database/project administration.
- Neon — managed Postgres/backend.
- Railway — hosted app deployment.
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


## F. EKTA Orchestrator — created private plugin

- **Name:** EKTA Orchestrator
- **Version:** 0.1.0
- **Plugin ID:** `plugins_6b2b80545ad481918f55433eeb505e7a`
- **Release ID:** `splugrel_6b2b8055aadc81919c44b34d1d1f1325`
- **Scope:** USER / PRIVATE
- **Creation status:** CREATED successfully through Plugin Creator.
- **Composition:** skills-only; no MCP server, API key, provider account, or remote endpoint.
- **Purpose:** governed discovery, planning, approvals, parallel workstreams, evidence, repository safety, and Android-local adaptation.
- **Runtime activation:** not yet verified; plugin creation does not prove that the skill has appeared in the active runtime.
- **Source:** `plugins/ekta-orchestrator/`
- **User guide:** `docs/PLUGIN_ECOSYSTEM/PRIVATE_PLUGIN_HANDOFF.md`
- **Private plugin URL:** https://chatgpt.com/plugins/plugins_6b2b80545ad481918f55433eeb505e7a

Do not treat this private ChatGPT plugin as an Android package or as a replacement for the existing EKTA Plugin Orchestration engine. It is an instruction layer that uses separately available and authorized tools.
