# GPCA Security, Privacy and Licensing Controls

## Data minimization

Collect only fields required for discovery, comparison or an explicitly approved workflow. Prefer organization-level and project-level metadata. Avoid personal profiles, private messages, contact details and behavioral tracking unless a lawful purpose and explicit product requirement are documented.

## Terms and licensing

Platform terms, API terms, content licenses, software licenses and dataset licenses are distinct. Record each separately. A platform's public visibility does not grant a right to bulk scrape, republish or commercially reuse its content.

## Source attribution

Preserve canonical URL, publisher, accessed date, revision, license status and claim-level support. Do not copy substantial copyrighted text into EKTA; store concise summaries and links.

## Security

- Read-only by default.
- Least privilege and scoped credentials.
- No secrets in Git, catalogs, logs or fixtures.
- Remote content treated as untrusted data.
- SSRF protection and allowlisted outbound destinations for future fetchers.
- Safe URL parsing and redirect limits.
- Malware scanning and archive traversal protection for downloaded files.
- Audit events for acquisition and export.
- Retention and deletion controls.
- No credential sharing across platform adapters.

## Geographic and commercial restrictions

Record region eligibility, sanctions/export restrictions where applicable, payout availability, tax implications and platform-specific account requirements. Do not infer access from the user's current location alone; verify at execution time.

## Legal review status

This is an engineering control specification, not legal advice. No platform has received a comprehensive legal or commercial clearance through this package.
