# KAI Living Companion — EKTA World

**Status:** IMPLEMENTED prototype; browser and accessibility validation NOT RUN.

## What KAI does
KAI is an interface companion embedded in the existing EKTA World map. It is not a general autonomous agent and does not claim sentience. It provides contextual explanations for the currently selected map region and can search the existing EKTA lexical index.

## Entry point
Start the existing local runtime, then open `/world`. KAI appears in the right-hand panel above the selected-region details.

## Interaction
- Select a map region by clicking/tapping its building or moving the explorer near it.
- Press **راهنمای این منطقه** for a context-sensitive explanation of the selected region.
- Enter a topic in the KAI field to search the existing `GET /api/v1/search?q=...&limit=6` endpoint.
- Select a result to open the corresponding `/api/v1/concepts/{id}` or `/api/v1/documents/{id}` record.
- Use the existing map controls and mission checklist as before; KAI is an additive layer and is not required for map navigation.

## State model
| State | Meaning |
|---|---|
| idle | Ready for another request |
| thinking | Interpreting the submitted request |
| researching | Calling the existing local search endpoint |
| guide | Showing context about the selected region |
| blocked | The request asks for a capability not enabled in this prototype or the API is unavailable |

The avatar uses a restrained CSS float animation. The animation is disabled under `prefers-reduced-motion: reduce`. State is also communicated in text, not color or motion alone.

## Agent boundary
The panel displays **PLAN ONLY**. Requests about agents return a clear explanation that the agent runtime is not connected. There is no hidden background execution, shell access, repository write, network write, hardware I/O or autonomous tool loop.

## Data and privacy
KAI search sends the query to the same-origin local EKTA API. No third-party AI service is called by this UI. Mission progress remains in browser localStorage as before; it is not canonical EKTA data. Search results come from the runtime index, while Git remains the source of truth.

## API contract
- `GET /api/v1/search?q={query}&limit=6`
- Response field: `results[]`
- Expected fields used by the UI: `id`, `title`, `kind`
- Result kind `concept` opens `/api/v1/concepts/{id}`; other indexed records open `/api/v1/documents/{id}`.

## Known limitations
- No conversational LLM or persistent personal memory is connected.
- No voice input/output.
- No durable agent queue, orchestrator, approvals UI or task execution.
- No server-side session or user profile.
- Mobile, keyboard-only, screen-reader and reduced-motion behavior still requires manual validation.
