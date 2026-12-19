# One-time Acquisition and Vault Backup

This request authorizes one final GitHub Actions run to:
- download the curated 29 documentation snapshots;
- download the 20 pinned repository snapshots within the existing 2 GiB/500 MiB limits;
- verify all acquired payload hashes;
- import acquired payloads into a fresh EKTA Offline Vault;
- verify the vault and upload a portable vault backup.

No source archive is extracted or executed. License review remains required and all vault records remain LOCAL_ONLY.
