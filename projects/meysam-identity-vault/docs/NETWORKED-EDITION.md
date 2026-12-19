# Meysam Identity Vault — Networked Edition

Status: architecture proposal / implementation backlog. This document does not claim that external accounts, APIs, social networking, native Android, or production authentication are already connected.

## Product direction

Evolve the Living Resume into an offline-first identity workspace with optional online networking, evidence-backed claims, an AI provider gateway, creative production, workflow automation, and owner-controlled publishing.

## Owner identity and access

The two owner email addresses supplied by the owner are authorization candidates. They MUST be configured only in private server-side environment/configuration, never committed to this public repository or embedded in web/mobile bundles. Authentication identity is not authorization: validate Google OIDC tokens on the backend, then apply an exact allowlist and role policy on every protected request. Use stable OIDC subject identifiers after account enrollment. Require step-up confirmation for destructive, publishing, credential, repository-write, and access-control operations.

Required controls:
- HTTPS; secure, HttpOnly, SameSite session cookies; CSRF protection; rate limits.
- Server-side token signature, issuer, audience, expiry and verified-email validation.
- Deny-by-default authorization and per-request permission checks.
- No provider secrets, bot tokens, GitHub private keys, or refresh tokens in browser storage, APK assets, logs, or public git.
- Audit events for sign-in, export, share, publish, repository operations, agent approvals, and revocation.

## Offline-first data model

Keep canonical profile, claims, evidence metadata, projects, resume variants, generated artifacts, workflow definitions, and user preferences in a local-first store. Public static content must remain independently renderable. Provide explicit export/import and versioned sync.

Offline-capable:
- View cached resume/profile/project pages.
- Open locally stored attachments and supported generated artifacts.
- Edit drafts and queue jobs that do not require remote services.
- Run deterministic local transformations and available local models.
- Inspect prior job results and audit history stored on device.

Online-only or connection-dependent:
- Google authentication and session refresh.
- Cloud model inference and hosted media generation.
- Social discovery, remote sharing, notifications and collaboration.
- GitHub synchronization and remote repository mutations.
- Telegram messaging and bot delivery.

Sync must be conflict-aware, resumable, observable, and user-controlled. Never silently overwrite a newer local or remote version.

## AI provider gateway

Implement a provider-neutral adapter contract rather than hard-coding a claim of universal model access. Each adapter declares capabilities, authentication mode, supported modalities, streaming, structured output, tool calling, context limits, rate limits, data-retention notes, and cost metadata.

Initial adapter families:
- OpenAI-compatible providers and aggregators.
- Direct provider adapters where needed for features not represented by the common interface.
- Local inference through Ollama-compatible endpoints.
- Future adapters registered through a capability manifest.

Model routing policy:
1. Classify task and sensitivity.
2. Prefer local execution for private/offline data when capable.
3. Select a provider by capability, user policy, latency, quality, availability, and budget.
4. Redact or minimize data before any external request.
5. Stream progress and preserve provider/model attribution.
6. Retry only safe/idempotent operations; expose fallback decisions.
7. Record usage/cost estimates and allow provider disablement.

Provider API keys are user-supplied and stored in a server-side secret manager or encrypted local secret store. A connection wizard validates a key without exposing it to the UI. Never scrape keys or silently enroll the owner in paid services.

## Agent runtime and workflow engine

Use a lightweight event-driven orchestrator. Heavy language models are optional workers, not mandatory always-on infrastructure.

Core entities:
- WorkflowDefinition: versioned nodes, edges, triggers, inputs, policies and outputs.
- JobRun: id, workflow version, state, progress, current step, timestamps, retry count and cancellation state.
- StepRun: input/output references, logs, duration, error and approval requirement.
- Artifact: MIME type, checksum, storage location, provenance and export options.
- Approval: actor, action scope, expiry, decision and audit reference.

States: DRAFT → QUEUED → RUNNING → WAITING_FOR_APPROVAL / RETRYING → SUCCEEDED / FAILED / CANCELLED.

Every long-running job must expose a progress event stream, stage labels, elapsed time, logs, cancellation, retry policy, and resumability where safe. Progress must be based on actual completed work, not fabricated percentages.

Initial agent roles:
- Profile Intake Agent
- Evidence and Provenance Auditor
- Resume Composer
- Translation and Localization Agent
- Portfolio Curator
- Creative/Storyboard Agent
- Motion Render Coordinator
- Repository Agent
- QA and Accessibility Agent
- Release and Export Agent

Agents may draft, validate, test, and prepare pull requests. Owner approval is required for public publishing, external sharing, repository writes beyond explicitly scoped permissions, destructive actions, billing changes, and credential/permission changes.

## Resume and AI export studio

Support versioned, editable outputs:
- PDF, HTML, Markdown, JSON, DOCX (later milestone), and print-ready web package.
- Profile summary, long-form CV, one-page resume, project case studies, capability matrix, evidence index, and tailored application package.
- AI handoff bundle: structured profile JSON, selected evidence references, project summaries, skills taxonomy, constraints, provenance manifest, and a concise prompt/context file.
- Machine-readable export manifest with schema version, language, generated-at timestamp, source revision, included assets, checksums, and privacy classification.

Exports must have explicit scope selection: public, private, or recipient-specific. Redact private fields by default. Label AI-generated or unverified claims; never turn a draft claim into a verified fact automatically.

## Creative studio

Start with templates and deterministic pipelines before attempting a full general-purpose motion editor:
- Resume/portfolio motion scenes and lower thirds.
- Storyboard, scene graph, timeline, reusable typography and transition presets.
- SVG/Lottie/CSS animation export where suitable.
- Render queue with preview, progress, cancellation, and downloadable project source.
- Media provenance, font/license checks, reduced-motion alternative, and offline render path where feasible.

A native video compositor is a later milestone and should not block the core identity product.

## Telegram integration

Use the official Telegram Bot API for command, notification, approval and file-delivery workflows. Keep bot tokens server-side. A bot must not bypass owner authorization; bind Telegram identities to an already authenticated owner account through a deliberate pairing flow.

Evaluate TDLib only if a first-party messaging client is justified. Track its Boost Software License and required notices. Telegram is an optional transport, not the canonical identity database or mandatory social graph.

## Optional social network

Membership and discoverability are opt-in. Separate:
- Private vault data.
- Public profile fields.
- Shared artifacts with recipient, purpose, expiry and revocation.
- Network graph and interaction metadata.

MVP social capabilities: public profile, follow/unfollow, project sharing, comments or collaboration requests, notifications, block/report controls, privacy settings, and export/delete account workflows. Do not promise that screenshots or copies can be prevented; use scoped links, expiry, revocation, and visible provenance/watermarks as deterrence and accountability.

## GitHub / EKTA integration

Use a GitHub App with least-privilege permissions and selected-repository installation. Keep installation credentials on the backend. Start read-only; add branch/commit/PR permissions only after a permission review. Google login does not grant GitHub repository access. Agent-created changes should be branch/PR based and owner-approved before merge.

## Delivery sequence

### Phase 0 — Product contract and threat model
- Freeze data classes, trust boundaries, owner roles, export formats, and approval matrix.
- Define schemas and capability manifests.

### Phase 1 — Local-first identity core
- Profile/claim/evidence editor, import/export, offline public portfolio, job history and artifact library.
- Build accessible progress UI and deterministic resume generation.

### Phase 2 — Secure owner backend
- Google OIDC server validation, private owner allowlist, sessions, audit log, secret storage, and authorization tests.
- Configure both owner accounts privately during deployment; do not commit addresses.

### Phase 3 — AI gateway and runtime
- Local Ollama adapter, one compatible hosted adapter, provider settings, budget controls, task router, queue and approval gates.
- Add further providers only after capability and privacy tests.

### Phase 4 — Telegram operations
- Bot pairing, notifications, job status, approval cards and export delivery.
- No privileged operation from an unpaired chat.

### Phase 5 — GitHub and EKTA
- GitHub App installation, repository explorer, read-only sync, branch/PR workflow, owner approval.

### Phase 6 — Creative automation
- Motion templates, storyboard, timeline, SVG/Lottie export, render queue and source package.

### Phase 7 — Optional network
- Public profiles, opt-in membership, sharing, collaboration, moderation, blocking and privacy controls.

### Phase 8 — Android companion
- Native Android shell, encrypted local vault, offline browsing, background sync policy, biometric unlock where supported, TDLib only if needed.
- Produce signed APK/AAB only after device testing and release-key setup.

## Acceptance criteria

- No secret or owner email is present in public bundles or repository history.
- Unauthorized requests are denied server-side, including direct API calls.
- Offline profile and cached portfolio open with network disabled.
- Every workflow displays truthful progress, stage, timestamps and terminal state.
- Failed jobs preserve diagnostic context and do not duplicate non-idempotent actions.
- AI outputs retain model/provider attribution and provenance; unverified claims remain unverified.
- External publishing and repository mutations require scoped owner approval.
- Telegram bot pairing and revocation are tested.
- Export bundles validate against versioned schemas and contain a privacy manifest.
- Social networking is disabled until the user opts in.
- Accessibility, reduced-motion, security, sync-conflict and Android device tests pass before production claims.

## Research references

- Telegram APIs and TDLib: https://core.telegram.org/api
- TDLib documentation and license: https://core.telegram.org/tdlib/docs/
- Telegram Bot API server: https://github.com/tdlib/telegram-bot-api
- Google OpenID Connect: https://developers.google.com/identity/openid-connect/openid-connect
- Google ID token verification: https://developers.google.com/identity/gsi/web/guides/verify-google-id-token
- OpenRouter developer platform: https://openrouter.ai/developers
- Ollama API: https://github.com/ollama/ollama/blob/main/docs/api/introduction.mdx

This plan is intentionally staged. External provider accounts, API credentials, Telegram bot registration, Google OAuth client configuration, GitHub App installation, hosting, signing keys, and billing approvals are external owner-controlled prerequisites.
