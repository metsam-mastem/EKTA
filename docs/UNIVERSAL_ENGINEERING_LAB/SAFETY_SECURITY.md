# UEIL Safety, Security and Trust Model

## Separate assurance domains

Cybersecurity protects systems, data and operations from unauthorized access or misuse. Functional safety controls hazards caused by equipment, energy, motion, process and failure. Neither substitutes for the other. AI output is not a safety certification.

## Threat model

Assets: canonical source, design IP, credentials, models, measurements, calibration records, device firmware, machine state, artifacts and physical equipment.

Threats: compromised agent, malicious project file, compromised adapter/dependency, rogue LAN node, stolen endpoint, supply-chain compromise, accidental command, stale device state, network partition, resource exhaustion, data exfiltration and physical tampering.

Trust boundaries: user endpoint, EKTA runtime, agent/model provider, adapter process, OS, device network, instrument/machine controller, artifact store and cloud provider.

## Required controls

- Deny-by-default permissions; no implicit shell, filesystem, network or device access.
- Least privilege and per-operation authorization.
- Separate read, write, build, flash, measure, configure and actuate capabilities.
- Isolated workers and bounded workspaces; stronger OS/VM isolation for untrusted code.
- Signed or hash-pinned dependencies and adapter provenance.
- Secret manager; no secrets in Git, prompt context or logs.
- TLS on network services; authenticated device/node identity.
- Network segmentation and outbound allowlists.
- Resource quotas, timeouts, cancellation and rate limits.
- Append-only audit events and artifact hashes.
- Backup, restore and incident-response procedures.
- Update and vulnerability management with version inventory.

## Physical safety baseline

Hazard analysis is required before connecting equipment capable of hazardous energy or motion. Depending on equipment, controls may include enclosure, guard, emergency stop, interlock, key switch, current/voltage/temperature limits, fume extraction, fire detection, pressure relief, grounding, isolation, ESD controls, PPE and trained supervision.

Emergency stop and safety interlocks must operate locally and independently of AI, cloud, general-purpose OS and network. No remote command may bypass a safety chain.

## Safety case

Record intended use, operating envelope, foreseeable misuse, hazard identification, risk estimation, mitigation, residual risk, verification method, competent reviewer, maintenance interval, emergency procedure and applicable jurisdiction/standards. Do not claim compliance until qualified assessment is complete.

## Data protection

Classify project, customer, personal, export-controlled/restricted technical data and secrets. Define retention, encryption, residency, access, deletion, backup and cloud-egress rules. External model use requires data classification and provider review.

Before network exposure or physical actuation require threat-model review, dependency inventory/SBOM, authentication and authorization tests, negative tests, audit verification, recovery test and independent safety review where applicable.
