# Data Model, Retrieval Guide and Glossary

**Document ID:** EAA-DOC-DATA-001

## 1. Separate observation from application identity

One screenshot label is an **observation**, not yet a known application. The same product may appear more than once, and two unrelated products may share the same display name.

The atlas therefore separates:
- **Observation:** what is visible at a specific location in a source image.
- **Application identity:** the resolved product, developer and package ID.
- **Evidence item:** a source supporting one factual claim about an identity.
- **Repository resource:** a source repository, SDK, plugin, model or dataset linked to that app.

Do not collapse these entities into a single name-only row.

## 2. Stable identifiers

| Entity | ID pattern | Example |
|---|---|---|
| Source asset | `APP-SRC-NNN` | `APP-SRC-004` |
| Observation | `EAA-OBS-NNNNNN` | `EAA-OBS-000123` |
| Application | `EAA-APP-NNNNNN` | `EAA-APP-000042` |
| Evidence | `EAA-EVD-NNNNNN` | `EAA-EVD-000010` |
| Repository resource | `EAA-REPO-NNNNNN` | `EAA-REPO-000008` |
| Category | `EAA-CAT-...` | `EAA-CAT-AI-AGENTS` |

IDs are permanent. Never recycle an ID after a record is merged or retired.

## 3. Observation fields

- observation_id;
- source_image_id;
- supplied_file_order;
- inferred_alphabetical_order;
- bounding_box_px (x, y, width, height);
- raw_label;
- normalized_label;
- label_language;
- extraction_method;
- OCR_engine/model and pass;
- crop path;
- confidence;
- review status;
- notes.

Unknown coordinates must be null, not guessed.

## 4. Application identity fields

- application_id;
- canonical_name;
- aliases;
- developer/publisher;
- Android package ID;
- official product URL;
- store listing URLs;
- category IDs (multi-label);
- purpose and concise description;
- features and feature-level evidence;
- platform support;
- pricing/licensing;
- offline behavior by feature;
- API/SDK/CLI/integration details;
- privacy and permission review;
- GitHub/GitLab repositories and role;
- Hugging Face resources and type;
- alternative products;
- EKTA integration opportunities;
- status, confidence and last-reviewed date.

## 5. Evidence model

Each evidence record should support one or more narrowly defined claims. Avoid a single citation field for the whole application. For example, identity, pricing, offline operation and license each need their own evidence.

Recommended evidence fields: evidence_id, application_id, claim_type, claim, source_title, source_url, source_owner, source_type, published_at, accessed_at, quoted_section, confidence, reviewer, verification_status.

## 6. Retrieval conventions

- Search by canonical name, alias, package ID or stable ID.
- Use category IDs for category browsing.
- Use source-image ID and coordinate for returning to visual evidence.
- Use developer plus package ID to disambiguate similar names.
- Use repository role to distinguish app source from a plugin or unrelated project.
- Use claim type to retrieve only evidence relevant to an answer.
- Preserve original labels and source-language text; normalize in a separate field.

## 7. Glossary

- **Alias:** alternate spelling or brand name for the same verified product.
- **App observation:** one visible app icon/label instance in one source image.
- **Canonical identity:** a product resolved using authoritative evidence.
- **Candidate:** an unverified label or icon that may correspond to an app.
- **Package ID:** Android application identifier, commonly reverse-domain notation.
- **Publisher/developer:** legal or account identity responsible for publishing the app.
- **Official repository:** source repository demonstrably controlled or endorsed by the product's developer.
- **Fork:** a derivative repository; not automatically the upstream source.
- **SDK:** software development kit used to integrate with a product or platform.
- **API:** documented interface for programmatic access.
- **CLI:** command-line interface.
- **Offline capability:** a feature that functions without network access; assess feature by feature.
- **Local inference:** model execution on the user's device or local machine rather than a remote inference service.
- **Hugging Face resource:** a model, dataset, Space, collection or organization resource; the resource type must be recorded.
- **Duplicate candidate:** two observations that might be the same app; merge only after identity evidence.
- **Overlap:** the same app region or labels appearing across consecutive screenshots.
- **Provenance:** traceable origin and transformation history of a piece of evidence.
