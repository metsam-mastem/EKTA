# Model Gateway Contract

**Document ID:** EKTA-AIPR-GATEWAY-0001  
**Version:** 0.1.0  
**Status:** INITIAL LIBRARY IMPLEMENTATION

## Interface

The gateway accepts a provider-neutral ModelRequest and returns a ModelResponse. Provider SDKs are implemented behind the ModelAdapter protocol and injected by the application composition root.

## Routing policy

| Policy | Local adapter | Remote adapter |
|---|---|---|
| local_only | Eligible | Never eligible |
| prefer_local | First choice | Eligible only when explicitly enabled |
| remote_allowed | Eligible according to configured order | Eligible only when explicitly enabled |

provider_hint narrows selection to one exact provider. It does not bypass locality or capability checks.

## Fallback

Fallback occurs only for ProviderUnavailable(retryable=True). Authentication, policy, malformed-request and other non-retryable failures must not silently route data to another provider. Provider adapters must classify errors conservatively.

## Non-goals

The initial gateway does not implement streaming, multimodal payload normalization, tool/function calling, structured-output enforcement, token accounting, billing, model downloads, credentials, HTTP endpoints, retries with backoff or distributed routing. These require explicit contracts and tests.

## Adapter conformance

Each adapter must preserve request identity, report its own provider and model identifiers, declare locality and capabilities, implement bounded timeouts/cancellation, avoid logging secrets or raw sensitive content, and expose typed failure categories. The gateway rejects response identity mismatches.
