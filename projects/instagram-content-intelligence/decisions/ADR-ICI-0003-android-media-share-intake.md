# ADR-ICI-0003: Android Share Target media-file intake

- Status: PROPOSED
- Date: 2026-12-10
- Scope: EKTA-ICI v0.4

## Context

The v0.3 Android PWA Share Target registers Instagram URLs but does not receive media bytes. A share source may provide one or more files together with the source URL. The intake boundary must preserve URL-only compatibility while preventing unbounded uploads, unsafe file types and arbitrary filesystem paths.

## Decision

1. Keep the Share Target local-first and loopback-only.
2. Add a dedicated `POST /ici/share-media` endpoint using multipart/form-data.
3. Accept URL-only payloads as well as URL-plus-file payloads.
4. Accept only JPEG, PNG, WebP, GIF, AVIF, MP4, WebM and QuickTime media.
5. Enforce a 25 MiB request cap, 20 MiB per-file cap and eight-file maximum.
6. Validate declared MIME types against basic file signatures before persistence.
7. Generate storage names and asset IDs on the server; never use client filenames as filesystem paths.
8. Record SHA-256, byte size, MIME type, original display filename, capture method and `USER_PROVIDED` status.
9. Keep received assets under the associated ICI record and outside Git.
10. Preserve separate acquisition/rights gates for any later automated extraction. Receiving a file does not establish ownership or grant redistribution rights.

## Consequences

- Compatible Android share sources can transfer media directly into the local ICI record.
- Sources that provide only a URL continue to work.
- Sources that do not send both an Instagram URL and a media file cannot use the combined media path; a future explicit local file-attach UI may cover that case.
- Physical Android compatibility remains an acceptance-test requirement.
- The endpoint does not fetch Instagram content, bypass access controls or use account credentials.

## Verification

Automated tests cover multipart parsing, supported and mismatched MIME/signature combinations, URL-only compatibility, local persistence, SHA-256 metadata, asset download and loopback restrictions. Real-device and real-Instagram share payload validation remain NOT RUN.
