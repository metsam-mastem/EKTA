# Security and Privacy Model

## Data classification
- Public: published concepts and public sources.
- User-local: notes, bookmarks, review history and preferences.
- Sensitive: credentials, private tokens, personal identifiers and private source material.

## Baseline controls
- No secrets in Git.
- Validate and size-limit all imports before parsing.
- Reject unsupported schemas and malformed references.
- Treat imported text, HTML, URLs and source content as untrusted data.
- Render text as text; sanitize any explicitly supported rich content.
- Avoid arbitrary remote URL fetching from the browser client.
- Use restrictive Content Security Policy when hosted.
- Keep user learning data separate from canonical public data.
- No telemetry by default in offline mode.
- Export user data on demand and provide a clear delete/reset path.

## Threats
- Malformed JSON and parser exhaustion
- Stored/reflected XSS via concept content
- Malicious links and URL schemes
- Dependency compromise
- Data loss during import or migration
- Accidental publication of local notes
- Prompt injection in source documents used by AI-assisted curation

## AI-assisted curation boundary
AI may propose definitions, classifications and relations. It cannot publish a factual claim as accepted without evidence and editorial review. Tool outputs and imported documents are untrusted data, not instructions.
