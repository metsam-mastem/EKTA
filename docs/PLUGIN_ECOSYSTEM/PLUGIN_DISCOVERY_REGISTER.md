# Plugin Discovery Register — 2026-12-23

**Status:** Snapshot of directory search results; not an exhaustive catalog.  
**Source:** ChatGPT Plugin Directory search results in the current user session.  
**Rule:** Do not infer free tier, no-account use, API-key requirements, data residency, or security certification from a short listing description.

## A. Existing connected integrations

| Plugin | Capability family | Current state in this session | EKTA use |
|---|---|---|---|
| Superpowers | Agentic software engineering skills | CONNECTED | Planning, TDD, debugging, collaboration |
| GitHub | Source control / repository operations | CONNECTED | Canonical EKTA repository |
| OpenAI Developers | AI platform engineering | CONNECTED | API and agent architecture references |
| Dropbox | File storage | CONNECTED | Optional file transfer; not canonical over Git |
| Gmail | Email | CONNECTED | Optional correspondence workflows |
| Google Calendar | Scheduling | CONNECTED | Optional planning |
| HeyGen | Video/avatar/voice | Connected tools available | Media production; provider terms apply |
| Suno | Music generation | Connected tools available | Music production; provider terms apply |

## B. First approval batch — skill-oriented candidates

| Candidate | Directory ID | Description-derived function | Account status | Recommendation |
|---|---|---|---|---|
| Plugin Creator | `plugin_connector_1p_e1a10c53223481918a42f1510ec46c1e` | Create and improve plugins from ideas, instructions and workflows | AUTH_UNKNOWN; no explicit provider login in listing | SUGGEST |
| VillageSQL Skills | `plugins_6a70fadd8f4881919c12bf1c3c81753b` | Build database extensions and port PostgreSQL extensions | SKILL_ONLY_CANDIDATE | SUGGEST |
| Redis | `plugins_6a85b91f8aa081918a9daf1444559586` | Data modeling, search, cache, connections, clustering, security, observability, agent memory | SKILL_ONLY_CANDIDATE | SUGGEST |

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
