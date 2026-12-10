# ICI Architecture

## 1. System boundary

ICI is a local-first ingestion and evidence-management subsystem. Its canonical operational records are local JSON manifests and user-controlled media files. EKTA Git stores code, schemas, documentation, tests, and curated research—not private Instagram media or authentication secrets.

## 2. Processing pipeline

    User submits Instagram URL
      -> URL validation and normalization
      -> Local intake manifest
      -> Acquisition route selection
      -> Evidence and rights gate
      -> Media and metadata manifest
      -> OCR / ASR / visual analysis
      -> Review and source-linked findings
      -> ChatGPT handoff package
      -> EKTA archive / research / decision workflow

Acquisition routes are independent: official embed preview, authorized Graph API, user-assisted browser capture, optional extractor, and user-uploaded media.

## 3. Adapter contracts

Each adapter must declare adapter ID and version, upstream URL, license, maintenance signal, supported content types, authentication requirements, permitted purpose, output contract, rate-limit and retry behavior, timeout, failure taxonomy, secret handling, data residency, and reproducible test fixtures.

Adapter selection is capability- and policy-based. A failed adapter may fall back only to another permitted adapter. It must not silently switch to login bypass, proxy rotation, stealth mode, or credential reuse.

## 4. Acquisition priority

1. Direct user-provided image/video/file: preferred for model analysis.
2. Official Meta API where the user owns or administers an eligible professional account and requested fields are authorized.
3. Official oEmbed for an in-product preview only, subject to current Meta permitted-use terms.
4. User-assisted browser capture for content the user can legitimately view; user exports or uploads the resulting media.
5. Optional open-source extractor adapters (Instaloader, gallery-dl, yt-dlp) as best-effort tools, only after rights, terms, and account-risk review. They are not enabled by default.

## 5. Data model

A record identifies one submitted source URL. Assets are separate objects with file hash, MIME type, byte size, origin, capture timestamp, and rights status. Analysis outputs reference asset IDs and source spans; they do not overwrite source evidence.

The record ID is derived from the normalized URL and is stable for the same normalized source. It is not an Instagram post ID and does not prove content identity.

## 6. Storage

Default local archive:

    .ekta/archive/instagram/ICI-<sha256-prefix>/
      record.json
      assets/
      extracted/
      analysis/
      handoff/

Keep .ekta/archive outside Git by default. Do not commit downloaded media, session state, cookies, access tokens, or private content.

## 7. Failure states

INVALID_URL, UNSUPPORTED_URL, NOT_AUTHORIZED, LOGIN_REQUIRED, PRIVATE_CONTENT, RATE_LIMITED, SOURCE_UNAVAILABLE, ADAPTER_UNAVAILABLE, RIGHTS_BLOCKED, MEDIA_NOT_PROVIDED, and EXTRACTION_FAILED must remain distinguishable. A failed fetch is not evidence that the source does not exist.

## 8. Runtime integration

v0.1 exposes a deterministic local CLI intake command. It does not change EKTA's existing read-only runtime contract or introduce a network service. Future API/UI integration requires a separate design, authentication model, storage/retention policy, and acceptance tests.
