# Instaloader Intelligence Bridge

Extension ID: EKTA-ICI-INSTALOADER  
Version: 0.1.0  
Status: CONTRACT_IMPLEMENTED / RUNTIME_INTEGRATION_PENDING

This extension adapts selected Instaloader design patterns to EKTA-ICI. It does not copy Instaloader source code or embed its authentication/session machinery.

## Current implementation boundary

- Reuses ICI URL intake, archive, provenance, SHA-256, quota and local MCP capabilities.
- Reuses the existing InstagramLoginOAuth implementation for official Instagram Business Login authorization-code and long-lived-token lifecycle.
- Defines a provider-neutral profile/media discovery contract and a separately gated public-content adapter boundary.
- Provides a portable Skill and machine-readable plugin manifest.
- Does not yet expose OAuth through a user-facing ICI screen or CLI command.
- Does not yet implement the Instaloader runtime adapter, profile pagination worker or profile-level acquisition queue.

This is not a completed live Instagram connector. No account was connected and no live profile extraction was run as part of this change.

## Authentication lanes

| Lane | Intended scope | Authentication | Status |
|---|---|---|---|
| Official Instagram Login | Operator's own eligible Professional account | Meta/Instagram OAuth consent; token in local secret vault | Existing OAuth core; UI/CLI orchestration pending |
| Instaloader-compatible public access | Publicly accessible content only, where permitted | No account credential or browser session supplied by EKTA | Adapter contract only |
| User-provided export/media | Content supplied by operator | No provider login | Existing ICI intake/share-target path |

OAuth access is not a way to authenticate Instaloader. Never pass an OAuth token to Instaloader as a session, and never harvest browser cookies or passwords.

## Account connection procedure

1. Configure an Instagram product in a Meta developer app and enable the correct Instagram Login product.
2. Configure the exact HTTPS callback URI (HTTP only for localhost development) and the Business Login Embed URL.
3. Store the app secret in EKTA's local secret vault under instagram.app_secret; keep app ID, callback URI and embed URL in local runtime configuration.
4. Start the OAuth flow using InstagramLoginOAuth.begin(). The user signs in on Instagram's own authorization page and approves the requested scopes.
5. The callback handler passes returned state and authorization code to complete_callback(). State is single-use, time-limited and bound to app ID and exact redirect URI.
6. The OAuth implementation exchanges the code, obtains a long-lived token, and stores token, provider-scoped user ID, expiry and granted permissions in the configured vault.
7. Refresh only through the supported refresh-token operation. Never print, export or commit tokens.
8. Verify the connected account and granted scopes before enabling data operations.

The OAuth class exists in runtime/ekta_runtime/instagram_oauth.py; a production-ready callback server, connection status screen, revocation workflow and account-data client remain pending integration and acceptance tests.

## Existing local ICI runtime

Install the optional MCP dependency and start the local stdio server with:
- python -m pip install -e ".[instagram-mcp]"
- python -m ekta_runtime.instagram_mcp

This is a repository-native extension package, not a separately published ChatGPT plugin. The manifest is a design/registration contract; it does not install dependencies or activate network access by itself.

## Safety and data handling

- Never request passwords, session cookies, browser profiles or raw tokens in chat.
- Never bypass private-account restrictions, login gates, age gates, rate limits or platform controls.
- Public visibility is not copyright permission or permission for commercial reuse.
- Keep media and account tokens outside Git. Only code, schemas, documentation and synthetic fixtures belong in this repository.
- Stop on login-required, private-content, challenge, checkpoint or rate-limit responses.
- All profile-level collection must be bounded, resumable, provenance-preserving and explicitly approved for purpose and retention.

See ARCHITECTURE_REVERSE_ENGINEERING.md and ../../skills/instaloader-profile-intelligence/SKILL.md.
