# Screenshot Sequence and Overlap Analysis

## Source filename order

The four files were received as screen_1 through screen_4. Preserve that order in the manifest and all provenance records.

## Inferred reading order

Visual labels show an alphabetical progression that differs from supplied file order:

| Reading position | File | Approximate label range |
|---:|---|---|
| 1 | screen_4.jpg | A–C plus Persian/system labels |
| 2 | screen_3.jpg | C–L |
| 3 | screen_2.jpg | L–R |
| 4 | screen_1.jpg | R–Z and numeric tail |

Therefore the likely continuous reading order is **screen_4 → screen_3 → screen_2 → screen_1**.

## Why this matters

- The source filenames must not be renamed to imply a new capture order.
- Use `supplied_file_order` for provenance and `inferred_alphabetical_order` for navigation.
- Repeated labels at the C, L and R boundaries may represent overlap, separate apps with similar names, or multiple editions.
- Do not deduplicate across screenshots until icon crop and package identity have been compared.
- If the exact same icon/label appears in adjacent images, retain both observations and link them with a duplicate/overlap relation.

## Remaining checks

1. Confirm the last visible labels in each screenshot against the first labels of the next inferred segment.
2. Identify exact overlap rows and coordinates.
3. Distinguish alphabet navigation markers and folder labels from app icons.
4. Reconcile all icon crops with the 832-row candidate observation ledger.
