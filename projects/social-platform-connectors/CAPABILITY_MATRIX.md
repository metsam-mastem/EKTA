# Provider Capability Matrix — 0.2.0

| Capability | Telegram | Instagram |
|---|---|---|
| Environment credential loading | Implemented | Implemented |
| Encrypted vault credential loading | Implemented | Implemented |
| Read account identity | getMe | Professional profile |
| Read updates/media | getUpdates | Media list |
| Write operation | sendMessage with one-time scoped approval | Not implemented |
| Durable local approval ledger | Shared SQLite ledger | Shared primitive, no write endpoint |
| OAuth / token refresh | Not implemented | Not implemented |
| Webhook / polling worker | Not implemented | Not implemented |
| Comments / insights / moderation | Not implemented | Not implemented |
| MCP / REST adapter | Not implemented | Not implemented |
| Live provider verification | NOT RUN | NOT RUN |

Instagram support is limited to the official Graph API for eligible professional accounts. It is not a consumer-account scraper and does not provide private-account access. Every additional capability must be mapped to an official endpoint, permission, eligibility condition, data retention rule and test.
