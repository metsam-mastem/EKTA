# CODE — Content Lifecycle and Workflows

**Revision:** 0.1.0  
**Status:** PROPOSED

## 1. Content lifecycle

~~~text
RESEARCH → BRIEF → DRAFT → PRODUCTION → QA → ADAPTATION
    → APPROVAL → SCHEDULED → PUBLISHED → MEASURED → OPTIMIZED
~~~

Exception states: REJECTED, BLOCKED, FAILED, CANCELLED, EXPIRED and SUPERSEDED. Every transition records actor/agent, timestamp, prior revision, resulting revision, reason and evidence reference.

## 2. Workflow definitions

### WF-CODE-001 — Editorial planning
Inputs: campaign objective, audience, brand profile, channels, dates, capacity and budget. Steps: research → themes → content briefs → editorial slots → resource estimate → human plan approval. Output: versioned editorial plan and work items.

### WF-CODE-002 — Creative production
Inputs: approved brief, brand profile revision, source references, format requirements and budget. Steps: delegate to JARYAN Creative Studio → produce script/storyboard/assets → technical QA → creative review. Output: accepted source content and asset references. JARYAN owns generation/render evidence.

### WF-CODE-003 — Channel adaptation
Inputs: accepted source content, channel capability snapshot, locale and brand profile. Steps: generate variant → validate format/length/media → verify factual consistency → human review. Output: immutable channel-specific variant with source lineage.

### WF-CODE-004 — Publication
Inputs: approved variant, rights decision, account reference, adapter capability snapshot and exact publication approval. Steps: preflight → verify approval binding → persist attempt → call adapter → reconcile result. Output: publication ledger record. Unknown outcomes require reconciliation, not blind retry.

### WF-CODE-005 — Performance review
Inputs: provider metrics or manually imported analytics, campaign identifiers and reporting window. Steps: validate source/freshness → normalize metric observations → calculate derived KPIs → compare channels → propose changes. Output: evidence-backed report and proposed optimization tasks.

## 3. Approval gates

1. Brief approval: objective, audience, claims and budget.
2. Creative approval: source asset and message accepted.
3. Brand/quality approval: brand profile and format checks.
4. Rights approval: source/media ownership, license, permitted purpose and retention.
5. Publication approval: exact content revision, account, operation and time.
6. Spend approval: paid promotion or billable provider action.

One approval must not implicitly satisfy another. Approval is revision-bound, scoped, expires and is non-transferable across accounts.

## 4. Idempotency and retries

- Every write request carries an idempotency key where supported.
- A repeated key with identical request returns prior operation state.
- A repeated key with different payload is rejected.
- After timeout, mark UNKNOWN and reconcile using provider reference or operation lookup.
- Never retry a possibly successful non-idempotent action until reconciled.
- Retry only transient failures, with bounded backoff and provider rate-limit guidance.

## 5. Human and AI responsibilities

Humans own strategy, rights decisions, sensitive claims, final review, publication authorization and customer commitments. Agents may research, draft, adapt, validate and prepare plans within explicit capability grants. Agents cannot elevate permissions or approve their own public side effects.

## 6. Observability

Each workflow run records workflow ID/version, input revision references, execution plan, agent/tool versions, approvals, timestamps, state transitions, costs, retries, errors and output references. Logs redact secrets and minimize personal data.
