# 08 — Security, Safety and Governance

## Threat model
Prompt injection in user/web/document/tool content; data exfiltration; excessive agency/confused deputy; compromised MCP/plugin supply chain; cross-tenant leakage; poisoned data; unsafe generated code; retrieval ACL bypass; model extraction/DoS/cost exhaustion; synthetic-media deception.

## Trust boundaries
User/client → application/API → orchestration/policy → model provider/runtime → tool execution environment → external/retrieved sources → persistent data/evidence → human operator. Retrieved content, tool descriptions and model outputs are untrusted data, never policy.

## Controls
| Control | Required behavior |
|---|---|
| Identity | Authenticated actor and session lifecycle |
| Authorization | Least privilege, resource-scoped RBAC/ABAC |
| Tool policy | Per-call authorization independent of model intent |
| Sandbox | Isolation, filesystem/network allowlists, resource limits |
| Secrets | External secret manager, rotation, redaction |
| Data | Classification, minimization, encryption, residency, retention |
| Tenancy | Storage- and query-level isolation |
| Supply chain | Pinned dependencies, signatures, SBOM, provenance |
| Audit | Append-only privileged-action records |
| Human control | Approval/override for high-impact actions |
| Abuse | Rate, token, concurrency and cost budgets |
| Recovery | Revocation, rollback, incident evidence and restore drills |

## Risk classes
Public read-only research; private-data access; repository/file write; external publication; payment/purchase/deletion/deployment; physical actuation/firmware flashing. Controls escalate with irreversibility and impact. Physical actuation additionally needs hazard analysis, interlocks and safe-state design.

## Governance
Maintain model inventory, intended use, limitations, evaluation provenance, deployment version, risk class, oversight and retirement plan. Vendor marketing is not independent validation. Consider NIST AI RMF and GenAI Profile, ISO/IEC 42001 and 23894, OWASP Top 10 for LLM Applications and applicable privacy law. Record exact edition and jurisdiction during implementation; this atlas is not legal advice or a compliance certification.

## Data lifecycle
Classify before processing. Define purpose, minimization, consent where required, retention, access, correction, export and deletion. Do not send sensitive source content to a remote provider merely because an API is available.

## Incident response
Detect → contain → preserve evidence → revoke grants/credentials → scope affected data/outputs → notify responsible parties → remediate → independently validate → document lessons. Preserve relevant audit artifacts.
