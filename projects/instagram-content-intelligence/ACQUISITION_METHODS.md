# Instagram Acquisition Method Assessment

Assessment date: 2026-12-10  
Status: RESEARCHED; compatibility and legal review are not complete.

| Method | Intended use | Strength | Constraint / risk | v0.1 disposition |
|---|---|---|---|---|
| Meta Instagram oEmbed | Render eligible public post/Reel preview | Official interface | Embed-purpose restriction; not a general media export or analytics permission | Preview-only design |
| Instagram Graph API | Access authorized professional-account media and insights | Official, structured, permissioned | Account eligibility, app setup, scopes, review and endpoint limits | Future adapter |
| User-assisted browser | View content the user is authorized to access | Uses user's actual viewing context | Browser automation is fragile; session data is sensitive | Future optional adapter |
| Instaloader | Open-source media and metadata retrieval | Python API and CLI | Unofficial access behavior, login/rate-limit changes and account restrictions | Optional research candidate |
| gallery-dl | Multi-site media extraction | Broad extractor framework | Extractor breakage, GPL-2.0 obligations and authentication requirements | Optional research candidate |
| yt-dlp | Video/media extraction where supported | Mature extractor framework | Instagram support may regress; not a universal API | Optional fallback candidate |
| Apify Actors | Hosted extraction workflows | Managed execution and structured outputs | Third-party processing, actor-specific terms, usage cost and credential exposure | Optional paid provider; disabled |
| Manual upload/export | Analyze content supplied by user | Reliable handoff and explicit user control | Requires user action and local storage | Preferred v0.1 media path |

## Open-source references

- Instaloader: https://github.com/instaloader/instaloader (MIT; verify current release and terms before adoption).
- gallery-dl: https://github.com/mikf/gallery-dl (GPL-2.0; evaluate distribution and integration obligations).
- yt-dlp: https://github.com/yt-dlp/yt-dlp (Unlicense; verify current extractor support and upstream guidance).
- Playwright: https://github.com/microsoft/playwright (Apache-2.0; browser automation framework, not an Instagram data API).
- Apify: https://apify.com/ (hosted platform; individual Actors have separate terms, pricing, and data handling).

## Official reference points

- Instagram oEmbed: https://developers.facebook.com/docs/graph-api/reference/instagram-oembed/
- Graph API oEmbed Post: https://developers.facebook.com/docs/graph-api/reference/oembed-post/
- Instagram Platform: https://developers.facebook.com/docs/instagram-platform/

Meta's current oEmbed documentation describes an embed HTML response. Historical oEmbed guidance explicitly restricts use to front-end embedding and prohibits repurposing returned metadata/content for analytics or persistent extraction. Current API version and terms must be rechecked before implementation; do not infer broader rights from tokenless access or a higher quota.

## Selection rule

Do not select an adapter by raw extraction success alone. Score it against authorization, permitted purpose, account risk, data minimization, local-vs-cloud processing, reliability, cost, maintenance, and license compatibility. If facts are unknown, mark the adapter BLOCKED or NOT_VERIFIED rather than enabling it.
