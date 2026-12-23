# Upload-Post Integration Gap Register and Roadmap

Baseline: 2026-12-23  
Repository scope: existing ESPC + ICI.  
Implementation rule: extend current authorities; do not create duplicate registries, archives, approval ledgers or social account models.

## 1. Capability gap register

| ID | Capability | Current EKTA state | Target | Priority | Acceptance evidence |
|---|---|---|---|---|---|
| UPC-001 | Upload-Post account/profile inventory | ChatGPT tool can read; Python client absent | Typed profile and network inventory | P0 | sanitized schema tests + live profile read |
| UPC-002 | Instagram audio metadata | Python read wrapper scaffold; live request blocked by missing capability | Search music/original sounds, normalize metadata | P0 | reconnect + live audio result |
| UPC-003 | Connected Instagram media | Python read wrapper scaffold | Cursor-safe media ingestion into ICI | P0 | paginated fixture tests + live read |
| UPC-004 | Arbitrary Instagram URL intake | ICI URL intake already implemented | Use current ICI pipeline, add URL inspector | P0 | URL corpus tests + live public URL |
| UPC-005 | Stories / tagged posts | ChatGPT tool surface available | Read-only ICI adapter | P1 | permissions, expiry and pagination tests |
| UPC-006 | Business discovery / collaboration | ChatGPT tool surface available | Public profile and invitation ingestion | P1 | visibility and cursor tests |
| UPC-007 | Analytics and audience | ChatGPT tool surface available | Timestamped normalized metric snapshots | P1 | metric mapping and privacy review |
| UPC-008 | Publishing and scheduling | ChatGPT tools available; Python adapter read-only | Approval-gated publish orchestration | P2 | payload-bound approval, idempotency, status reconciliation |
| UPC-009 | Comments and DMs | ChatGPT tools available | Human-approved communication workflows | P2 | recipient binding, content approval, audit |
| UPC-010 | Webhooks | ChatGPT tool surface includes subscription/delivery management | Signed event receiver and replay protection | P2 | signature, replay, tenant isolation tests |
| UPC-011 | Saved posts / Collections | Not exposed by documented Upload-Post Instagram read contract | User export / user-assisted intake | P1 | Instagram export parser and collection provenance |
| UPC-012 | Audio binary archive | No documented full-track download API; previews only | Metadata catalog; licensed/user-owned file archive | P1 | rights manifest + package verification |
| UPC-013 | Social ecosystem federation | Representative platform atlas documented | Native ActivityPub / AT Protocol adapters | P2 | protocol conformance and instance tests |
| UPC-014 | Multi-provider parity | Upload-Post adapter scaffold + Meta IGC | Capability-aware provider routing | P2 | common read contract and provider conformance suite |

## 2. Delivery phases

### Phase A — Read-only foundation
- Complete unit tests against exact repository checkout.
- Add profile inventory and capability probing.
- Add cursor-safe media list wrapper.
- Reconnect Instagram and validate `audio` capability.
- Add normalized audio metadata schema; do not download previews.

### Phase B — ICI acquisition integration
- Map connected media IDs and permalinks to ICI intake records.
- Add user-supplied Instagram URL inspection.
- Reuse current ICI rights gates, acquisition quotas, SHA-256 and provenance.
- Add OCR/ASR/keyframe processing only for media actually available and authorized.
- Add export parser for user-requested Instagram data exports, with Saved/Collections support only where the export format actually contains those records.

### Phase C — Controlled publishing and engagement
- Add approval-ledger binding to exact provider operation, profile, platform, media and payload hash.
- Add scheduled job state machine and idempotency.
- Add explicit review of target platform, plan, capability and content rights.
- Keep DM/comment/AutoDM/SMS in separate communication risk class.

### Phase D — Multi-network and federated adapters
- Prioritize official APIs for YouTube, TikTok, Threads, Facebook, LinkedIn, Pinterest, X and Bluesky.
- Add ActivityPub-compatible networks through Mastodon-compatible API where possible.
- Add AT Protocol for Bluesky and compatible services.
- Add self-hosted media/community targets: Pixelfed, PeerTube, Lemmy, Friendica, Misskey and Funkwhale.
- Use protocol adapters and capability discovery, not platform-name assumptions.

## 3. Acceptance gates

- Every operation has a declared read/write/communicate/destructive class.
- Every provider capability is represented as available, unavailable, unknown or reauth-required.
- Every source item has origin URL, capture time, provider, object ID and provenance.
- Every media asset has MIME, byte size, checksum and rights state.
- Every write has exact-scope approval and idempotency behavior.
- Every live integration test records plan, account type, granted scopes, API version and test timestamp.
- Every test result is labeled PASS / FAIL / NOT RUN / BLOCKED.
- No merge until exact-head CI and repository checks are verified.

## 4. Explicit non-goals

No private Saved collection scraping, bypassing login or platform controls, browser-cookie extraction, proxy rotation, stealth, unlicensed audio distribution, auto-following, unsolicited DMs or automatic canonical knowledge publication.
