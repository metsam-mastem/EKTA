# Security Policy

Thank you for helping keep EKTA and its users safe.

## Supported versions

EKTA is under active development. There is currently no published release-support matrix or guaranteed security-maintenance window.

- The latest reviewed commit on `main` is the primary development line.
- Release tags, if any, are supported only when their release notes explicitly say so.
- Old commits, forks, experimental branches and third-party submodules are not implicitly supported.
- A fix on `main` does not automatically backport to historical snapshots.

## Reporting a vulnerability

**Please do not publish exploit details, credentials, personal data, private files or an unpatched vulnerability in a public issue or pull request.**

1. Prefer GitHub's **Report a vulnerability** flow on the repository Security tab when private vulnerability reporting is enabled:
   https://github.com/metsam-mastem/EKTA/security/advisories
2. If that private reporting option is unavailable, open a public issue containing only a neutral request for a private security contact. Do not include reproduction steps, affected secrets, payloads or exploit details in that public issue.
3. Do not send sensitive reports to an address found in commit metadata or guessed from a username. EKTA does not publish a dedicated security email address in this policy.

Please include, through a private channel:
- affected commit, tag or component;
- impact and realistic attack prerequisites;
- minimal reproduction steps and a safe proof of concept;
- relevant logs with tokens, personal data and secrets removed;
- any suggested mitigation.

## Response and disclosure

The maintainers will make a best-effort attempt to acknowledge a private report within five business days. This is a target, not a contractual SLA. Triage, remediation and disclosure timing depend on severity, reproducibility, maintainer availability and coordination with the reporter.

Please allow maintainers a reasonable opportunity to investigate and prepare a fix before public disclosure. We will aim to coordinate a disclosure date and credit the reporter when requested and appropriate. Do not access, modify, delete or exfiltrate data that is not yours while researching a suspected issue.

## Scope and third-party boundaries

The policy covers EKTA-authored repository code and services. Connected submodules, external packages, datasets, model weights, standards, media and other third-party material remain subject to their own security reporting channels and terms. A Git submodule pointer is not evidence that EKTA maintains or has redistribution rights over its upstream project.

## Security posture is not a warranty

The existence of this policy does not mean EKTA has passed a penetration test, independent security review, production-readiness assessment or tenant-isolation audit. Deployment boundaries and known limitations are recorded in the repository's security and commercialization documentation.
