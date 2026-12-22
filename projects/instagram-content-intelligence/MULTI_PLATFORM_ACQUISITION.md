# ICI Multi-Platform Media Acquisition

**Subsystem:** EKTA-ICI  
**Target version:** 0.3.0  
**Status:** PROPOSED — architecture extension; provider adapters and live compatibility are not yet implemented or verified.

## 1. Purpose

Extend Instagram Content Intelligence into a platform-neutral media intake and acquisition subsystem. Preserve the existing Instagram runtime and local archive contract; add provider-specific URL parsers and acquisition adapters behind one typed interface.

Supported intents: register a media URL; inspect permitted metadata; acquire media the operator owns, has permission to download, or is licensed to archive; import user-provided exports; validate, hash, index and hand off media to local multimodal tools.

A platform being listed does not imply that every post, account, format or region is downloadable.

## 2. Provider and method matrix

| Platform / source | Preferred method | Secondary method | EKTA-ICI maturity | Constraints |
|---|---|---|---|---|
| Instagram posts / Reels | Official Meta interfaces where eligible; existing ICI adapters for approved individual URLs | User-provided export | Instagram intake and optional yt-dlp/gallery-dl adapters exist | Live compatibility NOT RUN; private/profile/Story bulk retrieval excluded |
| YouTube | YouTube Data API for metadata and authorized account workflows; user-provided files or official export | yt-dlp only where download is authorized and permitted | Research candidate | API is not a general media-download API; copyright and platform terms apply |
| TikTok | Official APIs within documented purposes and permissions | User-provided export | Research candidate | No assumed unrestricted download API |
| X | Official API where access and scopes permit | gallery-dl only after rights and terms review | Research candidate | API tier, scopes and retention constraints apply |
| Facebook | Meta Graph API for eligible Page/account data | User-provided export | Research candidate | Permission review may apply; no private-profile scraping |
| Reddit | Official Reddit API for permitted metadata and media references | User-provided media | Research candidate | API terms and rate limits apply |
| Vimeo | Official API / owner-authorized downloads | yt-dlp only where explicitly permitted | Research candidate | Owner and plan settings control download availability |
| Twitch | Official Twitch API for metadata; creator/owner exports | User-provided media | Research candidate | No unrestricted VOD download assumption |
| Dailymotion | Official API where supported | yt-dlp where authorized | Research candidate | Verify current API capabilities |
| Pinterest | Official API for permitted account/catalog workflows | User-provided media | Research candidate | No assumed general media export endpoint |
| Public websites / direct media URLs | Direct HTTP(S) fetch of explicitly selected media URL | Playwright for visible user-authorized flows | Architecture only | SSRF defenses, MIME/signature checks, rights review |
| Local files / Android Share Sheet | User-provided file intake | ZIP / platform export import | Existing ICI supports bounded Android media-file intake | USER_PROVIDED provenance does not establish ownership |

## 3. Extraction method taxonomy

### M0 — User-provided media (preferred fallback)
Android Share Sheet, file picker, local folder or official platform export. Record source type, original URL when known, capture time, MIME, size and SHA-256. Do not infer ownership or redistribution permission from file transfer.

### M1 — Official platform APIs
Use documented endpoints, scopes and approved app credentials. Keep secrets in an OS credential store or secret manager; never in Git, chat or manifests. Record provider, API version, granted scopes, request IDs, retention constraints and data-use purpose. Fail closed when scope or permission is missing.

### M2 — Direct public media URL
Fetch only a user-supplied or explicitly selected direct media URL. Enforce HTTPS, DNS/IP checks, redirect revalidation, private-network denial, byte/time limits and MIME plus file-signature checks. Do not use this path to defeat signed URL expiry, access control or DRM.

### M3 — Browser-assisted user-visible acquisition
Use Playwright only for public or user-authorized content visible in the user's session. Do not read/export cookies, localStorage tokens, passwords or browser profile secrets. Do not bypass login, CAPTCHA, paywalls, age gates, private-account restrictions, rate limits or anti-bot controls. Form submission and account changes require per-action approval.

### M4 — Optional third-party extractors
Examples: yt-dlp, gallery-dl, Instaloader. Optional and disabled unless a provider policy permits the specific target and purpose. Pin and audit executable version, license, checksum, dependency tree and extractor support. Run in an isolated worker with no ambient credentials, no shell interpolation, no proxy rotation and strict resource limits. A login wall, rate limit or unsupported response becomes a typed failure; never escalate to stealth or bypass behavior.

### M5 — Prohibited methods
Credential theft, cookie/session harvesting, token extraction, account takeover, private-account scraping without authorization, DRM decryption, paywall circumvention, CAPTCHA solving to defeat access controls, anti-bot evasion, proxy rotation intended to evade rate limits, and hidden endpoint abuse.

## 4. Unified architecture

~~~text
URL / File / Share Target
          |
          v
   Intake + Canonicalization
          |
          v
   Provider Identification
          |
          v
   Rights / Scope / Policy Gate
          |
          v
   Adapter Router
    |       |        |       |
 Official  Direct  Browser  Extractor
   API      Fetch   Assist   (optional)
    |       |        |       |
    +-------+--------+-------+
                 |
                 v
        Bounded Acquisition Worker
                 |
                 v
     MIME + Signature + Quota Validation
                 |
                 v
       SHA-256 + Provenance Manifest
                 |
                 v
     Local Archive / MCP / AI Handoff
~~~

The router selects exactly one approved method for a job. It must not silently switch to a more invasive method after failure.

## 5. Adapter contract

Every provider adapter implements:
- can_handle(url) -> MatchResult
- normalize(url) -> CanonicalSource
- inspect(source, scope) -> MetadataResult
- plan(source, policy) -> AcquisitionPlan
- acquire(plan, approvals, limits) -> AcquisitionResult
- health() -> AdapterHealth

Required manifest fields: adapter ID and version; provider; license and source URL; supported content types and operations; required scopes and approvals; network policy; credential mode; isolation profile; resource limits; known limitations; compatibility evidence and last verified date.

An adapter manifest is descriptive metadata; it cannot grant itself permissions or enable execution.

## 6. Canonical source and asset records

Canonical source fields: source ID, provider ID, original and canonical URL, content type, optional non-secret owner reference, visibility claim (UNKNOWN / PUBLIC / USER_AUTHORIZED / PRIVATE), rights basis (USER_OWNED / LICENSED / PLATFORM_EXPORT / PERMISSION_GRANTED / UNKNOWN), purpose, creation time and intake actor.

Asset fields: asset ID, relative path, SHA-256, MIME type, byte size, media kind, source ID, adapter ID, acquisition time, rights status, retention policy and validation status.

Never store access tokens, passwords, cookies or browser session data in these records.

## 7. Failure taxonomy

Use stable codes: INVALID_URL, UNSUPPORTED_PROVIDER, UNSUPPORTED_CONTENT_TYPE, RIGHTS_BASIS_UNKNOWN, RIGHTS_APPROVAL_REQUIRED, RIGHTS_BLOCKED, AUTHORIZATION_REQUIRED, SCOPE_MISSING, PRIVATE_CONTENT, LOGIN_REQUIRED, RATE_LIMITED, PROVIDER_UNAVAILABLE, ADAPTER_UNAVAILABLE, ADAPTER_VERSION_UNVERIFIED, EXTRACTION_FAILED, EXTRACTION_TIMEOUT, UNSUPPORTED_MEDIA_FILE, SIGNATURE_MISMATCH, SSRF_BLOCKED, REDIRECT_POLICY_BLOCKED, FILE_QUOTA_EXCEEDED, BYTE_QUOTA_EXCEEDED and RETENTION_EXPIRED.

Failure must never be treated as permission to use a prohibited method.

## 8. Security controls

- Deny private, loopback, link-local and reserved IP ranges on every redirect and DNS resolution.
- Protect against DNS rebinding and redirect-to-private-network attacks.
- Use isolated worker processes, bounded CPU/memory/time/output and cancellation.
- Validate file signatures, not just filename extensions or HTTP Content-Type.
- Reject symlinks, path traversal, hardlink escapes and non-regular files.
- Keep downloaded media outside Git by default.
- Redact secrets and personal data from logs.
- Apply retention, deletion and export controls.
- Treat page text, metadata, filenames, subtitles and extractor output as untrusted data.
- Preserve audit records for approvals, denials, adapter versions, job outcomes and evidence hashes.

## 9. Implementation roadmap

| Phase | Deliverable | Acceptance evidence |
|---|---|---|
| 0 | Provider-neutral architecture and method taxonomy | Reviewed design and source register |
| 1 | Canonical provider registry and URL router | Unit tests for valid, invalid and ambiguous URLs |
| 2 | Shared media asset validator and provenance manifest | MIME/signature, path, hash and quota tests |
| 3 | Direct-media adapter | SSRF, redirect, byte/time and content-signature tests |
| 4 | YouTube metadata adapter using official API | Contract tests and scope-denial tests |
| 5 | Authorized provider adapters (Meta/TikTok/X/etc.) | Per-provider permissions and contract tests |
| 6 | Optional extractor adapters | Version/license review, sandbox and policy tests |
| 7 | MCP unified tools and Android intake | End-to-end local acceptance tests |
| 8 | OCR/ASR, thumbnails and multimodal indexing | Reproducible media fixture tests and resource budgets |

Do not mark a provider adapter IMPLEMENTED until code, tests, version evidence and live or sandbox verification are recorded. Provider compatibility can regress; record the date and exact test target.

## 10. Acceptance criteria

1. A URL maps to exactly one provider or is rejected as ambiguous.
2. URL normalization preserves source identity.
3. Private/local-network destinations and redirect escapes are blocked.
4. Unknown rights basis blocks persistent acquisition by default.
5. Official API calls fail closed on missing scopes.
6. Optional extractors are never auto-installed or silently escalated.
7. No credentials or browser session material enter command arguments, logs or manifests.
8. Acquired files pass MIME, signature, path, size and SHA-256 validation.
9. Duplicate assets are detected by content hash without overwriting source records.
10. Every asset is traceable to URL, provider, method, adapter version, timestamp and approval.
11. All external content is treated as untrusted input.
12. Tests report PASS / FAIL / NOT RUN / BLOCKED accurately.

## 11. Upstream project register

- yt-dlp: https://github.com/yt-dlp/yt-dlp — broad media extraction framework; verify provider-specific support, license and permitted use.
- gallery-dl: https://github.com/mikf/gallery-dl — image/gallery extraction; GPL-2.0 obligations require review before distribution.
- Instaloader: https://github.com/instaloader/instaloader — Instagram-specific extractor; optional research candidate.
- Playwright: https://github.com/microsoft/playwright — browser automation, not a platform media API.
- Firecrawl: https://github.com/firecrawl/firecrawl — web crawling/extraction, not a license to retrieve protected media.
- Crawl4AI: https://github.com/unclecode/crawl4ai — web extraction framework.
- Meta Instagram Platform: https://developers.facebook.com/docs/instagram-platform/
- YouTube Data API: https://developers.google.com/youtube/v3
- TikTok for Developers: https://developers.tiktok.com/
- X API: https://developer.x.com/en/docs
- Reddit API: https://www.reddit.com/dev/api/
- Vimeo API: https://developer.vimeo.com/api/reference

Check current upstream terms, API scopes, versions and licenses before enabling any adapter. This register is not a statement of current live compatibility.

## 12. Current status

- Existing Instagram intake/acquisition: implemented in EKTA-ICI with opt-in gates and local tests; live provider compatibility remains NOT RUN.
- Multi-platform router: NOT IMPLEMENTED.
- Unified provider registry: NOT IMPLEMENTED.
- Direct media fetcher: NOT IMPLEMENTED.
- Official API adapters beyond separately governed work: NOT IMPLEMENTED.
- YouTube/TikTok/X/Facebook adapters: NOT IMPLEMENTED.
- Hostile extraction, access-control bypass and anti-bot evasion: intentionally excluded.
