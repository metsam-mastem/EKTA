# Provider Capability Matrix — 0.1.0

| Capability | Telegram | Instagram |
|---|---|---|
| Environment credential loading | Implemented | Implemented |
| Read account identity | getMe | Professional profile |
| Read updates/media | getUpdates | Media list |
| Send message / publish | sendMessage with approval | Not implemented |
| Webhook / polling worker | Not implemented | Not implemented |
| OAuth / token refresh | Not implemented | Not implemented |
| Comments / insights / moderation | Not implemented | Not implemented |
| MCP / REST adapter | Not implemented | Not implemented |
| Durable audit / approval ledger | Not implemented | Not implemented |
| Live provider verification | NOT RUN | NOT RUN |

Instagram support is limited to the official Graph API for eligible professional accounts. It is not a consumer-account scraper and does not provide private-account access. Every additional capability must be mapped to an official endpoint, permission, eligibility condition, data retention rule and test.
