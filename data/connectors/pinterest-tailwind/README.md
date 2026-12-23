# Pinterest / Tailwind inventory

## Scope
Read-only inventory of Pinterest Pins and Tailwind-managed posts for account `@eemeysam` (Tailwind account ID `1664148`).

## Search without Tailwind
The JSON files in this directory are ordinary repository data. Search them with GitHub repository search, local `rg`, `jq`, or any JSON-aware indexer:
- `pinId`: exact Pinterest Pin identifier
- `pinUrl`: direct Pinterest Pin URL
- `title`, `description`: text search
- `destinationUrl`: outbound destination, including UTM parameters
- `boardId`: board membership
- `creativeType`, `isRepin`, `createdAt`: filtering and analysis

Each batch is append-only. A Pin may appear more than once if Pinterest returns it more than once; preserve source records and deduplicate only in a derived index keyed by `pinId` while retaining all observed board memberships.

## Completion protocol
- Source: Tailwind `list_pins`, `pinType=ALL`, page size 250.
- Continue with the stored `extraction.nextCursor` until the API omits `cursor`.
- A short or empty page is not proof of completion while a cursor is present.
- Mark complete only after the terminal response has no cursor.
- Tailwind posts are a separate inventory. `list_posts` statuses are `draft`, `queued`, `sent`, `uploading`, `failed`, and `missed`; record each independently and paginate each status until its cursor is absent.
- Do not infer that the Pinterest inventory is complete from Tailwind post counts.

## Initial observed state (2026-12-23)
- 14 boards returned.
- Cached board pin-count sum: 14,930 (not a unique-pin total).
- First two batches contain 1,494 Pin records across six API pages.
- Extraction remains **INCOMPLETE**; the next cursor is stored in batch 0002.
- Tailwind-managed posts returned zero for each of the six queried statuses in the initial check. This does not imply zero Pinterest Pins.

## Data layout
- `boards/`: board metadata snapshots.
- `inventory/batches/`: append-only raw Pin page batches and resumable cursor.
- Future derived search indexes must retain provenance back to batch file and source page.

## Integrity
Read-only source access. No Pins, boards, schedules, or posts were modified. No credentials or access tokens are stored.
