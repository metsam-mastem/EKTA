# External Project Integrations

This directory contains pinned Git submodules for independently governed engineering projects that EKTA references or orchestrates.

## GTC — Gadget Time Capsule

- Canonical upstream: https://github.com/metsam-mastem/GTC
- Local path: `integrations/gtc`
- Pinned upstream commit: `2f0229bd622de4e9ce22196e57fb986659dc7934`
- Integration record: [GTC integration and audit](../docs/integrations/GTC_INTEGRATION.md)

The submodule preserves GTC as an independent project and exposes its complete source tree at the pinned revision. Do not copy GTC data into EKTA's canonical knowledge store without claim-level provenance and a license review. Update the pin only through a reviewed EKTA change.


## 3DCAP — Guided 3D Capture

- Canonical upstream: https://github.com/metsam-mastem/3DCAP
- Local path: `integrations/3dcap`
- Pinned upstream commit: `001f2dc2cf6947244db89e640e39749ff07eceec`
- Integration dossier: [3DCAP integration record](../docs/integrations/3DCAP_INTEGRATION.md)
- Evidence: [verification register](../docs/integrations/3DCAP_EVIDENCE_REGISTER.md)

The source remains independently governed. The upstream repository had no declared license at the inspected revision; do not copy, vendor, modify for redistribution, or commercially reuse upstream material until its license and ownership are clarified. The EKTA integration is a source pointer and knowledge reference only.

## Additional independent project references

These projects remain separate repositories. Their integration records document boundaries and candidate interfaces; they do not vendor source code or imply runtime connectivity.

- **SAEQE:** https://github.com/metsam-mastem/SAEQE — [integration record](../docs/integrations/SAEQE_INTEGRATION.md)
- **Atomic-Z-Customi-Z:** https://github.com/metsam-mastem/Atomic-Z-Customi-Z — [integration record](../docs/integrations/ATOMIC_Z_CUSTOMI_Z_INTEGRATION.md)
- **CORE-ON:** https://github.com/metsam-mastem/CORE-ON — [integration record](../docs/integrations/CORE_ON_INTEGRATION.md)

See the [EKTA Universe project integration matrix](../docs/EKTA_UNIVERSE/PROJECT_INTEGRATION_MATRIX.md) for verified repositories and known project concepts. Root license files were not found at the inspected `LICENSE` paths for the three projects above; full license/dependency audits remain NOT RUN. No submodules were added.
