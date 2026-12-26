# DAO Security Model

## Threat model
- Sybil identities and fake membership
- Vote buying, bribery, delegation concentration and low-turnout capture
- Flash-loan / borrowed voting power and snapshot manipulation
- Malicious proposal, calldata deception and social engineering
- Compromised signer, leaked key, multisig collusion
- Smart-contract bug, upgrade-key abuse, oracle/data-source manipulation
- Treasury drain, bridge compromise, replay and chain reorganization
- Frontend/API/indexer censorship or single-provider outage
- Legal, tax, sanctions and privacy exposure

## Required controls
1. Snapshot eligibility and power at a deterministic block/time.
2. Independent verification of proposal payload and execution calldata.
3. Hardware-backed keys where feasible; least privilege and signer rotation.
4. Multisig threshold, timelock, spending caps and emergency pause with narrow authority.
5. Independent contract audit, reproducible builds, testnet rehearsal and bug bounty before mainnet.
6. Rate limits, anti-Sybil controls, conflict-of-interest disclosure and delegation analytics.
7. Append-only event history, content hashes, export/backup and recovery drills.
8. Separate public transparency data from private identity/PII; data minimization.
9. Monitor concentration, quorum failure, proposal spam and treasury exposure.
10. Legal review for operating jurisdiction and asset custody.

## Release gates
No real funds, token issuance, private key custody, contract deployment or automatic execution in this reference MVP. Those require separate approval, threat review, external audit and verified test evidence.
