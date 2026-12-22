# CODE — Product and Service Catalog

**Revision:** 0.1.0  
**Status:** PROPOSED portfolio

## Product portfolio

| Product ID | Product | Primary scope | Customer | Revenue hypothesis |
|---|---|---|---|---|
| CODE-PROD-001 | ContentOS | Briefs, editorial calendar, content records, tasks, review and delivery | Creators, teams, agencies | Seat/workspace subscription |
| CODE-PROD-002 | ChannelOS | Channel/account inventory, capability matrix, connection health and constraints | Creators, brands, agencies | Workspace subscription |
| CODE-PROD-003 | BrandSync | Versioned brand profile, voice, terminology and consistency review | SMBs, brands, agencies | Brand subscription / setup fee |
| CODE-PROD-004 | MediaVault | Asset metadata, lineage, rights, hashes and storage references | Studios, agencies, teams | Storage tier / workspace subscription |
| CODE-PROD-005 | ContentFlow | Reusable production, review and distribution workflows | Agencies, operations teams | Workflow tier / usage |
| CODE-PROD-006 | Content Repurposer | Transform approved source material into channel-specific variants | Creators, publishers, agencies | Credits / subscription |
| CODE-PROD-007 | Distribution Intelligence | Channel/campaign performance, comparison and recommendations | Brands, agencies | Analytics subscription |
| CODE-PROD-008 | Campaign Operations | Campaign plan, deliverables, approvals, schedule and measurement | Marketing teams, agencies | Per-campaign / subscription |
| CODE-PROD-009 | Content QA | Brand, format, metadata, accessibility and rights checklist | Publishers, agencies | Per-seat / API usage |
| CODE-PROD-010 | CODE API & Adapter SDK | Content, channel, workflow and publication contracts | Developers, SaaS providers | API usage; license approval required |

Product IDs are proposed identifiers and must be registered before being treated as permanent canonical IDs.

## Managed services

| Service ID | Service | Deliverable | Commercial unit |
|---|---|---|---|
| CODE-SVC-001 | Content production | Approved text/image/audio/video deliverables | Project or monthly retainer |
| CODE-SVC-002 | Channel operations | Editorial planning, scheduling and publication operations | Channel/month |
| CODE-SVC-003 | Brand content system | Brand profile, templates and governance rules | Initial setup + maintenance |
| CODE-SVC-004 | Content repurposing | Multi-format/channel derivatives from client-owned source | Source asset / output bundle |
| CODE-SVC-005 | Content audit | Quality, consistency, rights and performance findings | Audit/report |
| CODE-SVC-006 | Automation implementation | Configured workflows and adapter setup | Fixed-scope project |
| CODE-SVC-007 | Analytics reporting | Evidence-backed campaign and channel report | Monthly report |
| CODE-SVC-008 | White-label operations | Configured workspace and operating procedures | Setup + recurring license |

## Independent tools

- Editorial Calendar — content slots and status.
- Brief Builder — objective, audience, message, deliverables and constraints.
- Caption / Copy Lab — text variants with brand-profile reference.
- Format Matrix — platform-specific dimensions, duration, text and media constraints.
- UTM Builder — campaign URL parameters.
- Publish Checklist — account, rights, payload, approval and timing checks.
- Content Diff — compare revisions and channel variants.
- Asset Manifest Builder — checksums, lineage and rights metadata.
- Cost Calculator — labor, model usage, media processing and distribution costs.
- Campaign Tracker — deliverables, milestones and performance evidence.

These are proposed capabilities, not implemented tools.

## Product packaging principles

1. Start with one shared content record and optional feature modules; avoid separate databases per product.
2. Sell a managed service before building expensive automation where demand is unproven.
3. Keep local-only functionality available where technically feasible.
4. Meter expensive model, rendering, storage and provider operations separately.
5. Never bundle third-party API fees or cloud inference as unlimited usage.
6. Make export and data portability part of the product contract.
7. Keep agency multi-tenancy and white-label deployment behind security acceptance gates.

## MVP commercial wedge

The initial offer should be a managed Content Operations Package for a small business: monthly editorial plan, a defined number of approved content assets, channel-specific adaptations, human-reviewed publishing assistance and a concise performance report.

Do not promise automated publishing to every platform. Sell the operational outcome and disclose which channels use official adapters versus manual handoff.

## Validation metrics

- Qualified leads and paid-pilot conversion.
- Delivery hours per approved asset.
- Revision/rework rate.
- Cost per deliverable and gross margin.
- On-time delivery rate.
- Client retention and expansion.
- Share of tasks completed through reusable workflows.
- Provider publishing success rate, measured only for supported operations.
