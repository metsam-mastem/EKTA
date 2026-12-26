# Development Platform Ecosystem Crosswalk

**Record ID:** ESIA-DEVX-0001  
**Version:** 0.3.5  
**Status:** RESEARCH BASELINE — NOT AN EXHAUSTIVE CATALOG  
**Review date:** 2026-12-26  
**Canonical owner:** EKTA Software Intelligence Atlas (ESIA)  
**Related authorities:** Design Resource Atlas, Application Atlas, SOURCE/RAKE, UAPGE, Universal Workbench, AI Platform Runtime

## 1. Purpose and scope

This crosswalk evaluates seven ecosystems as inputs to a reusable software-development workbench: Google AI Studio, Google One / Google AI plans, Google Flow, Lovable, AppDeploy, Vercel and Supabase.

It is an integration index. It does not create a second software catalog, design-resource catalog, application catalog, source registry, deployment engine, backend runtime or permission system.

## 2. Platform capability boundaries

| Platform | Primary role | Reusable outputs | Important boundary |
|---|---|---|---|
| Google AI Studio | Gemini experimentation and app generation | App Gallery remixes, generated web app source, Android Kotlin/Compose projects, API patterns | Generated project code is distinct from Gemini API documentation and Google Cloud services. |
| Google One / Google AI plans | Subscription, storage and entitlement layer | Plan/region/benefit metadata for capacity planning | Not a source-code or template repository. Benefits and limits vary by plan, account and country. |
| Google Flow | Generative media workspace | Project downloads, media, prompts, settings, project/collection/scene metadata and edit history | Media assets are not software templates. Exports remain user-controlled. |
| Lovable | AI-assisted web application builder | Remixed templates, generated source, GitHub two-way sync and eligible codebase downloads | Treat as a generation and handoff surface, not canonical source control. |
| AppDeploy | ChatGPT-connected application build and deployment service | Project source snapshots, versions, deployment/QA metadata and supported project exports | Exportability must be verified per project; example screenshots are not source archives. |
| Vercel | Frontend platform, build and deployment ecosystem | Starter templates, example repositories, AI SDK, workflow and sandbox projects | Templates may depend on paid or hosted services; inspect dependencies and licenses. |
| Supabase | PostgreSQL-centric backend platform | Official examples, SDKs, Auth, Storage, Realtime, Edge Functions, migrations and local development patterns | Hosted and self-hosted deployments are different profiles; RLS and secrets require review. |

## 3. Platform-specific discovery routes

### 3.1 Google AI Studio

- Product: https://aistudio.google.com/\n- Public templates gallery: https://aistudio.google.com/templates
- Build mode: https://ai.google.dev/gemini-api/docs/aistudio-build-mode
- Discovery: App Gallery → inspect project → Copy App / Remix; inspect generated files in Code view.
- Intake: documented GitHub import for existing projects; retain repository identity and commit.
- Targets: web application source, Android Kotlin/Jetpack Compose source, prompts and API integration examples.
- A working preview is not proof of production readiness, security or complete testing.

### 3.2 Google One / Google AI plans

- Plan catalogue: https://one.google.com/about/google-ai-plans/
- Role: record plan-specific access, storage and usage entitlements only when region and plan are known.
- Not an acquisition source for software source code.
- Do not hard-code plan limits into runtime policy; entitlements are time- and region-sensitive.

### 3.3 Google Flow

- Product: https://labs.google/flow/
- Project and asset management: https://support.google.com/labs/answer/16935308
- Data export: https://support.google.com/labs/answer/17571126
- Export may include generated/uploaded media, prompts, generation settings, project/folder structure, character/scene metadata and edit-stack history.
- Route media to existing media/artifact storage; route metadata to a derived index. Do not commit large media binaries to ordinary Git history.

### 3.4 Lovable

- Product and templates: https://lovable.dev/
- Templates FAQ: https://docs.lovable.dev/introduction/faq
- GitHub integration: https://docs.lovable.dev/integrations/github
- Discover templates through the public gallery; remix into a separately identified project.
- Use GitHub sync for reviewable source ownership and portability. Direct codebase download is plan-dependent.
- Inspect dependencies, environment variables, auth, database policies, licensing and deployment assumptions.

### 3.5 AppDeploy

- App listing: https://chatgpt.com/plugins/plugin_asdk_app_6956e6ff740481919946ceae8e5d6304
- Connected application tool surface: build, publish, deployment monitoring, QA, version/source snapshots, secrets and custom-domain configuration.
- Example application descriptions are discovery leads, not verified downloadable source packages.
- For every project, record whether source export, repository handoff, binary export and rollback are actually available. Do not mark an artifact ACQUIRED without a returned file or repository reference.

### 3.6 Vercel

- Templates: https://vercel.com/templates
- Next.js templates: https://vercel.com/templates/next.js
- Starter templates: https://vercel.com/templates/starter
- Supabase templates: https://vercel.com/templates/supabase
- AI chatbot template: https://vercel.com/templates/other/chatbot
- High-value source repositories:
  - https://github.com/vercel/ai
  - https://github.com/vercel/workflow
  - https://github.com/vercel/workflow-examples
  - https://github.com/vercel/sandbox
  - https://github.com/nextjs/saas-starter
- Prioritize starters with local run instructions, current maintenance, inspectable licensing and replaceable hosted dependencies.

### 3.7 Supabase

- Documentation: https://supabase.com/docs
- Main repository and current examples: https://github.com/supabase/supabase/tree/master/examples
- Community sample index: https://github.com/supabase-community/supabase-samples
- Examples include Next.js, React, Svelte, Flutter, Swift, Expo, authentication, user management, Realtime and AI/vector patterns.
- Example repositories are not automatically production-ready templates. Review schema, RLS policies, secrets, migrations, storage policies and auth callbacks.
- Prefer local Supabase CLI workflows for reproducible development and test fixtures; hosted projects require explicit account and cost controls.

## 4. Initial reusable template and source shortlist

The machine-readable seed is data/development-resource-catalog.json.

| Resource | Primary use | Intake mode | Current state |
|---|---|---|---|
| Google AI Studio App Gallery | AI-assisted application prototypes | Account remix or GitHub import | DISCOVERED |
| Lovable Templates | Full-stack web app starting points | Remix + GitHub sync | DISCOVERED |
| Vercel Next.js Templates | Website and web application starters | Git clone / template deployment | DISCOVERED |
| Vercel Starter Templates | Cross-framework starters | Git clone / template deployment | DISCOVERED |
| Vercel AI Chatbot | AI chat application | Git clone | DISCOVERED |
| Vercel + Supabase Starter | Auth-enabled Next.js application | Git clone | DISCOVERED |
| Vercel Platforms Starter Kit | Multi-tenant application | Git clone | DISCOVERED |
| Supabase Examples | Backend feature examples | Scoped Git checkout | DISCOVERED |
| Supabase Next.js User Management | SSR Auth, profile, Storage and RLS | Scoped Git checkout | DISCOVERED |
| Supabase React User Management | Vite/React Auth, profile and Storage | Scoped Git checkout | DISCOVERED |
| Supabase Flutter Examples | Mobile client patterns | Scoped Git checkout | DISCOVERED |
| Supabase Slack Clone | Realtime collaboration pattern | Scoped Git checkout | DISCOVERED |
| Google Flow Takeout | Media and generation provenance | User-authorized account export | DISCOVERED |
| AppDeploy example projects | Build/deployment workflow references | Project-specific export verification | DISCOVERED |\n| Vercel AI SDK | Model/provider integration, tools, structured output and streaming | Git clone + package/license review | DISCOVERED |\n| Vercel Workflow Examples | Durable workflows, RAG and media processing | Git clone + isolated tests | DISCOVERED |\n| Supabase Next.js Todo List | CRUD, Realtime and RLS baseline | Scoped Git checkout | DISCOVERED |

On 2026-12-26, the official Lovable sitemap was enumerated end-to-end: 250 unique routes, comprising 227 template detail routes and 23 category routes. The machine-readable result is `data/lovable-template-inventory.json`; its tests assert route uniqueness, route metadata and all coverage counts. The public gallery separately displayed 227 results (146 website templates and 81 app templates). These are sitemap and gallery observations, not proof that each detail page's source code, license, preview or dependencies have been inspected. The Google AI Studio templates gallery was also confirmed as a public remix/source-export route.\n\nThe Lovable route inventory is complete for the sitemap snapshot captured on 2026-12-26; other platform galleries remain non-exhaustive. Pagination, filters, account entitlements and regional availability must be recorded during subsequent crawls.

## 5. UI/UX and visual engineering resources

The canonical UI/UX inventory remains docs/DESIGN_RESOURCE_ATLAS/README.md and resources/design/manifest.json. Do not create a duplicate component/design registry.

High-value families already represented or linked by that authority:

- Foundations and component primitives: shadcn/ui, Radix UI, Tailwind CSS, Material UI, Mantine.
- Dashboards and application shells: Shadcn Admin, Shadcn Dashboard, Gentelella, Tremor.
- AI-native interaction: current shadcn AI Elements and assistant-ui; verify repository status before adoption.
- Icons: Lucide, Tabler Icons, Phosphor.
- Design tools and prototyping: Figma Community and Penpot; review each asset's individual license and attribution.
- Accessibility and UX verification: WCAG, WAI-ARIA, keyboard/focus testing, responsive testing and reduced-motion behavior.
- Persian/RTL: typography, bidirectional text, localized date/number formatting, mirrored navigation, mixed-direction code/URLs and mobile viewport behavior.

Admission uses the existing Design Resource Atlas quality gate. A link or archive is not evidence of runtime correctness or license compatibility.

## 6. Reuse and integration map

| Existing authority | Responsibility | Crosswalk contribution |
|---|---|---|
| ESIA | Software identity, classification, comparison and recommendation | Platform records and source-backed ecosystem comparison |
| Design Resource Atlas | UI kits, component libraries, themes and visual quality | Platform-specific discovery pointers; no duplicate design catalog |
| Application Atlas | Application identity and technical dossiers | Candidate application examples and app-to-source mapping |
| SOURCE / RAKE | Source acquisition, checksums, safe archive handling and resource registry | Acquisition candidates and explicit intake modes |
| AI Platform Runtime | Model/provider APIs and runtime adapters | Google AI Studio/Gemini API boundary only |
| UAPGE | Application intake, packaging and target compatibility | Portable project and build artifact handoff |
| Universal Workbench / WBR | Controlled build, test and execution | Reproducible project build/test orchestration |
| Plugin Orchestration | Tool authorization and approvals | No permission authority is added here |

## 7. Rights, security and acquisition policy

- Public visibility is not a license. Inspect exact upstream LICENSE, NOTICE, copyright and third-party asset terms.
- Keep source code, model weights, datasets, media, fonts, documentation and trademarks as separate rights objects.
- Default to METADATA_ONLY until a bounded acquisition decision is approved.
- Pin repository commit or release before source acquisition.
- Preserve upstream notices and attribution.
- Do not execute downloaded source during discovery.
- Validate archives against traversal, symlink, size, compression-ratio and checksum rules before extraction.
- Keep large archives and media outside ordinary Git history; commit manifests, metadata and hashes.
- Never store API keys, OAuth tokens, service-role keys, cookies or private project data in this catalog.
- Treat browser previews and generated code as untrusted until static analysis, dependency review and isolated build/test.
- Hosted service access, paid API usage, project creation, publication and domain changes require explicit authorization.

## 8.0 Google AI Studio template gallery

- Official index: https://aistudio.google.com/templates
- Inventory: `data/google-ai-studio-template-inventory.json`
- Snapshot: 2026-12-26; 31 routes = 6 category routes + 25 template detail routes.
- Five representative detail pages reviewed: SaaS admin dashboard, data dashboard, agency client portal, sales pipeline CRM and lead enrichment/outbound workspace.
- The index states that templates can be tried live, remixed with Gemini, published to a shareable `.ai.studio` URL, and source files can be edited, downloaded or synced to GitHub. No actual download, account remix or GitHub sync was performed in this review.
- Important implementation boundary: the five reviewed templates are browser-first prototypes with local state and no connected backend. They are useful for UI, interaction patterns and product prototyping, not production-ready SaaS systems.
- Before production use, add server-side identity, tenant isolation, RBAC, durable database/storage, API integrations, audit persistence and payment/webhook controls as applicable.
- Inventory tests: `tests/test_google_ai_studio_template_inventory.py`; executed by Software Intelligence Atlas CI.

## 8.1 Lovable template inventory\n\n- Official sitemap: https://lovable.dev/sitemap/templates\n- Inventory file: `data/lovable-template-inventory.json`\n- Snapshot: 2026-12-26; 250 unique routes = 227 template detail routes + 23 category routes.\n- Gallery classification: 146 websites and 81 apps.\n- Route inventory tests: `tests/test_lovable_template_inventory.py`; executed by Software Intelligence Atlas CI.\n- Twenty representative template detail pages (10 apps and 10 websites) were reviewed at description level and captured in `detail_audits`: invoicing, lead management, QR generation, supply-chain simulation, product documentation, scheduling, URL shortening, OKR tracking, product analytics, browser video editing, plumbing/HVAC services, architecture portfolio, bakery ordering, construction cost estimation, asset tracking, pay-cycle budgeting, brand-kit extraction, content calendar, sales commission calculation and customer health analytics.\n- Coverage boundary: only these twenty detail descriptions were reviewed; preview interaction, remixability, source-code availability, licenses, dependency trees and runtime behavior remain unverified for all 227 templates.\n\n### Commercial and implementation triage — reviewed sample

| Candidate | MVP value | Main technical gap | Priority / product path |
|---|---|---|---|
| QRCraft | Dynamic QR, campaign tracking, branded exports and local-business subscriptions | Dynamic redirect service, scan analytics, tenancy and abuse controls | HIGH |
| Lead Manager | Low-cost CRM for agencies and service providers | Multi-tenant permissions, messaging integrations and activity audit | HIGH |
| Invofy | Invoicing for freelancers and small service firms | Persian localization, tax rules, numbering, payment and accounting integration | HIGH |
| Aquafix | Local service website, quote calculator and lead dashboard | Quote rules, lead follow-up, messaging integration and localization | HIGH — HVAC/plumbing/repair website package |
| Bakery Order Page | Menu, pickup scheduling, catering and order management | Local payment, pickup/delivery rules, notifications and Persian calendar | HIGH — small food-business package |
| Buildright Estimator | Interactive quote qualification | Recalibrate material/labor model by city and market; prevent estimates being mistaken for binding quotes | HIGH — construction lead-generation add-on |
| Architecture Studio Portfolio | Visual portfolio and project pages | Content migration, image optimization and contact conversion | HIGH — fixed-price studio website |
| Brand Kit Extractor | Brand asset ingestion and exportable design tokens | Extraction accuracy, font/logo rights and asset security | MEDIUM-HIGH — agency/developer tool |
| Content Calendar | Idea Kanban and publishing calendar | Channel publishing integrations, approval flow and asset storage | MEDIUM-HIGH — niche content operations |
| Customer Health Dashboard | Explainable health scoring and ARR-at-risk | CRM/product-event ingestion, tenancy and score calibration | MEDIUM-HIGH — B2B customer-success analytics |
| Commission Calculator | Tiered commissions and payout reporting | Auditable rules, permissions, approval and payroll reconciliation | MEDIUM — internal sales operations |
| Meeting Booker | Appointment booking for local services | Calendar synchronization, reminders, deposits and localized calendars | MEDIUM-HIGH |
| Product Analytics | Hosted analytics dashboard | Event ingestion, identity resolution, retention and privacy controls | MEDIUM |
| Budget Expense Tracker | Pay-cycle budgeting | Calendar localization, recurrence edge cases and privacy | MEDIUM — local-first finance app |
| Asset Tracker | Personal assets/liabilities and net worth | Sensitive financial data controls and secure import/export | MEDIUM — local-first inventory app |
| URL Shortener | Branded short links and click analytics | Abuse prevention, custom domains and reliable event tracking | MEDIUM |
| OKR Tracker | Team goals and progress tracking | Collaboration, permissions, notifications and integrations | MEDIUM |
| Product Knowledge Hub | Product documentation portal | Versioned docs ingestion, multi-tenant access and analytics | MEDIUM |
| Supply Chain Simulator | Paid demo, workshop and training product | Deterministic demo data and no backend; not a production TMS | DEMO / EDUCATION |
| Clipcraft Browser Video Editor | Browser-based video editing SaaS | Browser memory/codec performance, upload and export infrastructure; high operating cost risk | LOW until benchmarked |

These are analyst triage decisions based on the public template descriptions, not measured performance or validated customer demand. For a low-cost commercial MVP, prioritize QRCraft, Lead Manager, Invofy, Aquafix or Bakery Order Page over the browser video editor. Confirm willingness to pay before implementation.

## 8.2 Vercel template gallery route inventory

- Official gallery: https://vercel.com/templates
- Inventory file: `data/vercel-template-gallery-inventory.json`
- Snapshot: 2026-12-26; pages 1–41 enumerated, 486 unique template detail routes (12 per page for pages 1–40; 6 on page 41).
- Pages 1–41 are route-enumerated; page 42 exposes no template routes. Main-gallery pagination is exhausted for this snapshot (486 unique routes). Six category pages (Next.js, React, SaaS, Other, Starter and AI) were separately sampled: 72 visible links and 62 unique routes across the samples. Category coverage remains non-exhaustive; therefore the inventory is **MAIN-GALLERY COMPLETE / CATEGORY COVERAGE SAMPLED**.
- Vercel detail pages fetched/reviewed: 5 (Payload Website Starter, Platforms Starter Kit, Next.js & shadcn/ui Admin Dashboard, MCP Apps Next.js Starter, and archived AI SDK Internal Knowledge Base). Two exact root LICENSE files were verified (MIT and Apache-2.0); one additional package-level MIT declaration and repository metadata were observed; two projects have no license evidence. Source archives acquired: 0.
- Validation: `tests/test_vercel_template_inventory.py`; executed by Software Intelligence Atlas CI.
- High-value patterns visible in the sampled pages include Next.js SaaS starters, multi-tenant platform starters, AI SDK chatbots, MCP server examples, documentation sites, commerce starters, admin dashboards and voice assistants.

## 8.3 Supabase framework quickstart coverage

The official Supabase Getting Started index currently exposes framework quickstarts for React, Next.js, TanStack Start, Astro, Vue, Nuxt, SvelteKit, SolidJS, RedwoodJS, Refine, Hono, iOS SwiftUI, Android Kotlin, Expo React Native, Flutter, Flask, Reflex, Laravel, Ruby on Rails and Spring Boot. It also exposes web-app demos and examples for user management and related application patterns.

Architecture guidance to preserve when selecting examples:
- Supabase is a Postgres platform with generated APIs; database grants and Row Level Security are the primary data-access boundary.
- Prefer local development and migrations under source control over dashboard-only schema changes.
- Keep service-role credentials server-side; never expose them in browser bundles.
- Choose one authentication/session strategy consistent with the framework's server/client rendering model.
- Treat each example as a versioned reference; inspect its exact revision, license, dependencies and security posture before adoption.

Official index: https://supabase.com/docs/guides/getting-started
Example repository: https://github.com/supabase/supabase/tree/master/examples

## 8.4 Controlled acquisition batch 01

The first bounded source batch is defined in `SOURCE/RAKE/development-platform-starters.json` and contains two immutable GitHub archive references:

| Resource | Pinned revision | Root license | Local archive cap | Redistribution |
|---|---|---|---:|---|
| Vercel AI SDK | `731e76e439cce73d988f1bfee2e9ceea47f5e802` | Apache-2.0 | 512 MiB | Not approved |
| Vercel Workflow Examples | `2fa8bd4a4d3d8d5563162ca2c315e735cd688863` | MIT | 128 MiB | Not approved |

Both root LICENSE files were read at the exact pinned commits. The RAKE manifest records local-acquisition approval only; it does not approve redistribution or integration into a product. Dependency and sample-asset review remains a separate gate.

Execution uses `.github/workflows/rake-development-platform-acquisition.yml`. It defaults to plan-only; a manual `confirm_acquisition=true` input is required to transfer bytes. The workflow runs RAKE tests, downloads into an isolated runner cache, verifies SHA-256, does not extract or execute source, and preserves a 14-day Actions artifact. The artifact is temporary staging, not durable archival.

The PR validation workflow now runs the RAKE manifest plan and the existing RAKE unit-test suite when `SOURCE/RAKE/**` changes.


### Payload Website Starter — first Vercel detail review

- Template: https://vercel.com/templates/template/payload-website-starter
- Pinned source: https://github.com/payloadcms/payload/tree/c3bb921197a77055b2870b1f63206c935adb3893/templates/with-vercel-website
- Revision: `c3bb921197a77055b2870b1f63206c935adb3893` (2026-12-19).
- Declared package license: MIT; GitHub repository metadata: MIT. Root LICENSE file was not independently retrieved.
- Stack observed in pinned package manifest: Next.js 16.5.0, React 19.3.1, Payload 4.0.0-beta.15, TypeScript 6.0.3, Tailwind CSS 4.1, pnpm 11.28.6.
- Runtime constraint: Node.js `^24.22.3 || >=26.13.1`.
- Functional coverage: CMS, admin panel, authentication, access control, layout builder, draft/live preview, SEO, search, redirects, scheduled publishing and test scripts (Vitest + Playwright).
- External service dependencies: Neon/Postgres and Vercel Blob. Required secrets include `CRON_SECRET`, `PAYLOAD_SECRET` and `PREVIEW_SECRET`.
- Engineering assessment: high-value reference for CMS-driven websites and content platforms; prerelease Payload dependency, high Node requirement and hosted service coupling are adoption risks.
- Security review: the Users collection gates admin and CRUD operations on authentication; scheduled jobs accept authenticated requests or a Bearer token matching CRON_SECRET. The configuration falls back to an empty PAYLOAD_SECRET when missing, so deployment validation must enforce a non-empty strong secret and keep all service secrets server-side.
- Evidence state: repository path and pinned revision verified; package/repository metadata reports MIT but root LICENSE file not independently retrieved; source not archived; dependency review partial; build/test NOT RUN; redistribution NOT APPROVED.


### Additional Vercel starter audits

| Candidate | Pinned source | License evidence | Engineering assessment |
|---|---|---|---|
| Platforms Starter Kit | `vercel/platforms@ec12e65709c8263dd3462c4d33261851b8a3157d` | No repository license metadata or root LICENSE found | Strong multi-tenant subdomain/Redis reference; reuse blocked pending rights evidence |
| Next.js & shadcn/ui Admin Dashboard | `arhamkhnz/next-shadcn-admin-dashboard@d232e12ccab8474daf7bc5c86123fc4fd96572f3` | Exact root MIT LICENSE verified | Strong dashboard/UI reference; backend authorization and dependency review remain |
| MCP Apps Next.js Starter | `vercel-labs/mcp-apps-nextjs-starter@2ebbdeaa2597b6a279f7d672d1d2f0540a44e806` | No repository license metadata or root LICENSE found | Very high-value MCP Apps architecture; Origin validation, CSP, CORS and host sandbox behavior documented; reuse blocked pending rights evidence |
| AI SDK Internal Knowledge Base | `vercel-labs/ai-sdk-preview-internal-knowledge-base@00ed758c28f33d9fa03f10040e7be1d01c2b7913` | Exact root Apache-2.0 LICENSE verified | Archived RAG reference only; obsolete Next.js canary/React RC/AI SDK 4 stack requires modernization |

All four candidates are pinned and detail-reviewed. Dependency review remains partial; builds/tests NOT RUN; source archives not acquired; redistribution not approved. The archived RAG starter is not recommended as a production base. The MCP Apps starter is architecturally relevant to EKTA's connector and widget integration, but source rights are unresolved.

## 9. Initial license evidence observations

These are repository-level observations from public upstream pages, not blanket approval of all transitive dependencies, sample assets, fonts, model weights or hosted services.

| Candidate | Observed license / rights statement | Evidence | Remaining review |
|---|---|---|---|
| Vercel AI SDK | Apache-2.0 | https://github.com/vercel/ai/blob/main/LICENSE | Pin commit; review package dependencies, bundled examples and notices. |
| Vercel Workflow Examples | MIT | https://github.com/vercel/workflow-examples/blob/main/LICENSE | Pin commit; review sample-specific assets and dependencies. |
| Next.js SaaS Starter | GitHub repository listing reports MIT | https://github.com/nextjs/saas-starter | Verify exact LICENSE file at pinned commit and review Stripe/other service dependencies. |
| Lovable generated project code | Lovable states user ownership subject to third-party rights | https://docs.lovable.dev/introduction/faq | Does not establish a blanket license for every community template, asset or dependency. Review each remixed project. |

No candidate above is marked ACQUIRED or commercially cleared by this observation. The machine-readable catalog retains per-entry license evidence and scope notes.

## 8. Lifecycle and evidence semantics

DISCOVERED → IDENTIFIED → RIGHTS_REVIEWED → VERSION_PINNED → ACQUIRED → HASH_VERIFIED → SECURITY_REVIEWED → BUILD_TESTED → VALIDATED → INTEGRATION_APPROVED

Allowed reporting states:

- PASS: exact check executed and evidence recorded.
- FAIL: exact check executed and failed.
- NOT_RUN: no execution evidence exists.
- BLOCKED: execution cannot proceed because a prerequisite or permission is missing.

Asset lifecycle states are independent from quality-test states. An item may be ACQUIRED but NOT_RUN for build validation.

## 10. Next execution increments

1. Complete page-by-page discovery of each gallery with pagination and capture timestamp.
2. Resolve template-to-repository identity and pin default branch/commit.
3. Inspect repository LICENSE, NOTICE, dependency manifests and recent release/activity.
4. Add eligible source archives to the existing SOURCE/RAKE manifest; do not build a parallel downloader.
5. Run isolated install/build/test and capture logs, environment and commit SHA.
6. Score UI resources using the existing Design Resource Atlas rubric, including RTL and accessibility.
7. Map validated templates to UAPGE target profiles and WBR build/test workflows.
8. Add only reusable, rights-cleared modules to the shared component/template library.

## 11. Evidence references

- Google AI Studio Build mode: https://ai.google.dev/gemini-api/docs/aistudio-build-mode
- Google AI plans: https://one.google.com/about/google-ai-plans/
- Google Flow export: https://support.google.com/labs/answer/17571126
- Google Flow project management: https://support.google.com/labs/answer/16935308
- Lovable templates and remix: https://docs.lovable.dev/introduction/faq
- Lovable GitHub sync: https://docs.lovable.dev/integrations/github
- AppDeploy listing: https://chatgpt.com/plugins/plugin_asdk_app_6956e6ff740481919946ceae8e5d6304\n- AppDeploy workflow: https://appdeploy.ai/how-appdeploy-works\n- Lovable public template gallery: https://lovable.dev/templates\n- Lovable public template sitemap: https://lovable.dev/sitemap/templates\n- Lovable template inventory: data/lovable-template-inventory.json\n- Vercel gallery inventory, six category samples, five detail reviews and security/license evidence: data/vercel-template-gallery-inventory.json\n- Supabase quickstart index: https://supabase.com/docs/guides/getting-started\n- Google AI Studio templates: https://aistudio.google.com/templates\n- Google AI Studio template inventory: data/google-ai-studio-template-inventory.json\n- Vercel AI SDK: https://github.com/vercel/ai\n- Vercel Workflow examples: https://github.com/vercel/workflow-examples
- Vercel template gallery: https://vercel.com/templates
- Supabase examples: https://github.com/supabase/supabase/tree/master/examples
- Supabase local/backend architecture: https://supabase.com/docs/guides/getting-started/the-supabase-way-to-build\n- Vercel AI SDK license: https://github.com/vercel/ai/blob/main/LICENSE\n- Vercel Workflow Examples license: https://github.com/vercel/workflow-examples/blob/2fa8bd4a4d3d8d5563162ca2c315e735cd688863/LICENSE\n- RAKE batch 01 manifest: SOURCE/RAKE/development-platform-starters.json\n- RAKE batch 01 workflow: .github/workflows/rake-development-platform-acquisition.yml\n- Next.js SaaS Starter repository: https://github.com/nextjs/saas-starter
