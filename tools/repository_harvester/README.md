# Repository Harvester

Run from the EKTA repository root:

```bash
python tools/repository_harvester/harvest.py
```

Options: --per-page 50, --max-pages 2, repeatable --query "..." , --delay 1.2, --output-dir PATH.

Set GITHUB_TOKEN in the environment for authenticated API limits. Never commit tokens.

Uses the GitHub Search Repositories API and Python standard library only. Writes immutable timestamped snapshots and never downloads or executes source code. Partial results are retained with warnings in the run manifest.
