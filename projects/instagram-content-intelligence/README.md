# Instagram Content Intelligence (ICI)

Subsystem ID: EKTA-ICI  
Version: 0.2.0  
Status: IMPLEMENTED — URL intake, guarded local acquisition and local MCP interfaces; live Instagram acquisition and remote ChatGPT connectivity remain NOT RUN.

ICI is a local-first ingestion and evidence-management subsystem under EKTA. It registers Instagram URLs, optionally acquires eligible post/Reel media through explicitly enabled external extractors, preserves provenance and hashes, and exposes media to compatible local multimodal agents through MCP. It does not create a separate repository or duplicate EKTA taxonomy.

## Implemented capabilities

- HTTPS Instagram URL validation and canonicalization.
- Deterministic, idempotent local intake records.
- Best-effort acquisition for individual post and Reel URLs through optional `gallery-dl` and `yt-dlp` executables.
- Separate rights approval and unofficial-extractor opt-in gates.
- Local media archive, file-count/byte quotas, MIME filtering, SHA-256 asset identities and acquisition manifest.
- Optional stdio MCP server with URL registration, record inspection, acquisition, image return, bounded video-frame extraction and AI handoff tools.
- Portable Agent Skill at `skills/instagram-content-ingestion/SKILL.md`.

## Explicit boundaries

- No extractor installation, login, cookies, browser profiles, token storage, proxy rotation, stealth mode or access-control bypass.
- No bulk profile or Story downloads in the initial acquisition slice.
- No automated posting, commenting, following, messaging or account mutations.
- No guarantee that unofficial extractors work for every URL or remain compatible with future Instagram changes.
- No claim that a local MCP server automatically gives a remote ChatGPT session access to local files. Remote access requires a separately secured, reachable MCP host and is not deployed here.
- No OCR/ASR pipeline or full-video model transfer yet; MCP can return images and representative video frames.

## Quick start

Register a URL:

```bash
python tools/instagram_content_intake.py 'https://www.instagram.com/reel/SHORTCODE/'
```

Find the resulting `record.json` path under `.ekta/archive/instagram/`. Install an extractor separately using its official project instructions, then run only after both approvals:

```bash
python tools/instagram_content_acquire.py \
  --record '.ekta/archive/instagram/ICI-REPLACE/record.json' \
  --approve-rights-for-personal-analysis \
  --enable-unofficial-extractor
```

Optional MCP server:

```bash
python -m pip install -e ".[instagram-mcp]"
python -m ekta_runtime.instagram_mcp
```

## Documentation

- [Architecture](ARCHITECTURE.md)
- [Acquisition method assessment](ACQUISITION_METHODS.md)
- [Multi-platform media acquisition architecture](MULTI_PLATFORM_ACQUISITION.md)
- [User guide](USER_GUIDE.md)
- [Security, privacy and rights](SECURITY_AND_RIGHTS.md)
- [Portable Agent Skill](skills/instagram-content-ingestion/SKILL.md)
- [Intake record schema](schemas/intake-record.schema.json)
- [Acquisition result schema](schemas/acquisition-result.schema.json)

## Verification

Run the focused tests:

```bash
python -m pytest tests/test_instagram_content_intake.py tests/test_instagram_content_acquisition.py -q
```

These tests use fake subprocess runners. They do not prove live Instagram extraction, platform-policy compliance, MCP client compatibility, OCR/ASR, or remote ChatGPT connectivity.

## Android Share Sheet quick start (v0.3)

On Android with Termux, install EKTA dependencies once and start the local runtime:

```bash
python -m pip install -e .
bash tools/start_ici_local.sh
```

Open `http://127.0.0.1:8000/ici/` in Chrome on the same phone, install the PWA, then share an Instagram post or Reel to EKTA-ICI from Instagram's Share menu. The local runtime must remain active. This captures the URL only; it does not fetch media automatically.

The PWA uses a loopback-only endpoint. Record inspection and asset download are restricted to loopback clients; asset downloads validate record identity, MIME type, file containment, byte size and SHA-256. Physical-device behavior and live Instagram access remain NOT RUN.

## v0.4 — Optional media-file intake

The Android Share Target now supports URL-only shares and multipart URL-plus-media shares. If Android supplies an image/video file together with the Instagram URL, supported media is stored under the local record's `assets/` directory and indexed with SHA-256. Accepted types are JPEG, PNG, WebP, GIF, AVIF, MP4, WebM and QuickTime. The request body is limited to 25 MiB, each file to 20 MiB and the file count to eight. Files are signature-checked; unsupported or mismatched content is rejected. Media received from the device is marked `USER_PROVIDED`; this does not establish ownership or redistribution permission.

URL-only shares remain supported. Physical Android share-sheet behavior and live provider acquisition remain NOT RUN.



## Dual-actor project execution (EKTA-DAEES)

ICI now defines a shared project-execution contract for both human operators and AI agents. The human and AI operating surfaces remain distinct while sharing work-package, capability, tool, evidence and acceptance contracts.

- [Dual-actor system architecture](DUAL_ACTOR_SYSTEM.md)
- [Human operator and contractor guide](HUMAN_OPERATOR_GUIDE.md)
- [AI operator execution contract](AI_OPERATOR_CONTRACT.md)
- [Capability, skill and plugin registry](CAPABILITY_TOOL_REGISTRY.md)
- [Portable work-package JSON Schema](WORK_PACKAGE_SCHEMA.json)
- [Dual-actor project execution Agent Skill](skills/dual-actor-project-execution/SKILL.md)

This is a documentation and contract increment. It does not claim that a general-purpose human workbench, AI orchestration runtime, plugin marketplace or cross-domain execution engine is already implemented.
