# MIV Professional Network — Local-first LinkedIn-like layer

Status: **FOUNDATION IMPLEMENTED / DIRECTORY SEARCH TESTED / NETWORK TRANSPORT NOT CONNECTED**

## Product shape

MIV Network is a professional identity and relationship layer, not a generic engagement feed. It connects evidence-backed profiles, work history, skills, projects, collaboration, and controlled discovery.

The system has three separate planes:

1. **Identity plane** — stable MIV identity, unique handle, public/private profile fields, evidence-backed claims and verified links.
2. **Relationship plane** — follow/connection requests, accepted connections, endorsements with evidence, collaboration invitations, blocks and reports.
3. **Activity plane** — project updates, articles, opportunities, comments, reactions and notifications.

These planes must not be collapsed into one giant user record or one social-media table.

## User discovery and search

Every account receives:
- Immutable opaque ID: `miv:<stable-id>` (not a phone number or email).
- Human-readable unique handle: `@handle`.
- Optional federated address: `@handle@domain` when federation is enabled.
- Public profile URL: `/u/<handle>`.

Search accepts:
- Exact MIV ID (best identity match).
- Handle, including `@handle` and federated `@handle@domain`.
- Display name.
- Headline, organization, public location and skills.
- Public project titles.

Search never indexes email, phone, private address, private projects, private evidence or private connection lists. Search results are only from a local authorized directory snapshot; remote discovery is a separate, explicit network request. Do not silently probe remote servers for every keystroke.

The first implementation is a dependency-free deterministic local index in `engine/social/directory.js`. It normalizes Unicode, Persian Yeh/Kaf and combining marks, ranks exact ID/handle matches first, and projects only public fields.

## Local-first and distributed modes

### Standalone / personal
- Runs without a network service.
- One local owner profile and private vault.
- Public profile preview and local search against imported public directory records.
- Export/import signed or checksummed profile bundles.
- No remote discovery, messaging or federation.

### Private community
- A self-hosted MIV node is the authority for its members.
- Local search is fast and private; only public directory fields are indexed.
- Connections and private messages require authenticated API requests.
- SQLite is suitable for the first single-node deployment; use Postgres only when multi-node concurrency or operational requirements justify it.
- Search begins with indexed SQL fields and FTS5; do not introduce Elasticsearch/OpenSearch for an early small network.

### Federated / open network (optional)
- ActivityPub adapter for profile discovery, follows and public activities.
- MIV remains canonical for evidence, credentials, resume versions, privacy grants and owner approvals.
- ActivityPub is transport/interoperability, not the source of truth for private professional records.
- Federation disabled by default; domain allowlist/denylist, rate limits, signed requests, moderation and object visibility policies required before enabling.

## Open-source reuse assessment

| Project | Reuse role | Fit | Decision |
|---|---|---|---|
| GoToSocial | Lightweight ActivityPub server and Mastodon-compatible API | Small Go server, SQLite option, low RAM; microblog/social graph, not professional identity | **Optional federation gateway; do not make core dependency** |
| Mastodon | Mature ActivityPub implementation and ecosystem | Powerful but larger operational footprint and broad social-feed assumptions | Reference/API compatibility target, not embedded core |
| Friendica | Broad federated social networking | More full-featured community/social platform; less minimal for MIV | Evaluate only if a full ready-made social node is needed |
| Hubzilla | Identity-centric, nomadic/federated platform | Interesting identity/channel and access-control concepts | Architecture research; avoid wholesale adoption |
| Yjs | Offline-first collaborative CRDT documents | Good for collaborative portfolio/project docs, not identity or social graph | Add only for real co-editing |
| SQLite FTS5 | Local full-text search | No separate search service | Use for self-hosted node |

### GoToSocial assessment

GoToSocial is written in Go, supports ActivityPub, Mastodon-compatible API, local-only posts and privacy controls. Its documentation reports roughly 250–350 MiB RAM and SQLite support. It is explicitly backend-first, encouraging custom clients. It is still described as beta, and its own documentation notes that a fully private zero-federation mode is not implemented. Therefore it is a useful optional bridge for public social activity, but it does not solve MIV's professional profile schema, evidence model, skills search, resume grants or owner console.

Sources:
- https://github.com/superseriousbusiness/gotosocial
- https://docs.gotosocial.org/en/stable/
- https://docs.gotosocial.org/en/stable/api/
- https://github.com/mastodon/mastodon
- https://github.com/Friendica/Friendica
- https://github.com/Hubzilla/Hubzilla
- https://github.com/yjs/yjs

## Core data model

- `Person`: immutable ID, handle, account status, node authority, createdAt.
- `ProfileVersion`: versioned displayName, headline, summary, locale, public links.
- `Claim`: claim type/value/status, evidence references, verifier and timestamps.
- `Experience`: organization, role, start/end, description, evidence.
- `Skill`: normalized taxonomy ID, self-rating basis, endorsements and evidence.
- `Project`: title, role, contribution, outcome, artifact/evidence references, visibility.
- `Connection`: requester, recipient, state, createdAt, acceptedAt, revokedAt.
- `Follow`: follower, followed, createdAt.
- `Endorsement`: skill, author, evidence/context, visibility, revocation.
- `Post`: author, type, content, audience, attachments, reply policy, createdAt.
- `ShareGrant`: recipient, resource scope, purpose, expiresAt, revokedAt, audit trail.
- `Block` / `Report`: actor, target, reason category, moderation state.
- `Notification`: recipient, event reference, readAt, delivery state.

Use immutable IDs and append-only audit events for consequential state transitions. Never infer identity from display name.

## MVP feature sequence

1. Profile + handle + stable MIV ID.
2. Public directory with search by ID/handle/name/skill/project.
3. Follow and connection request/accept/reject/remove.
4. Evidence-backed experience, skills and project pages.
5. Resume/profile share grants (recipient, purpose, expiry, revoke, audit).
6. Activity stream for project updates and professional posts.
7. Collaboration requests and structured opportunities.
8. Notifications, blocks, reports and moderation console.
9. Optional ActivityPub gateway.
10. Android companion and push delivery after the core API is stable.

## Security and anti-abuse

- Public directory is explicit opt-in; default profile visibility is private.
- Private profiles are not returned as “hidden result” stubs.
- Exact ID/handle search is rate-limited on network endpoints to reduce enumeration.
- Email and phone are never public identifiers or searchable fields.
- Block applies to search, follow, messaging and activity visibility.
- Connection requests are not equivalent to consent for private resume access.
- Share grants are independent of follows/connections.
- Moderation, report appeal and data export/delete are required before public launch.
- No claim of screenshot/copy prevention; use revocable scoped links, expiry, watermark and audit only.

## Implementation boundary

Implemented now:
- Unicode-aware deterministic local search.
- Exact stable ID and handle ranking.
- Public-only filtering and projection.
- Tests for privacy filtering and search behavior.
- JSON Schema contract for public profile records.

Not implemented yet:
- Registration, account recovery, uniqueness service for handles.
- Persistent profile repository or encrypted identity store.
- Server API, authentication, rate limiting, remote directory.
- Connection graph, posts, comments, notifications or moderation UI.
- ActivityPub federation or GoToSocial deployment.
- Production OIDC and Android packaging.

## Acceptance criteria for next increments

- Handle uniqueness is enforced transactionally by the authoritative server.
- Search by exact MIV ID and handle returns one deterministic account.
- Private and blocked accounts never leak through search/autocomplete.
- Local search works with airplane mode enabled.
- FTS5 search is bounded and indexed; large datasets are paginated.
- A connection request never grants resume access.
- Every share grant is independently scoped, expiring and revocable.
- Federation is opt-in and does not export private claims/evidence.
