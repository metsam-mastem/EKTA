# Plugin Discovery Register — 2026-12-23

**Status:** Directory-search snapshot; not exhaustive.  
**Source:** ChatGPT Plugin Directory search results in the current user session.  
**Rule:** Do not infer free tier, no-account use, API-key requirements, data residency, or security certification from short directory descriptions.

## A. Existing connected integrations

| Plugin | Capability family | Current state | EKTA use |
|---|---|---|---|
| Superpowers | Agentic software engineering skills | CONNECTED | Planning, TDD, debugging, collaboration |
| GitHub | Source control / repository operations | CONNECTED | Canonical EKTA repository |
| OpenAI Developers | AI platform engineering | CONNECTED | AI platform and agent design |
| Plugin Creator | Plugin authoring | CONNECTED / ENABLED | Create and improve private EKTA workflow plugins |
| VillageSQL Skills | Database extension engineering | CONNECTED / ENABLED | Database extension design and PostgreSQL porting skills |
| Redis | Data, cache, search and agent memory engineering | CONNECTED / ENABLED | Architecture and implementation guidance |
| Dropbox | File storage | CONNECTED | Optional file transfer; Git remains canonical |
| Gmail | Email | CONNECTED | Optional correspondence workflows |
| Google Calendar | Scheduling | CONNECTED | Optional planning |
| HeyGen | Video/avatar/voice | Connected tools available | Media production; provider terms apply |
| Suno | Music generation | Connected tools available | Music production; provider terms apply |

Permission inspection:
- Plugin Creator inherits the global permission mode **Allow low-risk actions**; sensitive actions may be denied or require additional review.
- VillageSQL and Redis are confirmed installed/enabled by the dependency resolver. The permission inspection endpoint returned a stale/not-installed status for these skill plugins, which conflicts with the confirmed installed state; permission override details require a new check if they become actionable.
- No unresolved app dependencies were returned for these three newly connected plugins.
- No new third-party identity or service account was connected as part of this discovery.

## B. First approval batch — now connected

| Plugin | Directory ID | Description-derived function | Current state |
|---|---|---|---|
| Plugin Creator | `plugin_connector_1p_e1a10c53223481918a42f1510ec46c1e` | Create and improve plugins from ideas, instructions and workflows | CONNECTED |
| VillageSQL Skills | `plugins_6a70fadd8f4881919c12bf1c3c81753b` | Build database extensions and port PostgreSQL extensions | CONNECTED |
| Redis | `plugins_6a85b91f8aa081918a9daf1444559586` | Data modeling, search, caching, clustering, security, observability and agent memory | CONNECTED |

Connection does not prove that the underlying skill has been invoked or that every requested operation is supported. A current runtime tool surface for VillageSQL and Redis was not exposed as direct executable tools in this session; the connection state is still retained as confirmed.

## C. Additional candidates — do not suggest until authentication/terms are reviewed

### Software engineering and delivery
- Context7 — current library documentation and code examples; app/account requirements not confirmed.
- Replit — app build/change/publish; account requirement explicitly stated in directory description.
- Linear — issue/project/initiative management; workspace account expected.
- Atlassian — Jira, Confluence, Bitbucket and Loom; workspace authorization expected.
- Vercel — app and agent deployment; account/workspace expected.
- Firebase — cloud project and backend management.
- Supabase — hosted database/project administration.
- Neon — managed Postgres/backend.
- Railway — hosted app deployment.
- Azure Cosmos DB — managed database services.
- MongoDB Atlas — cloud cluster management.
- GitHub — already connected.

### Knowledge, research and data
- Notion — workspace knowledge and task management.
- Scite — scientific literature and citation context.
- Firecrawl — web search and extraction.
- Granola, Fireflies, Zoom, Plaud, Otter.ai — meeting and recording context.
- Airtable — operational data and records.
- Data, MotherDuck, Snowflake, Power BI, AWS Data Analytics, BigQuery, Mixpanel, ThoughtSpot, ClickHouse, Databricks Genie, Deepnote, WisdomAI — analytics and data systems.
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
- HeyGen and Suno — already available/connected in this account.

### Security and operations
- Datadog — observability; directory returned a deprecated legacy listing, so do not suggest that legacy listing.
- Redis — already connected.
- Plugin Creator — already connected.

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

## F. Source and product references

- [OpenAI Plugins documentation](https://learn.chatgpt.com/docs/plugins)
- [Build plugins in ChatGPT](https://learn.chatgpt.com/docs/build-plugins)
- [Plugin architecture](https://developers.openai.com/plugins/concepts/plugins)
- [Build skills](https://developers.openai.com/plugins/build/skills)
- [Plugin packaging](https://developers.openai.com/plugins/build/plugins)

A directory result proves discoverability at a point in time only. It does not prove installation, connection, account-free operation, free pricing, privacy guarantees, or successful capability execution.
