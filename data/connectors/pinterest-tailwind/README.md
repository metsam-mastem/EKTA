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
- Cached board pin-count sum: 14,930 (not a unique-pin total; 497 higher than the 14,433 API records, discrepancy unresolved).
- 14,433 Pin records with 14,433 unique `pinId` values were fetched across 60 non-terminal data pages; page 61 returned zero records and no cursor.
- Extraction is **COMPLETE_FOR_LIST_PINS_API** as of 2026-12-23. See `inventory/manifest.json` for the batch ledger and limitations.
- Tailwind-managed posts returned zero for each of the six queried statuses. This does not imply zero Pinterest Pins.
- One `destinationUrl` field was redacted after GitHub secret scanning flagged a credential-like pattern.

## Data layout
- `boards/`: board metadata snapshots.
- `inventory/batches/`: append-only raw Pin page batches and resumable cursor.
- Future derived search indexes must retain provenance back to batch file and source page.

## Integrity
Read-only source access. No Pins, boards, schedules, or posts were modified. No credentials or access tokens are stored.

## Offline search CLI

From the repository root, run:

```bash
python data/connectors/pinterest-tailwind/tools/search.py --pin-id 362610207522901324
python data/connectors/pinterest-tailwind/tools/search.py --query "MIDI sequencer"
python data/connectors/pinterest-tailwind/tools/search.py --board-id 362610276187576938 --limit 250
python data/connectors/pinterest-tailwind/tools/search.py --url "example.com" --json
```

The CLI reads the checked-in JSON batches and board snapshot only; it does not call Tailwind or Pinterest. Validation status for this CLI in the current extraction run: **NOT RUN**.
