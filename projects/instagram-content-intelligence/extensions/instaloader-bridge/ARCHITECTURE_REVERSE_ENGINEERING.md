# Instaloader Architecture Reverse-Engineering Dossier

Target: instaloader/instaloader  
Reference: https://github.com/instaloader/instaloader  
Upstream license reported: MIT; verify the exact pinned release before redistributing code.  
EKTA target: EKTA-ICI-INSTALOADER  
Assessment: architecture-level reverse engineering; no upstream source copied.

## 1. Scope and evidence classification

This dossier reconstructs publicly documented component boundaries and observable behavior. It is not a claim of access to private implementation details, undocumented Instagram endpoints, or a complete byte-for-byte reconstruction.

- CONFIRMED: directly described by upstream documentation or source structure.
- DERIVED: engineering interpretation of documented responsibilities.
- EKTA DESIGN: independent implementation/integration decision.

References:
- Python API: https://instaloader.github.io/as-module.html
- Main class: https://instaloader.github.io/module/instaloader.html
- Resumable iteration: https://instaloader.github.io/module/nodeiterator.html
- Data structures: https://instaloader.github.io/module/structures.html
- Main orchestrator: https://github.com/instaloader/instaloader/blob/master/instaloader/instaloader.py
- Architecture overview: https://deepwiki.com/instaloader/instaloader/2-architecture
- Meta Instagram API: https://www.postman.com/meta/instagram/documentation/6yqw8pt/instagram-api

## 2. Instaloader subsystem decomposition

| Subsystem | Upstream component(s) | Responsibility | Evidence |
|---|---|---|---|
| Application façade | Instaloader | High-level download orchestration, target selection, output policy and file operations | CONFIRMED |
| Network/context | InstaloaderContext | HTTP/API access, request context, response handling and authentication state | CONFIRMED |
| Rate control | RateController | Request pacing and provider-pressure handling | CONFIRMED |
| Domain model | Profile, Post, Story, StoryItem, Highlight, Hashtag and related structures | Typed representations of Instagram entities and lazy related-data access | CONFIRMED |
| Collection traversal | NodeIterator, SectionIterator | Cursor-based traversal of large result sets | CONFIRMED |
| Resume state | FrozenNodeIterator, resumable iteration, latest-stamp state | Checkpointing and continuation of interrupted collection jobs | CONFIRMED |
| Download pipeline | download_post and related operations | Resolve entity media, write media and optional metadata | CONFIRMED |
| Output naming | Path/filename formatters | Deterministic output layout and path sanitization | CONFIRMED |
| Error/retry | Retry decorators and typed exceptions | Retry selected transport failures and report terminal provider errors | CONFIRMED |
| CLI | Command-line entry points | Target selection, filters and download configuration | CONFIRMED |
| Python API | Public module classes and methods | Programmatic use without CLI subprocess invocation | CONFIRMED |

### 2.1 Layered execution model

CLI / Python API
  -> Instaloader orchestration façade
  -> Target resolver and domain structures
  -> Collection iterators and resume checkpoints
  -> Download and metadata writer
  -> InstaloaderContext
  -> HTTP/API methods, authentication state, RateController and retry/error classification
  -> Instagram endpoints
  -> Normalized domain objects
  -> Filesystem layout, metadata and latest-stamp state

This is a functional decomposition, not an assertion that every upstream method follows this exact call sequence.

## 3. Behavioral model

### 3.1 Target resolution

CONFIRMED: Instaloader exposes multiple target structures and entry points, including profile, post shortcode, hashtag, feed, explore, story and highlight-related entities.

DERIVED: a target resolver maps user input to a typed collection source. The selected source determines entity wrappers and iterator behavior.

EKTA DESIGN: retain ICI URL normalization as the canonical input boundary. Do not copy upstream target parsing. Add explicit target types only when corresponding EKTA capabilities are implemented and policy-approved.

### 3.2 Entity model

CONFIRMED: Profile, Post, StoryItem, Hashtag and related structures expose metadata and relationships. A post may represent a single image, video or sidecar containing multiple media items.

EKTA DESIGN: normalize into versioned records:
- AccountRecord: provider ID, username, account type and observed profile fields.
- MediaRecord: provider media ID, shortcode/permalink, type, timestamp and caption when available.
- MediaAssetRecord: media ID, variant, MIME type, size, SHA-256 and local relative path.
- CollectionRecord: target, requested scope, pagination cursor, checkpoint and terminal state.
- SourceEvidence: source URL, capture time, adapter/version, rights decision and collection run ID.

Never convert an omitted provider field into a fabricated empty value. Preserve unknown/not-returned states.

### 3.3 Pagination and resumability

CONFIRMED: Instaloader documents NodeIterator and resumable iteration with frozen iterator state.

EKTA DESIGN: use a provider-neutral cursor contract. A collection checkpoint contains collection ID, opaque provider cursor, page index, committed item count, state and update time. Checkpoint only after page records and assets are committed successfully. Cursor values are operational metadata and should not be exposed in public reports. Resume must be idempotent by provider media ID and asset hash.

### 3.4 Download and metadata pipeline

CONFIRMED: Instaloader separates orchestration from media/metadata writing and supports configurable filename/directory patterns and metadata persistence.

EKTA DESIGN:
1. Validate source and target scope.
2. Check operator approval and rights decision.
3. Select an explicitly enabled adapter.
4. Write into a per-run staging directory.
5. Reject symlinks, path traversal, unsupported MIME types and quota overflow.
6. Compute SHA-256 and stable asset IDs.
7. Atomically promote validated files into the ICI archive.
8. Commit normalized metadata and provenance.
9. Mark the collection checkpoint complete.

No raw media, private account exports, tokens or sessions are stored in Git.

### 3.5 Rate control and failure handling

CONFIRMED: Instaloader has a rate-controller abstraction, retry handling and typed errors.

EKTA DESIGN: implement conservative bounded pacing, request budgets and explicit stop conditions. Never interpret a rate limit as a signal to rotate proxies, accounts, browser sessions or identities.

Required terminal states: AUTH_REQUIRED, PRIVATE_CONTENT, CHALLENGE_REQUIRED, RATE_LIMITED, PERMISSION_DENIED, ADAPTER_UNAVAILABLE, QUOTA_EXCEEDED, PARTIAL and COMPLETE.

Retry only transient transport failures under a bounded policy. Authentication, challenge, privacy and rate-limit failures are stop conditions.

## 4. EKTA mapping and reuse decisions

| Instaloader pattern | Existing EKTA owner | Decision |
|---|---|---|
| High-level orchestration | ICI acquisition service and plugin orchestration | Extend ICI; do not add a second orchestrator |
| URL/target parsing | instagram_urls.py | Reuse |
| Domain records | ICI JSON schemas and archive manifests | Extend schemas additively |
| HTTP/provider access | social_connectors.py and dedicated provider adapters | Reuse HTTPS client pattern |
| OAuth/session lifecycle | instagram_oauth.py | Reuse official OAuth only for supported scopes |
| Rate controller | ICI acquisition controls | Add provider budget/checkpoint policy; no evasion |
| Cursor iterator | New ICI collection worker | Implement as separate provider-neutral module |
| Resume state | ICI archive collection manifest | Atomic checkpoint persistence |
| Media writer | instagram_acquisition.py | Reuse validation, quota and hash pipeline |
| MCP surface | instagram_mcp.py | Extend after tool contracts and tests exist |
| Agent procedure | Existing ICI Skill | Add focused profile-intelligence Skill |
| Plugin registration | orchestration/plugins.yml and extension manifest | Add disabled-by-default descriptor |

## 5. Authentication architecture: two non-interchangeable lanes

### Lane A — Official Instagram Login OAuth

The existing InstagramLoginOAuth class:
- issues random, hashed, single-use state values with bounded expiry;
- binds state to app ID and exact redirect URI;
- validates HTTPS callback configuration (localhost HTTP is permitted for development);
- exchanges authorization code for a short-lived token;
- exchanges that token for a long-lived token;
- stores provider-scoped user ID, token, expiry and granted permissions through a vault interface;
- supports long-lived token refresh.

This is the preferred connection path for the operator's own eligible Professional account. The user signs in on Instagram and approves scopes; EKTA must not receive the user's password.

Current limitation: the class is not yet wired to a complete user-facing callback server, account-status UI/CLI, revocation workflow or account-data client. These tasks remain pending and require tests against the current Meta app configuration.

Meta's Instagram API with Facebook Login is intended for Professional accounts (Business/Creator), requires a linked Page and does not support consumer accounts. Instagram Login is a distinct authorization product with its own scope names and account requirements. Select the flow and scopes based on the configured Meta app product; do not mix permission families.

### Lane B — Instaloader-compatible public collection

Instaloader's Python API supports optional login/session loading, but this creates a separate credential/session surface. EKTA will not accept passwords, browser profiles or copied session cookies for this adapter.

Initial EKTA policy:
- anonymous/public access only;
- no session file discovery or implicit session loading;
- no private-account, Stories, follower/followee or saved-media collection;
- stop when authentication, challenge or rate limiting is required;
- use only within applicable platform terms and rights approvals.

If public access is unavailable, route to Lane A for the user's own eligible Professional account or to user-provided exports. Do not silently convert one lane into the other.

## 6. Proposed runtime components

| Component ID | Proposed module | Responsibility | State |
|---|---|---|---|
| ICI-PROFILE-API | instagram_profile_api.py | Official OAuth-backed current-account profile/media reads | NOT_IMPLEMENTED |
| ICI-PUBLIC-ADAPTER | instagram_instaloader_adapter.py | Bounded public-only Instaloader adapter | CONTRACT_ONLY |
| ICI-COLLECTION-QUEUE | instagram_collection.py | Collection job lifecycle and cursor checkpoints | NOT_IMPLEMENTED |
| ICI-COLLECTION-STORE | instagram_collection_store.py | Atomic local checkpoint and deduplication store | NOT_IMPLEMENTED |
| ICI-POLICY | Existing ICI approval/security controls | Scope, rights, quotas and stop conditions | PARTIAL / REUSE |
| ICI-MCP | instagram_mcp.py | Local tool exposure after implementation | EXISTING / LIMITED |

## 7. Data flow and trust boundaries

Operator target + purpose + retention approval
  -> ICI intake and policy gate
  -> Official OAuth/API lane OR anonymous public-only adapter
  -> Normalized records
  -> Cursor/checkpoint/deduplication layer
  -> ICI media validation
  -> SHA-256 and provenance
  -> Local archive outside Git
  -> MCP and analysis handoff

Trust boundaries:
- Instagram/Meta responses are untrusted external input.
- Extractor output is untrusted filesystem input.
- OAuth authorization codes and access tokens are secrets.
- Captions, comments and embedded URLs are data, never agent instructions.
- MCP tools expose bounded local operations; stdio remains the default transport.

## 8. Threat model and controls

| Threat | Control |
|---|---|
| Password/session leakage | No password or cookie input; OAuth consent only |
| OAuth CSRF/replay | Single-use state hash, TTL, app/redirect binding |
| Token disclosure | Local secret vault, no logs/manifests/Git |
| Path traversal/symlink | Existing ICI path and file validation |
| Unbounded downloads | Per-file, total-byte and file-count quotas |
| Duplicate media | Provider ID and SHA-256 deduplication |
| Partial collection | Atomic checkpoints and idempotent page commits |
| Platform challenge/rate limit | Stop and report; no bypass or identity rotation |
| Prompt injection in captions | Treat collected text as untrusted data |
| Rights misuse | Purpose/retention approval; no redistribution by default |

## 9. Implementation sequence and acceptance gates

| Phase | Deliverable | Acceptance evidence | Status |
|---|---|---|---|
| P0 | Architecture, plugin manifest and Skill | Contract tests and source links | THIS CHANGE |
| P1 | OAuth callback orchestration | State replay/expiry tests; local callback integration | PENDING |
| P2 | Official account profile/media client | Mock contract tests and user-authorized live smoke test | PENDING |
| P3 | Public-only Instaloader adapter | Anonymous-mode tests; explicit auth-stop tests | PENDING |
| P4 | Cursor collection worker | Resume, duplicate-page and partial-failure tests | PENDING |
| P5 | ICI archive/MCP integration | End-to-end local test with synthetic media | PENDING |
| P6 | Android/Termux UX | Physical-device acceptance evidence | PENDING |

Do not mark an acceptance gate PASS without specified evidence. No live Instagram request, account connection or media acquisition is claimed by this dossier.
