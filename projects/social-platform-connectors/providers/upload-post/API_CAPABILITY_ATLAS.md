# Upload-Post API Capability Atlas

Assessment date: 2026-12-23  
Evidence class: vendor API documentation + ChatGPT connector tool contracts inspected in this session.  
Reverse-engineering method: black-box contract analysis. No private implementation, internal source code, database, or proprietary infrastructure was accessed.

## 1. Product architecture

Upload-Post provides a hosted social-account orchestration layer with:
- profiles as logical containers for one or more social accounts;
- OAuth/account connection and reconnection workflows;
- publishing APIs for text, images, carousels, videos and platform-native documents;
- scheduling, queueing, upload status and publication history;
- read APIs for account media, analytics, audiences and platform-specific objects;
- comments, replies, direct messages and account management where supported;
- webhook/status and integration surfaces;
- plans, quotas, usage limits and capability-dependent behavior.

The ChatGPT connector adds a tool-discovery/action layer on top of the provider. The API key REST surface and ChatGPT's connected-plugin session should be treated as separate credential contexts.

## 2. Profile and account lifecycle

| Operation | Function | EKTA mapping |
|---|---|---|
| Account info | Validate session, plan and usage | Provider health / quota probe |
| List profiles | Resolve exact profile names and connected networks | Connection inventory |
| Create profile | Create isolated profile container | Tenant/profile provisioning |
| Connect/reconnect | OAuth/account authorization in hosted browser | Human approval boundary |
| Generate JWT | Embedded/white-label connection workflow | Future delegated onboarding |
| Validate JWT | Validate issued connection token | Integration verification |
| Delete profile | Destructive disconnect operation | Disabled by default; explicit approval required |

Never invent profile identifiers. Resolve them from the provider. Reconnect requirements are capability-specific; a connection can support publishing while lacking a newer read or audio permission.

## 3. Publishing and scheduling

| Surface | Operation family | Main concerns |
|---|---|---|
| Text | text posts, link preview, first comment | Platform-specific length and link behavior |
| Images | single image / carousel | File transfer, ordering, MIME, dimensions |
| Video | video, Reel, Story, native platform variants | Duration, codec, cover, media type |
| Documents | native LinkedIn PDF/PPT/DOC | Platform scope and title requirements |
| Scheduling | scheduled date, timezone | UTC conversion and idempotency |
| Queue | add to queue, queue slots | Queue capacity and profile schedule |
| Status | async request status | Polling cadence and terminal state |
| Scheduled jobs | list, inspect, edit, cancel | Cancellation is a state mutation |
| History | publication history | Source-of-truth and pagination |
| Retry | retry failed platforms | Retry only failed targets; idempotency |
| Unpublish/edit/repost | platform-dependent mutations | Not all networks expose all operations |

## 4. Read and intelligence operations

| Operation family | Representative data | EKTA use |
|---|---|---|
| Account media | recent posts, media URLs, IDs, captions, timestamps | ICI source discovery |
| Account analytics | followers, views, reach, engagement | Performance warehouse |
| Post analytics | per-post counters, watch-time/retention where available | Content evaluation |
| Cached analytics | previously fetched metric snapshots | Lower-cost longitudinal analysis |
| Audience | countries, cities, ages, genders, activity by hour | Audience segmentation; minimize sensitive inference |
| Platform metric registry | metric names and availability | Typed metric adapters |
| Suggestions | hashtags / keywords where supported | Topic research |
| Instagram Stories | current/last-24-hour Stories | Time-bounded intake |
| Instagram tagged posts | public posts tagging connected account | Mention discovery |
| Instagram business discovery | public professional profile and recent public posts | Competitive/public-account research |
| Instagram collaboration invites | invitations to co-author | Collaboration workflow |
| Instagram collaborative media | posts co-authored by connected account | Content inventory |
| Instagram audio | licensed tracks and original sounds; trending/search/single item | Music metadata and Reel composition |
| Instagram poll | poll options and vote shares for eligible published posts | Engagement analytics |
| Instagram prompt responses | responses to comment prompts | Audience interaction |
| Instagram copyright check | matching segments/policy for owned published videos/Reels | Pre/post-publication risk signal |

Availability depends on platform, account type, granted permissions, connection age, plan and rate limits. Empty data is not proof that the account has no such data.

## 5. Engagement and messaging

Tool families include comment listing, comment replies/actions, public replies, likes/actions, Instagram and other platform DMs, inbox conversation listing, webhook events, WhatsApp Business management and platform-specific messaging settings. These are write-capable and can contact real users. EKTA must keep them behind exact-scope, per-action approval and audit evidence.

## 6. Platform-specific management

The connector exposes additional operations for selected platform-native resources, including Facebook Pages, LinkedIn Pages, Pinterest boards, YouTube playlists/comments, Instagram profile messaging controls, WhatsApp Business profiles/templates/flows and X lists/search/bookmarks. A feature advertised for one platform must not be generalized to all networks.

## 7. Music: precise semantics

Instagram audio read returns metadata such as:
- `audio_id`
- `title`
- `display_artist`
- `duration_in_ms`
- `audio_type` (`music` or `original_sound`)
- `on_platform_audio_preview_link`
- account/platform metadata where supplied

Use `audio_id` as a reference when publishing a Reel with the matching platform option. The preview URL is a playback/preview resource, not a license grant, permanent archive URL, or guaranteed full-length master file. Preview links may expire. The documented Upload-Post contract does not promise a bulk-download endpoint for the full audio catalog.

## 8. Errors and operational states

Normalize and preserve provider error codes, especially:
- `instagram_reconnect_required`
- `instagram_permission_missing`
- `instagram_rate_limited`
- `reauth_required`
- `tiktok_reconnect_required`
- `platform_not_connected`
- `profile_not_found`
- plan/quota-limit errors
- asynchronous upload terminal and retryable states

Do not blindly retry authentication, permission, plan or rate-limit failures. Respect Retry-After and provider reset timestamps.

## 9. Plan and capability constraints

Plan entitlements are not equivalent to platform OAuth permissions. A platform may be connected but publishing may be blocked by plan. A feature may be blocked because the connection predates a new scope even when ordinary publishing still works. Maintain separate dimensions:
1. account connection;
2. granted provider permissions/capabilities;
3. plan entitlement;
4. platform eligibility;
5. operation-specific rate/usage budget.

## 10. Verified session observations (2026-12-23)

- Upload-Post session token valid.
- Profile: `default`.
- Instagram handle: `meysam_masyem`.
- Instagram connection reports publish, comments, messages and insights capabilities.
- Instagram audio request returned HTTP 400 / `instagram_reconnect_required`; the current connection does not advertise `audio`.
- Instagram account media read returned an empty media list in the tested page; this is not evidence that the account is empty.
- Free plan does not include TikTok publishing according to the provider response; connection and publishing entitlement remain separate.
- A signed Instagram reconnect link was generated for profile `default`; it is valid for 48 hours. Do not store the signed token in this repository.

## 11. Not established

- Reading Instagram Saved posts or Collections through Upload-Post.
- Downloading full licensed music tracks.
- Bulk exporting all media from every connected network.
- Universal URL resolution for arbitrary private/restricted social URLs.
- Uniform API support for every platform operation.
- Live behavior under every account type, region, plan and app-review state.
