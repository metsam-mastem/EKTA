# UCAP Architecture

**Document ID:** EKTA-UCAP-ARCH-0001  
**Status:** PROPOSED  
**Version:** 0.1.0

## 1. Design requirements

1. Outcome-first: users express a result, not a technology choice.
2. Progressive disclosure: show the smallest useful interface first; expose detail on demand.
3. Capability reuse: discover and call canonical EKTA capabilities through declared interfaces.
4. Human control: distinguish suggestions, reversible edits and consequential side effects.
5. Local-first: prefer local execution when capability, quality and resource constraints permit.
6. Cost visibility: estimate cost and resource use before expensive remote or compute-heavy work.
7. Reproducibility: bind plans, inputs, outputs and evidence to versions and hashes where available.
8. Inclusive operation: support different sensory, motor, cognitive, language and digital-literacy needs.
9. Graceful degradation: provide a useful reduced workflow when a model, provider or engine is unavailable.
10. Skill development: explain concepts when requested or when a safety-critical decision requires understanding.

## 2. Logical components

| Component | Responsibility | Authority / boundary |
|---|---|---|
| Interaction Surface | Chat, voice, guided wizard, visual editor, accessibility settings | EKTA Studio/UWIA |
| Intent Normalizer | Convert natural-language or multimodal input into a typed task request | UCAP adapter; no execution |
| Clarification Policy | Detect blocking ambiguity and formulate minimal questions | UCAP policy; do not over-question |
| Task Planner | Produce ordered stages, dependencies and acceptance criteria | Reuse Agent Ecosystem / Orchestration |
| Capability Resolver | Resolve task stages to canonical capability IDs and adapters | EEE/YEE and existing registries |
| Policy & Consent Gate | Enforce user authority, privacy, age-appropriate safeguards and side-effect approvals | Existing governance / Plugin Orchestration |
| Model Gateway Adapter | Request model inference with locality and capability constraints | AI Platform Runtime |
| Execution Adapter | Dispatch approved jobs to specialist runtimes | Existing domain engines |
| Preview & Revision | Present editable result and map user corrections to structured patches | Studio and domain-native editors |
| Verification Adapter | Run format, integrity, accessibility and task-specific checks | Existing schemas, tests and evidence |
| Delivery Adapter | Export artifact and project handoff | Domain runtime / EKTA Runtime |
| Learning Adapter | Offer contextual explanation and optional practice | Human–AI Collaboration |

UCAP coordinates these components; it does not own their underlying persistent stores or execution engines.

## 3. Request lifecycle

`CAPTURED → NORMALIZED → CLARIFICATION_REQUIRED | PLANNED → POLICY_CHECKED → QUEUED → RUNNING → PREVIEW_READY → REVISION_REQUESTED → VERIFYING → COMPLETED | FAILED | CANCELLED | BLOCKED`

Every transition records task ID, revision, actor/system identity, timestamp, input/output references, policy decision and evidence reference where applicable. A model response alone cannot transition a task to COMPLETED.

## 4. Capability resolution

A planned stage declares:
- canonical capability reference, or explicit UNRESOLVED proposal;
- required input and output media/types;
- target platform and runtime locality;
- dependencies and version constraints;
- estimated CPU, RAM, GPU/VRAM, storage, network and duration;
- cost model and confidence;
- permission class and side-effect classification;
- timeout, cancellation, retry and idempotency behavior;
- quality checks and evidence expected.

Resolver order:
1. Enforce hard constraints (permissions, platform, offline-only, data locality, license and resource ceiling).
2. Filter adapters by input/output compatibility.
3. Prefer existing installed/local adapters when suitable.
4. Compare quality, latency, resource and monetary estimates.
5. Ask for approval before any disallowed-by-default remote or consequential operation.
6. Return a transparent reason when no adapter qualifies.

No fallback may violate a hard constraint. A “free” provider is not assumed to be available or unlimited.

## 5. User adaptation model

Adaptation is a set of independently configurable dimensions:
- interaction modality: text, speech, touch, keyboard, visual selection;
- task familiarity: new, occasional, experienced, expert;
- assistance level: guided, balanced, advanced;
- accessibility preferences: contrast, text scale, captions, reduced motion, focus order, input alternatives;
- language and locale;
- runtime constraints: offline, low bandwidth, device resource budget;
- safeguarding context: minor/guardian/educator policy where applicable.

Do not infer disability, age, competence, identity or intent from a single behavioral signal. Allow users to inspect, edit and reset declared preferences. Do not persist sensitive details unless necessary, lawful and explicitly consented.

## 6. Permission classes

| Class | Example | Default |
|---|---|---|
| READ_LOCAL | Inspect user-selected project files | Scoped consent |
| GENERATE_LOCAL | Create draft assets in project workspace | Allowed within declared workspace |
| EXECUTE_SANDBOXED | Run a pinned renderer or validator | Isolated, bounded |
| REMOTE_PROCESS | Send task inputs to a hosted model/provider | Disabled until explicit remote policy/consent |
| PUBLISH_EXTERNAL | Publish media or content | Explicit per-action approval |
| COMMERCE | Purchase, subscribe, charge or issue payment | Explicit per-transaction approval |
| ACCOUNT_MUTATION | Change account, customer or identity records | Explicit scoped approval |
| DESTRUCTIVE_MUTATION | Delete, overwrite or revoke | Explicit confirmation and recovery policy |

A user-facing “Continue” action must state material external transfer, cost and side effects in understandable language. Approval is bound to the exact operation and scope.

## 7. Cost and resource policy

Before scheduling a costly stage, show:
- estimated provider charge or credit consumption;
- local compute estimate and required hardware;
- expected duration range and uncertainty;
- data leaving the device, if any;
- alternatives with lower cost or reduced quality;
- whether a retry may incur additional cost.

Use caching and content-addressed reuse only when rights, privacy and user scope permit. Never represent a local model as cost-free: compute, storage, power and time remain resource costs.

## 8. Accessibility and safeguarding

Target WCAG 2.2 AA as a design target, not a certification claim. Include keyboard operation, visible focus, semantic labels, screen-reader announcements, contrast, scalable text, captions/transcripts, reduced-motion mode, error recovery and plain-language explanations. Test with assistive technologies and participants; automated checks alone are insufficient.

For minors, apply the relevant product policy, jurisdiction and age-appropriate design requirements. Avoid manipulative engagement, public-by-default profiles, open messaging, targeted advertising and unnecessary data retention. Provide guardian/educator involvement where required without making it a blanket prerequisite for all learning or creativity.

## 9. Failure handling

Failures are typed and recoverable:
- intent ambiguity → ask one blocking question;
- no compatible capability → show reason and alternatives;
- provider unavailable → retry only within policy; never violate locality;
- quota/cost exceeded → pause and offer lower-cost path;
- invalid output → return to the responsible stage with bounded repair;
- user cancellation → stop cancellable work and preserve completed artifacts;
- policy denial → explain the boundary; do not route around it;
- partial execution → retain stage checkpoints and report partial outputs accurately.

## 10. Verification

Minimum gates for the first planner:
- schema validation;
- all canonical capability references resolve or are explicitly UNRESOLVED;
- deterministic output for identical pinned inputs;
- no tool execution or network call by the planner;
- permission and locality constraints are preserved;
- missing inputs and uncertainty are explicit;
- cost is an estimate with provenance, not a guarantee.

Runtime gates are separate: adapter contract tests, sandbox tests, cancellation, timeout, retry/idempotency, privacy/egress, accessibility and real task completion.
