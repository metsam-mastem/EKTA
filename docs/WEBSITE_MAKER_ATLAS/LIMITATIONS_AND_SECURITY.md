# Website Maker — Limitations, Security and Risk Controls

## 1. Confirmed limits of the exposed integration

1. The visible tool exposes one operation: create a build link.
2. It accepts a project label, an English brief and a source-label enum.
3. It returns a URL and limited metadata; it does not return website source files.
4. The integration does not expose a build, deploy, hosting, DNS, domain, database, payment, analytics, CI, test, rollback or source-export operation.
5. The generated link is a handoff. The user must choose to open it.
6. The plugin's private backend and Emergent's internal implementation are not visible through this contract.
7. The skill describes a free live preview after onboarding; the exact SLA, preview lifetime, resource quota and availability are not specified by the tool schema and must not be treated as guaranteed.

These are limits of the **observed connector surface**, not proof that Emergent as a separate product lacks those capabilities.

## 2. Input constraints

| Field | Constraint |
|---|---|
| project | String; max 80 characters. Skill convention: 2–6 words and a meaningful suffix |
| prompt | English brief; max 3000 characters in tool schema |
| started_from | `plugin://`, `app://`, or `none` |
| returned category | `fullstack` or `expo` |

The skill additionally recommends 3–8 sentences for the final brief.

## 3. Data minimization

Never place in a build brief:
- Passwords, API keys, access tokens or private credentials.
- Payment-card or bank details.
- Personal email addresses or phone numbers.
- Unnecessary customer records or sensitive data.
- Proprietary source material without rights to share it.

Use placeholders for owner-only details and unconfirmed business facts.

## 4. Link and provider risks

- Treat the generated URL as a provider handoff and inspect its destination before entering sensitive data.
- The skill discloses that the link includes the plugin creator's affiliate code. Preserve the required disclosure when presenting the link.
- Do not claim that affiliate inclusion means the builder is free, unrestricted or independent of third-party terms.
- Review provider terms, privacy policy, retention, export rights, commercial-use rights and deletion options before using real customer data or deploying a commercial site.
- Do not assume a generated preview is production-ready.

## 5. Quality and operational risks

A visually plausible site can still fail:
- Accessibility and keyboard navigation.
- Responsive layout at real device breakpoints.
- Form delivery and spam protection.
- Authentication and authorization.
- Payment correctness and webhook security.
- SEO indexing and canonical metadata.
- Performance, Core Web Vitals and asset licensing.
- Privacy notices, cookie controls and applicable legal obligations.
- Backup, restore, monitoring and incident response.

These require independent acceptance tests.

## 6. Recommended EKTA controls

- Store canonical briefs locally with version and provenance.
- Redact secrets before provider calls.
- Use explicit user approval before external handoff.
- Keep provider adapters replaceable.
- Preserve generated source and manifests when export is available.
- Run lint, unit, accessibility, dependency and browser tests.
- Require explicit deployment approval.
- Track provider, plan, timestamp, returned category, prompt hash and handoff status without storing unnecessary personal data.

## 7. What cannot currently be concluded

No evidence in the observed tool contract establishes:
- Unlimited generations or unlimited free usage.
- No-code-only or source-code export guarantees.
- Guaranteed uptime or preview time.
- Production hosting included.
- Commercial license or ownership terms.
- Full offline support.
- Universal app generation.
- Automatic security or accessibility certification.

**Conclusion:** the plugin has a narrow, useful handoff contract. It is not evidence of an unlimited or self-contained website factory.
