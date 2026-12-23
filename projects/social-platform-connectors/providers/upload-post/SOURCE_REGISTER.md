# Upload-Post and Social Ecosystem Source Register

Assessment date: 2026-12-23. Prefer primary vendor documentation and repository source over third-party summaries.

| Source | Class | Supports |
|---|---|---|
| https://docs.upload-post.com/api/reference/ | Vendor API reference | Endpoint families, supported operations and capability behavior |
| https://docs.upload-post.com/api/instagram-media | Vendor API reference | Connected-profile media list and pagination |
| https://docs.upload-post.com/api/upload-video/ | Vendor API reference | Video publishing and Instagram audio ID parameters |
| https://docs.upload-post.com/api/changelog | Vendor changelog | Feature introduction dates and connection-version requirements |
| https://www.upload-post.com/pricing/ | Vendor pricing | Plan entitlements; must be checked at use time |
| https://developers.facebook.com/docs/instagram-platform/ | Official platform documentation | Instagram API and authorization constraints |
| https://developers.facebook.com/docs/insights/overview | Official platform documentation | Insights API permissions and access levels |
| https://developers.facebook.com/documentation/business-messaging/instagram-messaging | Official platform documentation | Instagram business messaging |
| https://developers.tiktok.com/docs/en/content-posting-api-overview | Official platform documentation | TikTok direct posting, draft upload and music constraints |
| https://developers.tiktok.com/docs/en/content-posting-api-add-music | Official platform documentation | Commercial Music Library integration |
| https://developers.tiktok.com/docs/en/content-posting-api-reference-get-popular-tracks | Official platform documentation | Trending track metadata and preview URLs |
| https://github.com/inovector/mixpost | Open-source repository | Self-hosted social management |
| https://github.com/gitroomhq/postiz-app | Open-source repository | Social scheduling platform |
| https://github.com/mastodon/mastodon | Open-source repository | Federated social network |
| https://github.com/pixelfed/pixelfed | Open-source repository | Federated photo-sharing platform |
| https://github.com/Chocobozzz/PeerTube | Open-source repository | Federated video platform |
| https://github.com/LemmyNet/lemmy | Open-source repository | Federated communities |
| https://github.com/friendica/friendica | Open-source repository | Federated social aggregator |
| https://socialwebfoundation.org/join/ | Ecosystem directory | Mastodon, Pixelfed, PeerTube, Funkwhale and Lemmy categories |

## Evidence notes

- The Upload-Post API reference documents Instagram audio metadata lookup and a preview link. It does not document a full-catalog audio download endpoint.
- Upload-Post's API changelog records Instagram music on Reels and capability-specific reconnection requirements in December 2026.
- Meta's Insights API requires appropriate access levels and permissions; connector presence does not guarantee every metric is available.
- TikTok's Content Posting API distinguishes direct publishing from draft upload; music support is scoped to the Commercial Music Library and direct posting requirements.
- Open-source project names and repository URLs are discovery leads. Check each repository's current license, maintenance status, release, supported networks and security advisories before adopting code.
