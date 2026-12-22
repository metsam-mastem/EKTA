# AI Business Ecosystem — Security and Governance

**Status:** REQUIRED DESIGN BASELINE · **Version:** 0.1.0

## 1. Security invariants

- Tenant isolation is mandatory and tested at database, storage, cache, retrieval, queue and log boundaries.
- LLM output, retrieved documents, emails, connector responses and agent messages are untrusted data.
- Agent profiles and plugin manifests declare capability requests; they never grant themselves permissions.
- Authorization is enforced outside the model.
- Default network policy is deny/disabled for local execution; every external connector is explicit and scoped.
- Secrets never enter Git, prompts, source archives or ordinary logs.
- Every external write is attributable, bounded, idempotent where possible and auditable.
- High-impact actions require human approval.

## 2. Risk register

| Risk | Example | Minimum control |
|---|---|---|
| Cross-tenant leakage | Company A data appears for company B | Tenant context, RLS, ACL-aware retrieval and adversarial tests |
| Prompt injection | Document instructs agent to reveal secrets | Treat retrieved content as data; tool policy independent of prompt |
| Excessive agency | Agent sends mail or changes records without consent | Allowlist, approval gate, least privilege and action budgets |
| Connector compromise | Malicious or changed third-party integration | Pinned versions, review, sandbox and provenance |
| Secret exposure | API token appears in trace | Secret broker, redaction and scoped credentials |
| Unbounded cost | Agent loop repeatedly calls a model | Step/time/token/currency budgets and cancellation |
| Data poisoning | Incorrect internal knowledge is retrieved | Provenance, review status, versioning and source quality |
| Data retention breach | Old customer records retained indefinitely | Retention schedule, deletion/export and processor agreements |
| Supply-chain risk | Vulnerable package or model artifact | SBOM, hashes, advisories and pinned dependencies |

## 3. Action classes

| Class | Example | Default |
|---|---|---|
| Read | Search authorized knowledge | Allowed only after ACL check |
| Draft | Prepare response or CRM update | Allowed; visibly marked draft |
| Internal write | Create task or note | Approval or explicit tenant policy |
| External communication | Send email/message | Human approval in initial release |
| Commercial change | Change price, quote, order | Human approval |
| Financial action | Charge, refund, transfer | Disabled in MVP |
| Destructive action | Delete records or files | Disabled or explicit owner approval |
| Code/process execution | Run untrusted script or workflow node | Denied until sandbox and resource policy exist |

## 4. Approval record

An approval must bind actor, tenant, action, target resource, exact payload/hash, requested capabilities, expiry, policy version and idempotency key. Approval for one payload must not authorize a modified payload.

## 5. Privacy and regulatory work

For EU-facing deployments, perform a use-case-specific GDPR analysis, controller/processor mapping, lawful-basis review, data minimization, retention/deletion, data-subject rights, processor agreements, international-transfer review and security assessment. Assess AI Act roles and obligations for the actual system and use case. Do not claim blanket compliance from this blueprint.

## 6. Operational requirements

- Tenant isolation and authorization tests in CI.
- Dependency and container scanning.
- Model/connector inventory with pinned versions and owners.
- Redacted structured logs and append-only audit events.
- Backup, restore, export and deletion drills.
- Incident response and credential rotation procedure.
- Human override, stop switch and task cancellation.
- Evaluation sets for hallucination, retrieval access control, prompt injection and tool misuse.

## 7. Reference frameworks

- OWASP GenAI Security Project: https://genai.owasp.org/
- OWASP Top 10 for LLM Applications: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework
- NIST Secure Software Development Framework: https://csrc.nist.gov/pubs/sp/800/218/final
- EU AI Act: https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- GDPR: https://eur-lex.europa.eu/eli/reg/2016/679/oj

These are reference frameworks, not a legal opinion or a certification.
