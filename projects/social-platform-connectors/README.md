# EKTA Social Platform Connectors (ESPC)

Project ID: EKTA-PRJ-ESPC-0001

Version 0.2.0 | Project ID: EKTA-PRJ-ESPC-0001  
Status: IMPLEMENTED — security layer added; automated workflow verification pending; live provider validation NOT RUN.

ESPC provides separate clients for the official Telegram Bot API and Meta Instagram Graph API. Shared code is limited to transport, encrypted local credential storage, scoped approvals and normalized errors.

| Component | Responsibility | V0.2 status |
|---|---|---|
| TGC | Telegram Bot API client | Implemented; writes require ledger grant |
| IGC | Instagram Graph API client | Implemented, read-only |
| SCP | Shared connector primitives | Implemented |
| CV | AES-256-GCM encrypted credential vault | Implemented |
| APL | SQLite single-use approval ledger | Implemented |

Documentation: ARCHITECTURE.md, SECURITY.md, USER_GUIDE.md, CAPABILITY_MATRIX.md, OPERATIONS.md and CHANGELOG.md.

## Implemented surface
Telegram: getMe, getUpdates and sendMessage bound to an expiring one-time approval. Instagram: professional-account profile and media-list reads. Vault: encrypted local storage with scrypt-derived key. Approval ledger: operation, provider, account, target, payload digest, requester and expiry binding.

Install the security extra with `python -m pip install -e ".[security]"`. No credentials are required to install or run unit tests.

This is not a hosted service, OAuth onboarding UI, webhook receiver, polling daemon, full inbox, Instagram publisher or complete provider API implementation. Instagram access depends on professional-account eligibility, Meta app configuration and granted permissions. Real provider calls are NOT RUN.

The approval ledger is a local authorization primitive, not a multi-user identity system. Remote deployment still requires authenticated identities, encrypted server-side key management, tenant isolation, rate limits, audit retention policy and operational controls.
