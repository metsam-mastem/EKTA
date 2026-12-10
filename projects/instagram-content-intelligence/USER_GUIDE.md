# ICI User Guide

## A. Register a link

From the EKTA repository root:

    python tools/instagram_content_intake.py 'https://www.instagram.com/p/SHORTCODE/'

Supported URL forms include post (/p/), Reel (/reel/ or /reels/), TV (/tv/), Story (/stories/), profile (/username), and Instagram share links where an identifier is present.

The command validates the host and HTTPS scheme, normalizes the URL, derives a deterministic record ID, and writes a local record.json. Repeating the same normalized URL returns the existing record instead of creating a duplicate.

## B. Provide media for analysis

If the Instagram page is accessible only inside the app, use Instagram's own Share, Download, Save, screenshot, or export functions where available, then attach the image or video file to the ChatGPT conversation. Keep the original URL in the message. Do not send passwords, session cookies, or access tokens.

For a carousel, attach each relevant image or the original export. For a Reel, attach the video or a user-created transcript. For a Story, capture it while available and only when authorized to access and retain it.

## C. Request analysis

Example: "Analyze this Instagram post. Separate visible facts from interpretation. Extract text, describe the media, transcribe audible speech where possible, identify claims that need verification, and return source-linked findings."

The assistant can analyze files actually attached or otherwise made accessible in the conversation. A URL alone may expose only a preview, metadata, or public page; access is not guaranteed.

## D. Reuse an archived item

Keep record.json, original assets, and analysis outputs together under the same record directory. When revisiting, provide the record ID and attach or expose the required media again if it is not available in the active conversation. The record manifest is not a copy of the Instagram content.

## E. Failure handling

- INVALID_URL: correct the URL.
- LOGIN_REQUIRED / PRIVATE_CONTENT: use an authorized manual export/upload; do not attempt access-control bypass.
- RATE_LIMITED: stop retries and wait; do not rotate identities or proxies to evade limits.
- SOURCE_UNAVAILABLE: retain the source URL and record the time; retry only under a permitted method.
- MEDIA_NOT_PROVIDED: attach the media or accept a link-only review with explicit limitations.
