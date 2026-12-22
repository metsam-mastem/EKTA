# UEIL AI Agent and Automation Architecture

## AI role

AI assists research, requirement analysis, design review, code generation, log interpretation, experiment planning and evidence summarization. It is not the authority for electrical, mechanical, laser, thermal, chemical, pressure or machine safety.

## Runtime placement

- Local inference: Ollama, llama.cpp or compatible runtime for offline operation.
- GPU inference: supported serving runtime selected against hardware and model requirements.
- External model APIs: optional providers behind policy-aware model adapters.
- Model routing: task, privacy, quality, latency, context size, hardware and cost.
- Retrieval: EKTA canonical records, source registers and project artifacts with revision/lineage.

Runtime names are candidate integrations; version, license, hardware support and security require review.

## Agent roles

Researcher; systems architect; CAD/EDA assistant; simulation analyst; firmware assistant; device operator; test engineer; safety reviewer; evidence curator; release engineer. A role is not a permission grant. Every tool call is evaluated against principal, job, target and policy.

## Execution lifecycle

REQUEST → CONTEXT_PACKAGE → PLAN → RISK_CLASSIFICATION → POLICY_EVALUATION → HUMAN_APPROVAL_IF_REQUIRED → SANDBOXED_EXECUTION → OUTPUT_VALIDATION → EVIDENCE_CAPTURE → REVIEW → HANDOFF.

The approved plan is immutable. Material changes to inputs, target, operation or risk require renewed policy evaluation and approval.

## Tool exposure

MCP may expose typed capabilities. Each tool requires strict input/output schema, explicit read/write/actuation semantics, resource and timeout bounds, idempotency where possible, error taxonomy, audit correlation ID, policy hook and approval requirements. No ambient filesystem, shell, network or device access. MCP transport does not replace authentication, authorization, sandboxing or hardware interlocks.

## Approval classes

Read-only knowledge/status may be automatic under access policy. Reversible workspace generation is bounded to an approved workspace. Expensive compute/cloud use requires quota and cost approval. Firmware flashing, instrument output, GPIO, motor movement or machine operation requires operation-specific approval and physical safeguards. Safety-critical autonomous operation is excluded unless a separately certified system and approved safety case exist.

## Audit

Record principal, model/provider/version, context references where policy permits, tool and adapter versions, job digest, arguments digest, policy decision, approval identity, target device, timestamps, resource usage, result, errors and artifact hashes. Protect secrets and sensitive data from logs.
