# CODE — Channel Adapter Contract

**Contract ID:** EKTA-CODE-CHANNEL-0001  
**Version:** 0.1.0  
**Status:** PROPOSED

## 1. Purpose

Define a provider-neutral contract for discovering channel capabilities and requesting permitted actions without assuming feature parity across platforms. The contract describes adapter metadata and operations; it does not authorize an adapter, grant API access or guarantee provider approval.

## 2. Capability model

Capabilities are explicit operations, not inferred from platform names.

- Account: identity/profile read and connection health.
- Content: text post, image post, video post, carousel, story, short-form video and long-form video.
- Publishing: immediate publish, scheduled publish, draft upload, update or delete where officially supported.
- Analytics: account metrics, content metrics, campaign metrics and reporting windows.
- Interaction: comments/inbox moderation only when separately specified and approved.

A capability is usable only when the adapter declares it, account/provider permissions allow it, the current API version supports it and runtime policy grants it.

## 3. Required adapter manifest

See ../../schemas/content-channel-adapter.schema.json. Each adapter declares stable ID/version, provider and account types, API host/version and official documentation, supported operations and formats, media/text constraints with source and checked date, authentication reference type, permission scopes, account eligibility, rate limits, retention notes, license, maintainer, test evidence and known limitations.

## 4. Normalized operations

~~~python
class ChannelAdapter:
    def capabilities(self, account_ref, context) -> CapabilitySnapshot: ...
    def validate_payload(self, payload, context) -> ValidationReport: ...
    def create_draft(self, payload, approval_ref, idempotency_key): ...
    def publish(self, payload, approval_ref, idempotency_key): ...
    def schedule(self, payload, publish_at, approval_ref, idempotency_key): ...
    def get_publication(self, provider_publication_ref): ...
    def get_metrics(self, provider_publication_ref, reporting_window): ...
~~~

Each operation is optional. Unsupported operations return UNSUPPORTED_OPERATION; they must not be simulated through scraping or unauthorized browser automation.

## 5. Publication request invariants

A publication request binds:
- content_id and exact content_revision;
- variant_id and exact variant_revision;
- channel and account reference;
- normalized payload hash and media asset hashes;
- requested operation and scheduled time, if any;
- rights/purpose decision reference;
- approval ID, actor, scope and expiry;
- idempotency key;
- adapter ID/version and capability snapshot revision.

Any change to payload, target account, operation or schedule invalidates approval and requires a new review.

## 6. Result and error taxonomy

- SUCCEEDED: provider confirms operation and returns a stable reference.
- REJECTED: provider definitively rejects request.
- FAILED: operation definitively failed before side effect.
- UNKNOWN: timeout/transport failure means side effect may have occurred; reconcile before retry.
- BLOCKED: local policy, rights or approval gate denied action.
- UNSUPPORTED: adapter/account/API does not support operation.

Errors distinguish authentication, permission, eligibility, rate limit, invalid payload, media constraints, provider outage, conflict, timeout, rights denial and expired approval.

## 7. Security

- Credentials are retrieved by opaque secret reference from the owning vault; never passed in content payloads or logs.
- OAuth state, token refresh, revocation and scopes are owned by connector subsystem.
- Use least privilege and per-account authorization.
- Redact tokens, personal data and provider response bodies from logs.
- Treat provider content and API responses as untrusted input.
- Enforce per-account rate limits and bounded request sizes.
- No credential capture, session-cookie reuse, private scraping or access-control bypass.

## 8. Manual export adapter

Manual export is a first-class fallback: generate a channel-specific payload package with media, caption, metadata, checksums and publish checklist; mark READY_FOR_MANUAL_PUBLISH; accept a user-supplied publication URL/reference and timestamp afterward. Do not mark as provider-verified publication without independent evidence.

## 9. Provider validation

Before enabling an adapter, test against a controlled account and current official API version. Record API version, account type, granted scopes, request/response evidence, rate-limit behavior, error mapping and date. Mocked HTTP tests do not prove live provider compatibility.
