# CODE — System Architecture

**Document ID:** EKTA-CODE-ARCH-0001  
**Revision:** 0.1.0  
**Status:** PROPOSED

## 1. Design objectives

- Provide one coherent lifecycle across research, creative production and channel distribution.
- Preserve existing EKTA subsystem ownership and canonical data.
- Support independent products over shared contracts.
- Operate local-first with optional remote adapters.
- Govern publication, rights, cost and external side effects explicitly.
- Keep content, media bytes, channel credentials and analytics evidence in separate security domains.

## 2. Logical planes

| Plane | Responsibility | Authority / boundary |
|---|---|---|
| Experience | Command center, editorial calendar, client/team workspaces | EKTA Studio / UWIA composition; CODE UI is future |
| Content domain | Content item, variants, briefs, revisions, campaign relations | CODE schemas and future domain service |
| Creative production | Scripts, storyboards, scenes, shots, rendering and creative QA | JARYAN Creative Studio |
| Asset metadata | Asset identity, hash, MIME, rights, lineage and storage reference | JARYAN asset contracts; CODE references them |
| Brand governance | Brand profile versions, voice rules, visual tokens and claims | CODE domain records |
| Channel control | Platform/account references, capabilities and constraints | CODE registry; credentials remain in ESPC or provider vault |
| Distribution | Approval, scheduling intent, publication attempts and result | CODE contract; provider calls through ESPC or export adapters |
| Workflow | DAG planning, task delegation and execution policy | Existing Plugin Orchestration and Agent Ecosystem |
| Analytics | Imported metrics, attribution, snapshots and derived KPIs | CODE metric contracts |
| Governance | Rights, privacy, permissions, audit and cost limits | EKTA policies and subsystem-specific controls |

## 3. Reference architecture

~~~text
Web / PWA / Desktop / Android
             |
       CODE Workbench
             |
    CODE Application Facade
             |
   +---------+----------+----------------+
   |         |          |                |
Content   Brand      Channel          Campaign
Service   Service    Registry         Service
   |         |          |                |
   +---------+----------+----------------+
             |
     Workflow Plan (existing Plugin Orchestration)
             |
     Human Approval / Policy Gate
             |
       Distribution Gateway
          /           \
     ESPC adapter   Export adapter
          |              |
    Official APIs   User-assisted publishing
          |
    Publication Ledger
          |
  Metrics Import / Analytics
~~~

This is a logical target topology. CODE services and gateway are not executable services in v0.1.

## 4. Core bounded contexts

### Content Management
Owns content identity, source brief, content type, language, audience, canonical message, revision and lifecycle. It does not own binary media storage or provider credentials.

### Creative Production
JARYAN Creative Studio owns the creative production graph: scripts, storyboards, scenes, shots, rendering and creative asset lineage. CODE references its project/task/asset identities through explicit adapters.

### Brand Governance
Owns versioned brand profiles and rules: voice, terminology, claims, visual token references, prohibited patterns, localization requirements and reviewer roles. A review records the exact brand profile revision used.

### Channel Management
Owns channel/account metadata, capability snapshots and constraints. It does not store raw secrets or assume that a platform offers publish, schedule or analytics APIs.

### Distribution
Owns publication intent, exact approved payload, target account, idempotency key, approval evidence, attempt history and provider result. It must not infer that a scheduled item was published.

### Analytics
Owns imported metric observations with source, collection time, reporting window, dimensions and provenance. Derived metrics retain formulas and source observation references.

## 5. Integration and data authority

- CODE content IDs are canonical only for CODE content records.
- JARYAN project/task/asset IDs remain canonical within JARYAN; store external references, not copied mutable records.
- ESPC connection and credential references remain canonical within ESPC.
- ICI intake IDs and acquisition evidence remain canonical within ICI.
- Agent and workflow identities remain canonical within Agent Ecosystem and Plugin Orchestration.
- Cross-subsystem references include subsystem namespace, stable ID and, where available, revision.
- Do not mirror credentials, large media or entire external subsystem databases into CODE.

## 6. Reliability requirements

- Use idempotency keys for provider-side write operations where supported.
- Persist publication attempts before external invocation.
- Distinguish timeout/unknown outcome from definitive failure; reconcile before retrying.
- Never blindly retry non-idempotent operations.
- Bound retries, request size, media size, execution time and queue depth.
- Record provider request IDs, response class, timestamps and redacted diagnostics.
- Keep scheduling intent separate from provider-side scheduled state.
- Support cancellation before dispatch; in-flight cancellation is best-effort.

## 7. Multi-tenant boundary

Agency and SaaS profiles require authenticated principals, tenant-scoped authorization, tenant-isolated storage and indexes, per-tenant secret management, audit retention, data export/deletion workflows, rate limits and abuse controls. These are prerequisites, not assumed properties of the current local-first EKTA runtime.

## 8. Non-goals

- Reimplementing JARYAN Creative Studio, ESPC, ICI, Plugin Orchestration or Agent Ecosystem.
- Scraping platforms as a substitute for official publishing APIs.
- Guaranteeing universal auto-publishing.
- Treating all platforms as feature-equivalent.
- Storing media payloads, access tokens or user cookies in Git.
- Autonomous public publication without explicit human authorization.
