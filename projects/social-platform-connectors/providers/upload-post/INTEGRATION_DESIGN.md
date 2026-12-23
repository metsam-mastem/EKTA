# Upload-Post Integration Design

## 1. Ownership boundaries

```
Upload-Post API
   |
   v
ESPC provider adapter
   |-- account/profile inventory
   |-- media and audio metadata reads
   |-- analytics reads
   |-- guarded publish / engagement operations (future)
   |
   +--> ICI URL intake and media evidence pipeline
   |       |-- URL normalization
   |       |-- rights and acquisition gates
   |       |-- bounded media intake
   |       |-- provenance / SHA-256
   |       +-- multimodal extraction
   |
   +--> EKTA Knowledge Intelligence
           |-- entity resolution
           |-- semantic index
           |-- knowledge graph
           |-- source citations / evidence
           +-- opportunity and decision analysis
```

Do not create a second Instagram archive or independent social account registry. Reuse existing ESPC credentials/transport patterns and ICI intake/acquisition schemas.

## 2. Read-only adapter contract

Implemented in `runtime/ekta_runtime/upload_post.py`:
- `UploadPostClient.from_env()`
- `search_instagram_audio(profile, audio_type, query)`
- `list_instagram_media(profile, limit, cursor)`

Environment variable: `UPLOAD_POST_API_KEY`. It must be supplied at runtime through an approved secret store or process environment. Never commit secrets or signed connect URLs.

Fixed API origin: `https://api.upload-post.com/api`. All calls use HTTPS and a fixed relative route. No arbitrary URL fetch is exposed.

## 3. Next adapter increments

| Priority | Increment | Acceptance evidence |
|---|---|---|
| P0 | Tests and live smoke for read-only client | pytest + sanitized provider response |
| P0 | Audio capability/reconnect state probe | list_users capability + successful audio read |
| P1 | Stories and tagged-post read wrappers | schema tests and permission-aware errors |
| P1 | Business discovery and collaboration wrappers | pagination and privacy tests |
| P1 | Analytics and audience snapshots | normalized metrics with capture timestamps |
| P1 | Upload history/status/scheduled job reads | lifecycle state tests |
| P2 | Write adapter for publish/schedule | payload-bound approval ledger + idempotency |
| P2 | Comment/DM adapter | per-recipient approval, rate limit, audit |
| P2 | Webhook receiver | signature validation, replay protection, tenant binding |
| P3 | Multi-platform connector abstraction | provider capability matrix and conformance tests |

## 4. Security model

- Store API key only in EKTA's encrypted local vault or a deployment secret manager.
- Do not use shell arguments for secrets; do not echo environment values.
- Keep provider base URL fixed and TLS-only.
- Bound request timeout, response size, pagination, retries and concurrency.
- Treat captions, usernames, URLs, media and provider error bodies as untrusted input.
- Never follow preview/media URLs automatically without validating host and purpose.
- Keep write operations out of the initial read-only adapter.
- Future writes require exact payload-bound, short-lived, single-use approval; never reuse an approval token for a changed payload.
- Record minimal audit metadata, never credentials or message contents.
- Respect provider rate limits, reset timestamps, plan limits and platform terms.

## 5. URL processing route

Upload-Post's documented `get_media` route lists media from an already connected profile. It is not a general-purpose Instagram URL resolver.

For a user-supplied Instagram URL:
1. ICI validates and canonicalizes the URL.
2. Attempt an official/authorized provider lookup only when the required API and permissions support that object.
3. Otherwise create an ICI intake record.
4. Use a user-provided export/file or the existing opt-in, rights-gated local acquisition method.
5. Extract caption, OCR, ASR, keyframes and metadata from locally available assets.
6. Store source URL, capture time, adapter, file hash, MIME, size and rights state.
7. Emit knowledge candidates with provenance; no automatic canonical publication.

## 6. Music handling route

1. Query the licensed music catalog or original-sound catalog.
2. Save metadata only: title, artist, audio ID, duration, audio type, preview link, capture time and expiry/TTL if known.
3. Allow the user to preview through the provider's preview link where available.
4. Pass `audio_id` to an Instagram Reel publishing operation only when the account advertises the required capability and the user approved publication.
5. Do not mirror, rehost, package or redistribute copyrighted audio from preview links.
6. Store user-owned/licensed audio only when provenance and rights permit it; use an explicit asset license field.

## 7. URL content analysis

Public Instagram URLs can be processed using ICI's URL intake and eligible public page inspection. Upload-Post itself is not a universal browser. Private posts, Stories after expiry, age-gated pages, login-gated media and rate-limited resources may be inaccessible. No login bypass, cookie harvesting, stealth automation or access-control circumvention is permitted.

## 8. Failure handling

- `401/403`: auth/permission state; stop and request reconnection/permission review.
- `400 instagram_reconnect_required`: issue a reconnect link for the exact profile/network; wait for user confirmation; re-read profile capabilities.
- `429`: respect Retry-After; no retry storm.
- `5xx` / transport: bounded exponential retry only for idempotent reads.
- empty page: record `EMPTY_RESULT`, not `ACCOUNT_EMPTY`.
- malformed schema: quarantine response metadata, do not persist raw secrets or unbounded provider body.

## 9. Explicit non-goals

No private Saved collection scraping, audio piracy, credential extraction, account impersonation, stealth, proxy rotation, rate-limit evasion, automatic posting or public exposure of local media.
