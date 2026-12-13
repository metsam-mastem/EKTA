# UAPGE Application Builder — Operations Guide

## Environment

Use the existing EKTA Python runtime. Python 3.11 or newer is required. Install the repository's declared development dependencies using its documented setup procedure; do not install dependencies automatically from UAPGE.

## Human workflow

Create a JSON brief using `schemas/uapge-app-brief.schema.json`, validate it, inspect the output directory plan, then generate to a new path. Review the generated files before editing or distributing them.

## AI workflow

The agent receives the same schema and this guide. It may draft and validate briefs, inspect repositories and prepare plans. It must not bypass the approval boundary for builds, network access, package installation, signing, installation or publishing.

## Commands

```bash
uapge engines
uapge validate --brief ./application-brief.json
uapge generate --brief ./application-brief.json --output ./output/my-app
```

## Current target support

| Target | State |
|---|---|
| Web HTML | Scaffold generator implemented; tests pending |
| PWA | Manifest and service-worker scaffold implemented; runtime verification pending |
| Android APK | JAF adapter required; not active in this generator |
| Windows EXE | Native adapter required; not active |
| ZIP / Portable | Existing UAPGE adapter work must be security-reviewed before activation |

## Evidence

A generated directory proves only scaffold creation. It does not prove browser compatibility, accessibility, security, offline correctness, production readiness or successful compilation into a native package.
