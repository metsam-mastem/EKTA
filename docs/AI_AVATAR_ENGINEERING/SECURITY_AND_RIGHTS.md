# AI Avatar Security, Consent and Rights Controls

## 1. Identity and consent

- Generate portraits of the user, consenting people or fictional subjects.
- Require an explicit rights/consent declaration before face animation, voice cloning or identity-preserving transformation of a real person.
- Do not infer consent from possession of an image, voice sample or video.
- Block impersonation intended to deceive, defraud, harass or bypass identity verification.
- Record whether the subject is fictional, self, consenting third party or unknown; unknown must not proceed to identity-preserving animation.
- Provide provenance and synthetic-media disclosure metadata for externally distributed outputs.

## 2. Data handling

- Keep private images, voice samples, source video and generated media outside public Git.
- Store only metadata, hashes and non-sensitive configuration in EKTA.
- Use local processing by default where practical.
- Any remote provider route must disclose the provider, data sent, retention terms and estimated cost, and require explicit approval.
- Never store API keys, session cookies or provider tokens in repository files.
- Apply retention and deletion controls to source and derived assets.

## 3. Model and software licensing

Review code, weights, datasets, voices, fonts, sample media and plugins independently. A permissive code license does not imply permissive model or dataset terms. Flag non-commercial and research-only terms before commercial use. Keep attribution and notices with any redistributed components.

## 4. Execution isolation

- Run adapters with least privilege and bounded filesystem access.
- Disable arbitrary custom-node installation by default.
- Pin model and dependency revisions.
- Enforce timeouts, memory/disk quotas, cancellation and output validation.
- Scan downloaded weights and packages; verify hashes.
- Keep network egress disabled for local-only execution profiles.

## 5. Approval gates

| Operation | Default |
|---|---|
| Read public docs and inspect local assets | Allowed within connected permissions |
| Create prompt plans | Allowed |
| Generate a local draft | Requires project capability grant |
| Upload source media to cloud | Explicit per-job approval |
| Voice cloning / identity-preserving animation | Explicit consent + project approval |
| Publish or send output | Human approval always required |

## 6. Audit record

Each job should record task ID, project revision, actor, consent state, source asset IDs and hashes, adapter ID/version, model revision, prompt, parameters, execution location, network/provider, cost, timestamps, output hashes, QA results and approval record.
