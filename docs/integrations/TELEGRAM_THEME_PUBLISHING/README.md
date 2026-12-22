# Telegram Theme & Channel Publishing Engineering (TTCPE)

**Subsystem ID:** EKTA-TTCPE  
**Version:** 0.1.0  
**Status:** IMPLEMENTED — reproducible package generator with normalized ZIP metadata; Telegram-client compatibility validation NOT RUN.  
**Primary example:** GitHaaa Industrial  
**Ownership:** Uses the existing Telegram Connector / Social Platform Connectors for Bot API transport. TTCPE owns theme assets, post-format assets, generation and package validation only.

## Purpose

TTCPE creates reproducible, versioned Telegram presentation packages. It separates device-level application themes from channel content templates and from Bot API publishing.

## Existing EKTA components reused

- `docs/integrations/TELEGRAM_CONNECTOR/` and `runtime/ekta_runtime/telegram_connector.py`: existing Bot API client.
- `projects/social-platform-connectors/`: approval ledger, credential vault and provider connector boundaries.
- EKTA Agent Skills Standard: portable procedural skill packaging.
- Existing artifact/delivery and evidence conventions: manifests, hashes, immutable source assets and explicit release approval.

No second Telegram Bot API client, credential store, publishing daemon, canonical registry or delivery platform is introduced.

## Package contents

- `KNOWLEDGE_ATLAS_FA.md`: domain encyclopedia and compatibility boundaries.
- `ARCHITECTURE.md`: component model and data flow.
- `ENGINE_CONTRACT.md`: manifest, CLI and output contracts.
- `WORKFLOWS.md`: build, validate, review, approve and publish procedures.
- `../../../../tools/telegram_theme/build_package.py`: standard-library generator.
- `../../../../tools/telegram_theme/examples/githaaa-industrial.json`: sample palette and channel identity.
- `../../../../tools/telegram_theme/templates/channel-post.md`: reusable post template.
- `../../../../tests/test_telegram_theme_engine.py`: unit tests including byte-for-byte archive reproducibility.
- `../../../../.agents/skills/telegram-theme-publisher/SKILL.md`: Agent Skill.

## Quick start

```bash
python tools/telegram_theme/build_package.py \
  --manifest tools/telegram_theme/examples/githaaa-industrial.json \
  --output dist/githaaa-industrial
```

The generator writes a folder containing a theme file, Markdown post starter, standalone HTML preview, package manifest and ZIP archive. It does not upload, install or publish anything.

## Important Telegram distinction

An app theme changes the Telegram client appearance only for users who install that theme. It does not impose the same client theme on channel subscribers. Channel posts are content, and automated posting is a separate Bot API operation. Telegram's official cloud-theme editor can create shareable theme links; the local generator currently emits a candidate Android theme file and does not create a cloud theme link.

## Status boundaries

| Capability | State |
|---|---|
| Byte-for-byte reproducible local package generation | IMPLEMENTED — fixed default epoch; configurable `SOURCE_DATE_EPOCH` |
| Manifest and color validation | IMPLEMENTED |
| ZIP package and SHA-256 manifest | IMPLEMENTED |
| Markdown post starter and HTML preview | IMPLEMENTED |
| Reproducibility and validation unit tests | IMPLEMENTED — CI execution pending |
| Telegram Android import on physical device | NOT RUN |
| Telegram cloud theme publication/link | NOT IMPLEMENTED |
| Bot API channel publishing through existing connector | NOT IMPLEMENTED in TTCPE; reuse ESPC with approval |
| Automated brand/editorial governance | PROPOSED |

## Official references

- Telegram custom themes: https://core.telegram.org/themes
- Telegram theme file/API model: https://core.telegram.org/api/themes
- Theme upload method and MIME requirements: https://core.telegram.org/method/account.uploadTheme
- Telegram Bot API: https://core.telegram.org/bots/api
- EKTA Telegram Connector: ../TELEGRAM_CONNECTOR/README.md
- EKTA Social Platform Connectors: ../../../../projects/social-platform-connectors/README.md
