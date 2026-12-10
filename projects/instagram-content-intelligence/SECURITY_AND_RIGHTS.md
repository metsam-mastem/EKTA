# ICI Security, Privacy, and Content Rights

## Data classification

Treat private posts, Stories, account identifiers, downloaded media, captions, comments, and user-supplied exports as potentially sensitive personal data. Minimize collection to the exact content the user asks to analyze.

## Mandatory controls

1. Never request Instagram passwords, session cookies, browser profiles, or raw access tokens in chat or Git.
2. Keep credentials outside manifests. A future connector must use an OS secret store or environment injection and redact secrets from logs.
3. Do not bypass login, private-account restrictions, age gates, paywalls, rate limits, or platform controls.
4. Do not automate likes, comments, follows, messages, or publishing as part of this subsystem.
5. Require a rights/purpose review before persistent storage, redistribution, public indexing, or commercial reuse.
6. Keep original URL, capture time, acquisition method, file hashes, and source attribution.
7. Keep user media and archive directories outside Git by default; apply retention and deletion rules at the user's direction.
8. For hosted extraction providers, disclose data transfer, provider, region, retention, cost, and credential requirements before use.
9. Sanitize HTML and never execute embedded scripts from oEmbed responses.
10. Enforce file size, MIME, duration, and archive quota limits when media upload is implemented.

## Legal and platform policy boundary

Public visibility does not grant copyright ownership or permission to redistribute. The user's ability to view content does not automatically authorize automated collection or commercial reuse. Meta API permissions and permitted-use terms govern official interfaces. Third-party extractor licenses govern software reuse, not rights to the media being retrieved.

## Secret handling

No secret fields are defined in the v0.1 manifest. Do not add credentials to record.json. If an authenticated adapter is proposed, require a separate threat model, authorization contract, secret-store design, revocation procedure, and tests before implementation.

## Incident response

On suspected account restriction, token exposure, unauthorized capture, or rights complaint: stop the adapter, preserve non-secret diagnostic evidence, revoke exposed credentials through the issuing platform, remove improperly retained assets under applicable retention policy, and record the incident without copying secrets.
