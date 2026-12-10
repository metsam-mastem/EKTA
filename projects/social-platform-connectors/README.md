# EKTA Social Platform Connectors (ESPC)

Project ID: EKTA-PRJ-ESPC-0001

Project ID: EKTA-PRJ-ESPC-0001

Version 0.3.0 | Project ID: EKTA-PRJ-ESPC-0001  
Status: IMPLEMENTED — OAuth core and security foundation added; automated workflow verification pending; live provider validation NOT RUN.

ESPC provides separate clients for the official Telegram Bot API and Meta Instagram APIs. Shared code is limited to transport, encrypted local credential storage, scoped approvals and normalized errors.

| Component | Responsibility | V0.3 status |
|---|---|---|
| TGC | Telegram Bot API client | Implemented; writes require ledger grant |
| IGC | Instagram Login Graph API client | Implemented, read-only |
| SCP | Shared connector primitives | Implemented |
| CV | AES-256-GCM encrypted credential vault | Implemented |
| APL | SQLite single-use approval ledger | Implemented |
| ILO | Instagram Business Login OAuth core | Implemented; callback hosting remains application responsibility |

## Implemented surface
Telegram: getMe, getUpdates and sendMessage bound to an expiring one-time approval. Instagram: professional-account profile and media-list reads through graph.instagram.com (Instagram Login) with graph.facebook.com available as an explicit legacy host. OAuth core: state generation and one-time validation, authorization URL augmentation using the Business Login Embed URL from Meta App Dashboard, authorization-code exchange, long-lived token exchange and explicit token refresh. Vault: encrypted local storage with scrypt-derived key.

Install the security extra with `python -m pip install -e ".[security]"`. No credentials are required to install or run unit tests.

## OAuth boundary
The application must configure Instagram product and Business Login in Meta App Dashboard, register the exact redirect URI and supply the dashboard-generated Embed URL. ESPC does not host a public callback server or create Meta app credentials. The caller handles the browser redirect and invokes the callback method with returned state and code. Use only permissions required by the selected workflow.

This is not a hosted service, OAuth UI, webhook receiver, polling daemon, full inbox, Instagram publisher or complete provider API implementation. Instagram access depends on professional-account eligibility, Meta app configuration and granted permissions. Real provider calls are NOT RUN.

The approval ledger is a local authorization primitive, not a multi-user identity system. Remote deployment still requires authenticated identities, encrypted server-side key management, tenant isolation, rate limits and operational controls.

## Official references
- [Instagram API with Instagram Login — Business Login](https://developers.facebook.com/docs/instagram-platform/instagram-api-with-instagram-login/business-login)
- [Instagram Platform changelog](https://developers.facebook.com/docs/instagram/platform/instagram-api/changelog/)
- [Graph API versioning](https://developers.facebook.com/docs/graph-api/guides/versioning/)
