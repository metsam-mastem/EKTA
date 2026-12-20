# SOURCE acquisition artifact retention register — 2026-12-20

**Purpose:** identify the temporary GitHub Actions artifacts that hold the 50 acquired curated repository snapshots. This register is metadata only; it does not copy the archives into Git.

**Ledger evidence:** 50/50 repositories, 11 acquisition batches, 3.138 GiB reported source archive payload, including the corrected Ardour Git-worktree snapshot.

**Retention:** all 11 artifacts were reported as unexpired when inspected on 2026-12-20. Expiry is approximately 2027-01-16 UTC. Treat the expiry timestamp returned by GitHub as authoritative and migrate before then.

| Batch | Workflow run | Artifact ID | Artifact name | GitHub artifact ZIP bytes | Expires UTC |
|---:|---:|---:|---|---:|---|
| 0 | 50033242623 | 17103999422 | ekta-source-batch-0-50033242623 | 334,731,702 | 2027-01-16 10:38:04 |
| 5 | 50033242623 | 17105857475 | ekta-source-batch-5-50033242623 | 236,143,185 | 2027-01-16 10:39:08 |
| 10 | 50033242623 | 17105696944 | ekta-source-batch-10-50033242623 | 985,345,076 | 2027-01-16 10:41:42 |
| 15 | 50033242623 | 17106431423 | ekta-source-batch-15-50033242623 | 2,047,410,537 | 2027-01-16 10:46:19 |
| Ardour special | 50034882788 | 17106530943 | ekta-ardour-source-50034882788 | 46,663,905 | 2027-01-16 10:47:24 |
| 20 | 50035128982 | 17107376099 | ekta-source-batch-20-50035128982 | 505,728,154 | 2027-01-16 10:49:15 |
| 25 | 50035128982 | 17107351500 | ekta-source-batch-25-50035128982 | 592,845,969 | 2027-01-16 10:51:17 |
| 30 | 50035128982 | 17107710213 | ekta-source-batch-30-50035128982 | 633,383,125 | 2027-01-16 10:53:03 |
| 35 | 50035128982 | 17107307393 | ekta-source-batch-35-50035128982 | 227,018,621 | 2027-01-16 10:54:05 |
| 40 | 50035128982 | 17105704913 | ekta-source-batch-40-50035128982 | 865,055,967 | 2027-01-16 10:56:36 |
| 45 | 50035128982 | 17106537750 | ekta-source-batch-45-50035128982 | 90,589,581 | 2027-01-16 10:57:37 |

**Transport-size note:** the 11 GitHub artifact ZIP sizes total 6,564,915,822 bytes (approximately 6.114 GiB). The acquisition ledger separately reports 3.138 GiB of source archive payload. These are different measurement layers; do not treat them as interchangeable. Reconcile per-batch manifests and archive hashes during migration.

## Required preservation procedure

1. Download each artifact by its exact ID from the associated Actions run.
2. Verify the GitHub artifact ZIP digest where available.
3. Extract the artifact in a staging area; do not execute archive contents.
4. Verify each inner archive against the SHA-256 values in the acquisition ledger.
5. Import verified inner archives into the configured content-addressed durable store.
6. Verify restore from the durable store before allowing the temporary Actions artifacts to expire.
7. Keep this register and the source acquisition ledger in Git; keep large payloads outside ordinary Git history.

**Current state:** TEMPORARY_ACTIONS_STORAGE; durable migration and restore drill are not evidenced by this register.


## Separate integrity-ledger artifact

The aggregate acquisition ledger is also preserved as a separate Actions artifact: run 50599498912, artifact ID 17355550957, name ekta-source-integrity-ledger-50599498912, 7,053 bytes, expiry 2027-01-19 08:06:52 UTC. The preservation workflow downloads this ledger alongside the 11 batch artifacts.
