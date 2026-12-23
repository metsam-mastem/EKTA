# Provider Capability Matrix — 0.3.1

| Capability | Telegram | Instagram Graph API | Upload-Post |
|---|---|---|---|
| Environment credential loading | Implemented | Implemented | Implemented |
| Encrypted vault credential loading | Implemented | Implemented | Planned |
| Read account identity | getMe | Professional profile | Account/profile APIs via connector tools |
| Read media | getUpdates | Media list | Connected profile media list |
| Read Instagram audio metadata | N/A | Not implemented in IGC | Metadata search scaffold |
| Download full Instagram audio | N/A | Not implemented | Not documented; intentionally unsupported |
| Write operation | sendMessage with one-time scoped approval | Not implemented | Not implemented in Python adapter |
| OAuth authorization state | Not applicable to Bot API | Implemented | Hosted provider connection workflow |
| Authorization code exchange | Not applicable | Implemented | Provider-managed |
| Long-lived token exchange | Not applicable | Implemented | Provider-managed |
| Explicit token refresh | Not applicable | Implemented | Provider-managed |
| Webhook / polling worker | Not implemented | Not implemented | Not implemented in Python adapter |
| Comments / insights / publishing | Not implemented | Not implemented | Available in ChatGPT connector tools, capability/plan-gated |
| MCP / REST adapter | Not implemented | Not implemented | REST client scaffold; MCP provided separately by ChatGPT connector |
| Live provider verification | NOT RUN | NOT RUN | BLOCKED for Instagram audio; other reads NOT RUN |

Instagram Login is the default host mode (graph.instagram.com). Legacy Facebook Login can be selected explicitly with INSTAGRAM_GRAPH_HOST=https://graph.facebook.com. Instagram support is limited to eligible professional accounts. It is not a consumer-account scraper and does not provide private-account access.

Upload-Post capabilities vary by profile, network, plan, permission and connection generation. A connected network is not proof of every capability. The ChatGPT connector's wider tool surface is documented separately and is not all implemented by the Python client.
