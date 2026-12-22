# TTCPE Operational Workflows

## WF-01 — Generate a theme and channel package

1. Copy the sample JSON manifest to a project-specific location.
2. Change theme/channel identity and palette tokens.
3. Map only known theme keys to color tokens.
4. Run the generator in a clean output directory.
5. Inspect `theme/*.attheme`, `channel/post.md`, `preview/index.html` and package manifest.
6. Record generator version, source manifest revision and output hashes.

## WF-02 — Validate Android import

1. Identify exact Telegram Android package/version and Android OS version.
2. Send the candidate theme file to Saved Messages as a document.
3. Tap the file and inspect the preview.
4. Apply only after reviewing the preview.
5. Capture screenshot evidence and record any ignored/unsupported keys.
6. Mark compatibility VALIDATED only for the tested version/device combination.
7. Otherwise record FAIL, NOT RUN or BLOCKED; do not infer success from ZIP creation.

## WF-03 — Prepare a channel post

1. Edit the Markdown post starter.
2. Verify claims, links, language, accessibility and disclosure labels.
3. Confirm that formatting remains readable with default Telegram appearance.
4. Review links and attachments manually.
5. Save approved content as a versioned artifact.

## WF-04 — Publish through the existing connector

1. Confirm channel identity and bot permissions.
2. Validate content and destination.
3. Obtain explicit owner/editor approval and create the required ESPC approval grant.
4. Call existing connector; do not add a second Bot API client.
5. Record message identifier, timestamp, result and evidence without recording credentials.
6. Reconcile failure/retry behavior to avoid duplicate posts.

## WF-05 — Release and recovery

1. Keep source manifest and templates in Git.
2. Keep generated ZIP as a release artifact or external object according to EKTA delivery policy.
3. Verify SHA-256 after transfer.
4. Rebuild from the manifest and compare generated file hashes.
5. Preserve previous releases; never silently overwrite an approved release.

## TEIR acceptance gates

| Gate | Evidence | Current state |
|---|---|---|
| Test manifest validation | Unit test output | NOT RUN in this change |
| Evaluate rendered syntax | Unit tests / parser checks | NOT RUN in this change |
| Identify deviations | Test report | NOT RUN |
| Correct | Commit diff | Implemented code |
| Retest | CI run on PR head | PENDING |
| Re-evaluate | Android import evidence | NOT RUN |
