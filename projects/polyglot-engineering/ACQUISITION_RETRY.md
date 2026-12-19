# Acquisition Retry

The first acquisition attempt downloaded 28 of 29 documentation snapshots. The only failure was the PyTorch documentation redirect to docs.pytorch.org, which has now been added to the exact HTTPS host allowlist.

The workflow now isolates documentation and source acquisition outcomes, so a documentation failure does not suppress the independent pinned-source acquisition step.

Retry limits remain unchanged: 100 MiB documentation, 2 GiB total source archives, 500 MiB per repository, sequential downloads, no archive extraction or execution.
