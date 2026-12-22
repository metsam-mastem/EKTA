# EKTA Social Platform Connectors

Project: projects/social-platform-connectors  
Current implementation: ESPC 0.3.0

- Architecture: ../projects/social-platform-connectors/ARCHITECTURE.md
- Security: ../projects/social-platform-connectors/SECURITY.md
- User guide: ../projects/social-platform-connectors/USER_GUIDE.md
- Capability matrix: ../projects/social-platform-connectors/CAPABILITY_MATRIX.md
- Operations: ../projects/social-platform-connectors/OPERATIONS.md

V0.3.0 includes Telegram Bot API read methods and a sendMessage operation protected by a payload-bound, short-lived, single-use approval ledger. Instagram Login supports professional-account profile and media-list reads, Business Login OAuth state handling, authorization-code exchange, long-lived token exchange and explicit refresh. Both provider connectors can load credentials from the encrypted local vault.

The OAuth callback HTTP server and browser UI are application responsibilities. Automated test execution, live Telegram validation, live Instagram validation and production deployment must be verified independently. The encrypted vault requires the optional security extra. The local approval ledger does not authenticate requester identity and is not a public multi-user authorization service.
