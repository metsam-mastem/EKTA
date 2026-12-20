# EKTA Resource Vault — measured launch report

- **Run:** [GitHub Actions #2](https://github.com/metsam-mastem/EKTA/actions/runs/50685076443)
- **Completed:** 2026-12-20 21:56 UTC
- **Result:** PASS
- **Artifact:** [ekta-resource-launch](https://github.com/metsam-mastem/EKTA/actions/runs/50685076443/artifacts/17389927388)
- **Artifact size:** 95,216,616 bytes (90.79 MiB)
- **Combined inner bundle:** 95,185,335 bytes (90.76 MiB)
- **Actual source payload downloaded:** 49,244,032 bytes (46.96 MiB)
- **Design compressed bundle:** 47,584,208 bytes (45.38 MiB)
- **Office downloaded payload:** 0 bytes; 30 catalog entries were processed as link-only because no validated direct archive URLs are configured.
- **Design archive failures:** 0 of 6.

## Downloaded archives

| ID | Download bytes | Uncompressed bytes | ZIP entries | SHA-256 |
|---|---:|---:|---:|---|
| shadcn-admin | 1,326,868 | 2,063,234 | 266 | `4a7eae0d5fd51f25b150a0d2e59570e9de1d2e6c75ca46e9c3268db41d0e40cd` |
| shadcnstore-dashboard | 563,663 | 1,396,982 | 335 | `921fc4dea7bc1a7dd7aa66011dd3024eb69f07a6093af341bffd29ec91fdf669` |
| gentelella | 18,648,527 | 20,713,166 | 240 | `de08dfe13137b1bf94f7217122d2e8e62a722baf1a69b6196168fe743fad1867` |
| shadcn-ui | 25,879,525 | 52,610,249 | 6,580 | `aecb44c541b00080c800a43c4422d72d4afc64356612b3784d368f0ea95c571d` |
| tremor | 1,204,589 | 1,850,926 | 198 | `35a18e7786a019547519679d55cd16d50299aa13d479cbd5d13c107a15c645cc` |
| radix-primitives | 1,620,860 | 4,663,365 | 808 | `0a35c8a6e2e4cb46ed60fae2347c965baf1ca05214af64ea00a024f3472768a9` |

## Integrity verification

- Outer artifact ZIP CRC: PASS.
- Inner combined bundle ZIP CRC: PASS.
- All six nested source archives: SHA-256 matched the workflow report.
- All six source archives contain a license file according to the downloader's validation.
- No source archive was extracted or executed during acquisition.

## Interpretation and next steps

The design acquisition is complete for the six configured source archives. The 49.24 MB payload is the measured transfer size of those six source ZIPs; the 95.22 MB GitHub Actions artifact additionally contains the combined bundle and machine-readable reports, so it is not the raw source transfer size. The Office layer is **not** a successful binary acquisition: its 30 catalog entries remain link-only and need separately validated direct-download URLs or package-specific acquisition adapters.

Artifact retention is 14 days from upload (expires 2027-01-03 21:56 UTC). Keep a local copy if it must remain available beyond that date.
