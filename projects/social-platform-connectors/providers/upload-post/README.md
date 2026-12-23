# Upload-Post Provider Adapter for EKTA

Provider ID: `EKTA-ESPC-UPLOAD-POST`  
Adapter version: `0.1.0`  
Integration state: `IMPLEMENTED (read-only client scaffold)`  
Live provider validation: `BLOCKED` for Instagram audio until the account is reconnected with the newer audio capability.

## Purpose

This provider adapter integrates the Upload-Post API into EKTA's existing Social Platform Connectors (ESPC) and Instagram Content Intelligence (ICI) subsystems. It is not a replacement Instagram API and does not create a second media archive, social-account registry, credential vault, or approval ledger.

## Current implementation

- Read-only Python API client in `runtime/ekta_runtime/upload_post.py`.
- Account media-list read for the connected Instagram profile.
- Instagram licensed-music and original-sound metadata search.
- Environment-based API key loading through `UPLOAD_POST_API_KEY`.
- HTTPS-only fixed API origin; no arbitrary URL fetch or path construction.
- Bounded timeout, 5 MiB response limit and normalized provider/transport errors.
- No credential persistence, logging, publishing, audio downloading, or account mutation.

## Research and implementation package

- [API capability atlas](API_CAPABILITY_ATLAS.md)
- [Exact ChatGPT tool inventory](TOOL_INVENTORY.md)
- [ESPC / ICI integration design](INTEGRATION_DESIGN.md)
- [Audio metadata and rights policy](AUDIO_ASSET_POLICY.md)
- [Social and open-source ecosystem atlas](ECOSYSTEM_ATLAS.md)
- [Implementation gap register and roadmap](IMPLEMENTATION_ROADMAP.md)
- [Source register](SOURCE_REGISTER.md)

## Boundaries

Upload-Post is an orchestration/API provider. Its ChatGPT connector tools and its public REST API are not the same execution surface. Tool availability in ChatGPT does not imply that every operation is present in the Python adapter. The provider contract must be checked against the current official API reference and changelog before extending it.

Instagram Saved collections are not exposed by the documented Upload-Post Instagram read surface. The account's own recent posts, Stories, tagged posts, insights and several collaboration/discovery operations are distinct capabilities and must not be described as Saved collection access.

## Integration map

- ESPC owns provider credentials, HTTP transport, error normalization and provider adapters.
- ICI owns URL intake, permitted media acquisition, local archive, provenance and AI handoff.
- EKTA Knowledge Intelligence owns indexing, entity resolution, embeddings, graph relations and retrieval.
- Delivery/registry systems own versioned manifests and release evidence.

## Quick start

Set the key in the process environment; do not put it in Git, a command-line argument, a chat transcript, or a committed .env file:

```bash
export UPLOAD_POST_API_KEY='...'
python -c "from ekta_runtime.upload_post import UploadPostClient; c=UploadPostClient.from_env(); print(c.list_instagram_media(profile='default'))"
```

Search audio metadata:

```python
from ekta_runtime.upload_post import UploadPostClient

client = UploadPostClient.from_env()
catalog = client.search_instagram_audio(
    profile="default",
    audio_type="music",  # or original_sound
    query="optional artist or track query",
)
```

The response can contain short-lived preview links. This adapter does not download the audio bytes.

## Verification

Focused tests: `python -m pytest tests/test_upload_post_client.py -q`  
Live API verification: `NOT RUN` until a valid API key and a reconnected Instagram account with the `audio` capability are available.
