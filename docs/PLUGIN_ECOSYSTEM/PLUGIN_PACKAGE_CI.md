# Plugin package automation

The EKTA Orchestrator source is stored in `plugins/ekta-orchestrator/`. The packaging script produces a versioned ZIP and SHA-256 sidecar without requiring a provider account or remote build service.

## Local build
```bash
cd plugins/ekta-orchestrator
./package.sh
cd dist
sha256sum -c ekta-orchestrator-0.1.0.zip.sha256
```

## GitHub Actions
The workflow `.github/workflows/package-ekta-plugin.yml` packages the source on changes to the plugin directory and uploads the ZIP and checksum as a workflow artifact. It does not publish the plugin publicly or deploy any server.

## Download
Open the workflow run's **Artifacts** section and download `ekta-orchestrator-package`. It contains `ekta-orchestrator-<version>.zip` and its SHA-256 file. Verify the checksum before using it. For the private ChatGPT plugin, use the account-scoped plugin URL in `PRIVATE_PLUGIN_HANDOFF.md`; the ZIP is the portable source/export package, not an activation link.
