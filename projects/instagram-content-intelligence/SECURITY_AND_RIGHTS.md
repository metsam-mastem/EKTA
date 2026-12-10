# ICI Security, Privacy, and Content Rights

## Data classification

Treat private posts, Stories, account identifiers, downloaded media, captions, comments and user-supplied exports as potentially sensitive personal data. Minimize collection to the exact content the user asks to analyze.

## Mandatory controls

1. Never request Instagram passwords, session cookies, browser profiles or raw access tokens in chat or Git.
2. Keep credentials outside manifests. ICI extractors receive no credentials or browser session material.
3. Do not bypass login, private-account restrictions, age gates, paywalls, rate limits or platform controls.
4. Do not automate likes, comments, follows, messages or publishing.
5. Require a rights/purpose review before persistent storage, redistribution, public indexing or commercial reuse.
6. Keep original URL, capture time, acquisition method, file hashes and source attribution.
7. Keep user media and archive directories outside Git by default; apply retention and deletion rules at the user's direction.
8. For hosted extraction providers, disclose data transfer, provider, region, retention, cost and credential requirements before use.
9. Sanitize HTML and never execute embedded scripts from oEmbed responses.
10. Enforce file-count, MIME, per-file byte, total byte and process-time limits.
11. Run extractors with argument vectors and `shell=False`; ignore local extractor configuration; do not pass cookie or proxy options.
12. Reject symbolic links, path escapes, non-regular files and unsupported media types in the extracted asset tree.
13. MCP server defaults to stdio. Do not expose it on a public interface without authentication, tenant isolation, rate limits, audit and a separate threat model.
14. Local filesystem paths returned by MCP are host-local; do not claim remote ChatGPT access unless a separately secured remote bridge exists.

## Approval semantics

Media acquisition requires two distinct affirmative controls: operator approval for personal-analysis retention and explicit opt-in to an unofficial extractor. These flags are local execution gates, not a legal opinion, proof of ownership or authorization from Meta. Rights-blocked records cannot be acquired.

## Legal and platform policy boundary

Public visibility does not grant copyright ownership or permission to redistribute. The user's ability to view content does not automatically authorize automated collection or commercial reuse. Meta API permissions and permitted-use terms govern official interfaces. Third-party extractor licenses govern software reuse, not rights to the media being retrieved.

## Secret handling

No secret fields are defined in ICI manifests. Do not add credentials to record.json. If an authenticated adapter is proposed, require a separate threat model, authorization contract, secret-store design, revocation procedure and tests before implementation.

## Incident response

On suspected account restriction, token exposure, unauthorized capture or rights complaint: stop the adapter, preserve non-secret diagnostic evidence, revoke exposed credentials through the issuing platform, remove improperly retained assets under applicable retention policy and record the incident without copying secrets.
