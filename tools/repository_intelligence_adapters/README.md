# Repository Intelligence Adapter Router

The router is a standard-library-only planning utility that classifies source URLs and chooses the existing EKTA or optional external adapters. It is intentionally **plan-only**: it does not fetch content, install packages, start paid Actors, execute source code, or connect to MCP endpoints.

## Usage

From the EKTA repository root:

```bash
python tools/repository_intelligence_adapters/route.py \
  --task auto \
  https://github.com/abhigyanpatwari/GitNexus \
  https://www.npmjs.com/package/gitpick \
  https://pypi.org/project/repowiki/
```

Select a specific output route:

```bash
python tools/repository_intelligence_adapters/route.py --task architecture https://github.com/owner/repo
python tools/repository_intelligence_adapters/route.py --task impact https://github.com/owner/repo
python tools/repository_intelligence_adapters/route.py --task wiki https://github.com/owner/repo
python tools/repository_intelligence_adapters/route.py --task digest https://github.com/owner/repo
python tools/repository_intelligence_adapters/route.py --task selective-acquisition https://github.com/owner/repo/tree/main/docs
python tools/repository_intelligence_adapters/route.py --task runtime https://github.com/owner/repo
```

Save the plan:

```bash
python tools/repository_intelligence_adapters/route.py \
  --output build/repo-intelligence/adapter-plan.json \
  https://github.com/owner/repo
```

## Input safety

- HTTPS only; fragments and query strings are removed from canonical identity to avoid retaining tracking or credential parameters.
- Embedded URL credentials, local hostnames, private/reserved IP literals and non-standard ports are rejected.
- The router does not resolve DNS or perform network requests. A future acquisition adapter must separately enforce DNS resolution, redirect validation, timeouts, response-size limits and egress policy.
- Duplicate canonical URLs are collapsed.
- Package inputs route to metadata/hash review; installation is never automatic.
- Apify Actor inputs require a paid-actor approval gate.
- GitNexus impact routing includes its noncommercial-license gate.
- Adapter IDs are checked against the machine-readable external adapter registry and a small set of EKTA-internal adapters.

## Output contract

The JSON plan records canonical URL, resource type, identity, revision/path when available, task, primary adapters, cross-check adapters, unregistered adapter IDs, approval gates and `PLANNED_NOT_EXECUTED` status. The plan is not evidence that any adapter ran.

## Tests

```bash
python -m pytest -q tests/test_repository_intelligence_adapters.py
```

This router is a routing primitive for the existing Repository Intelligence and RINGFORGE workflows. It is not a new crawler, canonical registry, knowledge graph or MCP runtime.
