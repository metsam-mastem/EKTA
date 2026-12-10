# EKTA Social Platform Connectors (ESPC)

Project ID: EKTA-PRJ-ESPC-0001

Version 0.1.0 | Project ID: EKTA-PRJ-ESPC-0001  
Status: IMPLEMENTED — connector foundation; live provider validation NOT RUN.

ESPC provides separate clients for the official Telegram Bot API and Meta Instagram Graph API. Shared code is limited to transport, environment configuration, approval enforcement and normalized errors.

| Component | Responsibility | V0.1 status |
|---|---|---|
| TGC | Telegram Bot API client | Implemented |
| IGC | Instagram Graph API client | Implemented, read-only |
| SCP | Shared connector primitives | Implemented |

Documentation: ARCHITECTURE.md, SECURITY.md, USER_GUIDE.md, CAPABILITY_MATRIX.md, OPERATIONS.md and CHANGELOG.md.

V0.1 implements Telegram getMe, getUpdates and approval-gated sendMessage; Instagram professional-account profile and media-list reads. Credentials are loaded from environment variables at runtime. Provider hosts are fixed. Mutations are denied unless explicitly approved.

This is not a hosted service, OAuth onboarding UI, webhook receiver, polling daemon, full inbox, Instagram publisher or complete provider API implementation. Instagram access depends on professional-account eligibility, Meta app configuration and granted permissions. Real provider calls are NOT RUN.

The implementation is additive inside EKTA's existing Python runtime.
