# Provider Capability Matrix — 0.3.0

| Capability | Telegram | Instagram |
|---|---|---|
| Environment credential loading | Implemented | Implemented |
| Encrypted vault credential loading | Implemented | Implemented |
| Read account identity | getMe | Professional profile |
| Read updates/media | getUpdates | Media list |
| Write operation | sendMessage with one-time scoped approval | Not implemented |
| Durable local approval ledger | Implemented | Shared primitive; no write endpoint |
| OAuth authorization state | Not applicable to Bot API | Implemented |
| Authorization code exchange | Not applicable | Implemented |
| Long-lived token exchange | Not applicable | Implemented |
| Explicit token refresh | Not applicable | Implemented |
| OAuth callback HTTP server/UI | Not applicable | Not implemented |
| Webhook / polling worker | Not implemented | Not implemented |
| Comments / insights / publishing | Not implemented | Not implemented |
| MCP / REST adapter | Not implemented | Not implemented |
| Live provider verification | NOT RUN | NOT RUN |

Instagram Login is the default host mode (graph.instagram.com). Legacy Facebook Login can be selected explicitly with INSTAGRAM_GRAPH_HOST=https://graph.facebook.com. Instagram support is limited to eligible professional accounts. It is not a consumer-account scraper and does not provide private-account access.
