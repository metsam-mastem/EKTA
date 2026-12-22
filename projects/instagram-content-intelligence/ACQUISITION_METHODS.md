# Instagram Acquisition Method Assessment

Assessment date: 2026-12-10  
Status: RESEARCHED; live compatibility, platform terms and rights review remain incomplete.

| Method | Intended use | Strength | Constraint / risk | ICI disposition |
|---|---|---|---|---|
| User-provided media | Analyze user-exported image/video | Explicit transfer and stable input | Requires user action | Preferred fallback |
| Meta Instagram Graph API | Authorized professional-account media | Official, structured and permissioned | Account eligibility, scopes, app review and endpoint limits | ESPC foundation exists in separate PR #76; integration pending |
| Instagram oEmbed | Eligible public embed preview | Official interface | Preview-purpose limits; not a general media export API | Preview-only research |
| gallery-dl | Individual post/carousel media | Broad extractor framework | Unofficial access, upstream breakage, GPL-2.0 obligations and terms review | Implemented optional adapter; opt-in required |
| yt-dlp | Individual Reel/video media | Mature extractor framework | Instagram extractor may regress; not a universal API | Implemented optional adapter; opt-in required |
| Instaloader | Media and metadata retrieval | Python API and CLI | Unofficial access behavior, login/rate-limit changes and account restrictions | Research candidate; not implemented |
| User-assisted browser | View content user can legitimately access | Uses user-visible context | Browser automation is fragile; session data is sensitive | Future optional adapter |
| Apify Actors | Hosted extraction workflows | Managed execution and structured outputs | Third-party processing, provider terms, cost and data transfer | Optional paid provider; disabled |

## Implemented adapter execution model

- ICI invokes external executables only when separately installed by the operator.
- Reel defaults to `yt-dlp`; individual post/carousel defaults to `gallery-dl`.
- Extractor configuration files are ignored; browser cookies and proxy settings are not passed.
- Two explicit local flags are required: rights approval for personal analysis/local retention and unofficial-extractor opt-in.
- Extracted files are checked against MIME allowlists and count/byte quotas; SHA-256 is recorded.
- Stories and profile URLs are rejected as automated download targets in this slice.
- The adapter does not attempt a second method when the selected extractor fails.

## Open-source references

- Instaloader: https://github.com/instaloader/instaloader (MIT; verify current release and terms before adoption).
- gallery-dl: https://github.com/mikf/gallery-dl (GPL-2.0; evaluate distribution and integration obligations).
- yt-dlp: https://github.com/yt-dlp/yt-dlp (Unlicense; verify current extractor support and upstream guidance).
- Playwright: https://github.com/microsoft/playwright (Apache-2.0; browser automation framework, not an Instagram data API).
- Apify: https://apify.com/ (hosted platform; individual Actors have separate terms, pricing and data handling).

## Official reference points

- Instagram oEmbed: https://developers.facebook.com/docs/graph-api/reference/instagram-oembed/
- Graph API oEmbed Post: https://developers.facebook.com/docs/graph-api/reference/oembed-post/
- Instagram Platform: https://developers.facebook.com/docs/instagram-platform/

## Selection rule

Do not select an adapter by raw extraction success alone. Score authorization, permitted purpose, account risk, data minimization, local-vs-cloud processing, reliability, cost, maintenance and license compatibility. If facts are unknown, mark the adapter BLOCKED or NOT_VERIFIED rather than enabling it. Public visibility is not copyright permission or authorization for automated collection or commercial reuse.
